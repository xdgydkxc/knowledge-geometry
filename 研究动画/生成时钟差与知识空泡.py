"""生成自适应深浅主题的独立动画 SVG，并用 Chrome 渲染两版 MP4。
依赖 numpy、Pillow、contourpy、websocket-client、Chrome 和 FFmpeg。
使用 python3 生成时钟差与知识空泡.py；仅需要 SVG 时加 --svg-only。
"""
import argparse
import base64
import heapq
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import urllib.request

import contourpy
import numpy as np
from PIL import Image, ImageDraw
import websocket

HERE = Path(__file__).resolve().parent
STEM = '时钟差与知识空泡'
MW, MH, GRID = 1100, 764, 4
SOURCE, CENTER = (148, 384), (638, 382)
NORMAL_SPEED, SLOW_RATE, BUDGET = 54, .16, 16.
W, H, FPS = 1440, 1080, 24
RUN, DURATION = 11, 15
# 用同一尺度映射两个正交坐标，显示区截自计算域内部。
SCALE = 1.16
L, R, TOP, BOT = 82, W-82, 142, H-150
CAPTION_Y = H-66
CY = (TOP + BOT)/2


def radius(x, y):
    return np.sqrt(((x-CENTER[0])/136)**2 + ((y-CENTER[1])/119)**2)


def rate(x, y):
    # 核心处 N=.16，外围 N=1，在二者之间光滑插值。
    u = np.clip((radius(x,y)-.86)/.23, 0, 1)
    return SLOW_RATE + (1-SLOW_RATE)*u*u*(3-2*u)


def arrival_map():
    ny, nx = MH//GRID+1, MW//GRID+1
    iy, ix = np.mgrid[:ny, :nx]
    x, y = ix*GRID, iy*GRID
    offsets = [(a,b) for a in range(-5,6) for b in range(-5,6)
               if math.gcd(abs(a),abs(b)) == 1]
    weights = {}
    for dx, dy in offsets:
        # 沿每条短边对 1/N 用中点求积。
        inv = sum(1/rate(x+dx*GRID*u, y+dy*GRID*u) for u in (.125,.375,.625,.875))/4
        weights[dx,dy] = inv * math.hypot(dx,dy)*GRID/NORMAL_SPEED
    dist = np.full((ny,nx), np.inf)
    sy, sx = round(SOURCE[1]/GRID), round(SOURCE[0]/GRID)
    dist[sy,sx] = 0
    queue = [(0.,sx,sy)]
    while queue:
        cost,cx,cy = heapq.heappop(queue)
        if cost != dist[cy,cx]:
            continue
        for (dx,dy), cost_grid in weights.items():
            j,k = cx+dx,cy+dy
            if 0<=j<nx and 0<=k<ny:
                new = cost+cost_grid[cy,cx]
                if new < dist[k,j]:
                    dist[k,j] = new
                    heapq.heappush(queue,(new,j,k))
    return dist


def enclosed(field, t):
    # 从图边界的外侧灌入未覆盖区域，检测慢区中心是否与外部隔离。
    open_pixels = np.pad((field>t).astype('uint8'), 1, constant_values=1)
    mask = Image.fromarray(open_pixels).copy()
    ImageDraw.floodfill(mask,(0,0),2)
    return mask.getpixel((round(CENTER[0]/GRID)+1,round(CENTER[1]/GRID)+1)) == 1


def xy(x,y):
    return L+x*SCALE, CY+(y-SOURCE[1])*SCALE


def simplify(points, tol=.42):
    """按最大垂距简化折线；容差小于一像素。"""
    if len(points)<3:
        return points
    dx,dy=points[-1]-points[0]
    delta=points-points[0]
    length=math.hypot(dx,dy)
    errors=abs(delta[:,0]*dy-delta[:,1]*dx)/length if length else np.hypot(delta[:,0],delta[:,1])
    split=int(errors.argmax())
    if errors[split]<=tol:
        return points[[0,-1]]
    return np.vstack((simplify(points[:split+1],tol)[:-1],simplify(points[split:],tol)))


def svg_path(generator,t):
    verts,offsets=generator.filled(-1,max(t,.0001))
    rings=[]
    for points,bounds in zip(verts,offsets):
        for a,b in zip(bounds[:-1],bounds[1:]):
            poly=simplify(points[a:b])
            positions=' '.join(f'{x:.1f},{y:.1f}' for x,y in poly[:-1])
            if len(poly)>3:
                rings.append(f'M{positions}Z')
    return ''.join(rings) or 'M0,0Z'


def line(x1,y1,x2,y2,attrs=''):
    return f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" {attrs}/>'


def label(x,y,value,size,attrs=''):
    return f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" {attrs}>{value}</text>'


def during(start,end,content):
    stop=f' end="{end:.4f}s"' if end is not None else ' fill="freeze"'
    return f'<g opacity="0"><set attributeName="opacity" to="1" begin="{start:.4f}s"{stop}/>{content}</g>'


def dial(x,y,ratio,title,color):
    radius=23
    ticks=[]
    for i in range(12):
        a=i*math.tau/12
        ticks.append(line((radius-4)*math.sin(a),-(radius-4)*math.cos(a),
                          radius*math.sin(a),-radius*math.cos(a),'stroke-width="1"'))
    angle=360*BUDGET*ratio/6
    pointer=line(0,0,0,-17,'stroke-width="2.1"')
    hand=(f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="{angle:.3f}" '
          f'dur="{RUN}s" fill="freeze"/>{pointer}</g>')
    return (f'<g transform="translate({x:.2f} {y:.2f})" stroke="var(--{color})">'
            f'<circle r="{radius}" fill="var(--bg)" fill-opacity=".92" stroke-width="1.45"/>'
            +''.join(ticks)+hand+'<circle r="2.4" stroke="none" fill="var(--'+color+')"/>'
            +label(36,7,title,20,f'stroke="none" fill="var(--{color})"')+'</g>')


def make_svg():
    arr=arrival_map()
    assert not enclosed(arr,0) and enclosed(arr,BUDGET)
    lo,hi=0.,BUDGET
    for _ in range(15):
        mid=(lo+hi)/2
        if enclosed(arr,mid):
            hi=mid
        else:
            lo=mid
    close_s=hi/BUDGET*RUN
    # 将计算域边缘放在裁切区以外，以免填充轮廓在画框上形成假波前。
    y,x=np.indices(arr.shape)
    gx,gy=xy(x*GRID,y*GRID)
    cg=contourpy.contour_generator(x=gx[0],y=gy[:,0],z=arr,fill_type='OuterOffset')
    paths=[svg_path(cg,BUDGET*i/(RUN*FPS)) for i in range(RUN*FPS+1)]
    ox,oy=xy(*SOURCE)
    cx,cy=xy(*CENTER)
    grid=[]
    for i in range(-30,30):
        delta=i*54*SCALE
        if L<ox+delta<R and i:
            grid.append(line(ox+delta,TOP,ox+delta,BOT))
        if TOP<oy+delta<BOT and i:
            grid.append(line(L,oy+delta,R,oy+delta))
    # 一个小钟采样自普通区，另一个采样自慢区的核心。前沿接近时收起钟面。
    clocks=dial(*xy(SOURCE[0]+160,SOURCE[1]-99),1,'普通区','teal')+dial(*xy(CENTER[0]-16,CENTER[1]-30),SLOW_RATE,'慢区','orange')
    end_caption=label(L,CAPTION_Y,'多项式时间预算内，仍有被包围的区域尚未抵达。',28)
    budget=label(R,CAPTION_Y,'t = T(n) = nᶜ',29,'class="math" text-anchor="end"')
    footers=[
        (0,4.1,'同一段计算时间，慢区的当地时钟走得更慢。'),
        (4.1,close_s,'两翼绕行，慢区内的波前仍在推进。'),
        (close_s,RUN,'两翼会合，内部留下尚未抵达的区域。'),
    ]
    foot=''.join(during(a,b,label(L,CAPTION_Y,s,28)) for a,b,s in footers)
    # 指示线终点位于预算终点的未覆盖连通分量内。
    target=(CENTER[0]+15,CENTER[1]+8)
    assert arr[round(target[1]/GRID),round(target[0]/GRID)]>BUDGET
    hx,hy=xy(*target)
    mark=(f'<polyline points="{hx:.1f},{hy:.1f} {hx+85:.1f},{hy+100:.1f} {hx+126:.1f},{hy+100:.1f}" '
          'fill="none" stroke="var(--ink)" stroke-width="1.2"/>'
          +label(hx+136,hy+107,'空泡',21))
    legend=line(915,66,950,66,'stroke="var(--teal)" stroke-width="2.6"')+label(964,73,'传播前沿',21)
    legend+=('<rect x="1120" y="58" width="31" height="16" fill="var(--orange)" fill-opacity=".09" '
             'stroke="var(--orange)" stroke-width="1.3" stroke-dasharray="4 3"/>')+label(1164,73,'特殊度量区域',21)
    pieces=[f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
<title id="title">时钟差与知识空泡</title>
<desc id="desc">二维静态度量的传播示意。普通区与慢区的钟速不同，青绿色波前绕行后围成空泡。多项式预算处的截面只作示意。</desc>
<style>
:root {{ --bg:#fbfbf8; --ink:#203437; --muted:#527071; --grid:#dee5e2; --axis:#91a5a2; --teal:#007c73; --orange:#a04e23 }}
@media (prefers-color-scheme:dark) {{ :root {{ --bg:#161e20; --ink:#e0eae6; --muted:#a2b6b3; --grid:#2a3536; --axis:#657b78; --teal:#62c7b5; --orange:#d58d59 }} }}
text {{ font-family:"PingFang SC","Hiragino Sans GB","Noto Sans CJK SC",sans-serif }}
.math {{ font-family:Georgia,"Times New Roman",serif; font-style:italic }}
</style>
<defs><clipPath id="plot"><rect x="{L+2}" y="{TOP}" width="{R-L-4}" height="{BOT-TOP}"/></clipPath></defs>
<rect width="100%" height="100%" fill="var(--bg)"/>
<g fill="var(--ink)">''',label(L,80,'时钟差与知识空泡',44,'font-weight="500"'),legend,
        f'<g clip-path="url(#plot)"><g stroke="var(--grid)" stroke-width="0.8">',''.join(grid),'</g>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="{136*1.09*SCALE}" ry="{119*1.09*SCALE}" fill="var(--orange)" fill-opacity=".075"/>',
        f'<path fill="var(--teal)" fill-opacity=".135" fill-rule="evenodd" stroke="var(--teal)" stroke-width="2.45" stroke-linejoin="round" d="{paths[0]}">',
        f'<animate attributeName="d" calcMode="discrete" dur="{RUN}s" keyTimes="'+';'.join(f'{i/(len(paths)-1):.7f}' for i in range(len(paths)))+'" values="'+';'.join(paths)+'" fill="freeze"/></path>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="{136*1.09*SCALE}" ry="{119*1.09*SCALE}" fill="none" stroke="var(--orange)" stroke-width="1.4" stroke-dasharray="6 5"/>',
        '<g stroke="var(--axis)" stroke-width="1.15">',line(L,oy,R-7,oy),line(ox,BOT,ox,TOP+7),'</g>',
        f'<path d="M{R-13},{oy-3}l7,3 -7,3 M{ox-3},{TOP+13}l3,-7 3,7" stroke="var(--axis)" fill="none"/>',
        label(R-18,oy-13,'x',22,'class="math" fill="var(--muted)"'),label(ox+14,TOP+22,'y',22,'class="math" fill="var(--muted)"'),
        f'<circle cx="{ox}" cy="{oy}" r="4" fill="var(--teal)"/>',label(ox-12,oy+30,'光源',20,'text-anchor="end"'),
        '<g><animate attributeName="opacity" values="1;1;0" keyTimes="0;.88;1" dur="5.5s" fill="freeze"/>',clocks,'</g>',
        during(RUN,None,mark),'</g>',line(L,BOT+35,R,BOT+35,'stroke="var(--grid)"'),foot,during(RUN,None,end_caption+budget),
        '</g></svg>']
    path=HERE/f'{STEM}.svg'
    path.write_text(''.join(pieces),encoding='utf-8')
    return path


class ChromeTab:
    def __init__(self,endpoint):
        self.ws=websocket.create_connection(endpoint,suppress_origin=True,timeout=30)
        self.serial=0

    def call(self,method,**params):
        self.serial+=1
        self.ws.send(json.dumps(dict(id=self.serial,method=method,params=params)))
        while True:
            response=json.loads(self.ws.recv())
            if response.get('id')==self.serial:
                if 'error' in response:
                    raise RuntimeError(response['error'])
                return response['result']

    def evaluate(self,expression):
        result=self.call('Runtime.evaluate',expression=expression,returnByValue=True,awaitPromise=True)
        if 'exceptionDetails' in result:
            raise RuntimeError(result['exceptionDetails'])
        return result['result'].get('value')


def render_movies(svg, *, duration=DURATION, active_until=RUN, narration=None,
                 variants=(('light',''),('dark','（深色）'))):
    chrome=os.environ.get('CHROME_BIN') or shutil.which('google-chrome') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    with tempfile.TemporaryDirectory() as tmp:
        directory=Path(tmp)
        args=[chrome,'--headless=new','--disable-gpu','--no-first-run','--no-default-browser-check',
              '--remote-debugging-port=0',f'--user-data-dir={directory}','about:blank']
        proc=subprocess.Popen(args,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            portfile=directory/'DevToolsActivePort'
            for _ in range(200):
                if portfile.exists() and portfile.read_text().splitlines():
                    break
                time.sleep(.05)
            port=portfile.read_text().splitlines()[0]
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list') as res:
                target=next(page for page in json.load(res) if page['type']=='page')
            tab=ChromeTab(target['webSocketDebuggerUrl'])
            tab.call('Emulation.setDeviceMetricsOverride',width=W,height=H,deviceScaleFactor=1,mobile=False)
            tab.call('Page.navigate',url=svg.as_uri())
            for _ in range(200):
                if tab.evaluate("document.documentElement.localName === 'svg' && document.readyState === 'complete'"):
                    break
                time.sleep(.05)
            tab.evaluate('document.documentElement.pauseAnimations(); document.fonts.ready.then(()=>true)')
            for mode,suffix in variants:
                tab.call('Emulation.setEmulatedMedia',features=[dict(name='prefers-color-scheme',value=mode)])
                destination=svg.with_name(f'{svg.stem}{suffix}.mp4')
                movie=directory/'render.mp4'
                audio_input=['-i',str(narration),'-c:a','aac','-b:a','112k'] if narration else []
                args=['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate',str(FPS),'-i','-',*audio_input,'-vf','setsar=1','-c:v','libx264',
                      '-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',str(movie)]
                with subprocess.Popen(args,stdin=subprocess.PIPE) as enc:
                    last=None
                    for frame in range(FPS*duration):
                        if frame<=FPS*active_until:
                            tab.evaluate(f'document.documentElement.setCurrentTime({frame/FPS+.00001}); true')
                            data=tab.call('Page.captureScreenshot',format='png',optimizeForSpeed=True)['data']
                            last=base64.b64decode(data)
                        enc.stdin.write(last)
                    enc.stdin.close()
                    if enc.wait():
                        raise RuntimeError('视频编码失败')
                shutil.move(movie,destination)
                print(destination,flush=True)
            tab.ws.close()
        finally:
            proc.terminate()
            proc.wait(timeout=15)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--svg-only',action='store_true')
    options=parser.parse_args()
    svg=make_svg()
    print(svg,flush=True)
    if not options.svg_only:
        render_movies(svg)
