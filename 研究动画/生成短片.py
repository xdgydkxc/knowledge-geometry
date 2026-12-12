"""在 macOS 上重制影片：安装 Pillow 和 FFmpeg 后运行 python3 生成短片.py。
配音文本、字幕和分镜一起维护在 SCENES。计算例子取自 21 号纲领路线独立证明 §2–3。
"""
from functools import lru_cache
from math import ceil, cos, floor, pi, sin
from pathlib import Path
import subprocess
import tempfile
import wave

from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1600, 900, 24
PAPER, INK, MUTED = '#f4f0e5', '#172f32', '#486160'
TEAL, ORANGE, HAIR, WHITE = '#007c78', '#b64721', '#bfc8be', '#fffdf7'
NIGHT, MINT, CORAL = '#102f32', '#82e0c4', '#ffa67c'
FONT_DIR = Path('/System/Library/Fonts')
FONTS = {'body': FONT_DIR / 'Hiragino Sans GB.ttc',
         'title': FONT_DIR / 'Supplemental/Songti.ttc',
         'mono': FONT_DIR / 'Menlo.ttc'}
OUTPUT = Path(__file__).resolve().parent / '一步有多远.mp4'

# 一条字幕对应一段实际合成的音轨，镜头跟随音轨长度。
SCENES = [
    ('问题', [
        '同样只改一个比特，为什么有时只要两步，有时却要八步？',
        '这要看，机器允许你怎样改。']),
    ('计算规则', [
        '想象一台机器。每次只能在字符串末尾写入一位，或者擦掉末位。',
        '每次操作花一步。把字符串画成点，把一次操作连成一条边。']),
    ('改末位', [
        '从零一零一出发，我们先改最后一位。',
        '擦掉末尾的一，再写入零。沿着树走，两步就到。']),
    ('改首位', [
        '回到同一个起点。这次只把第一位的零改成一。',
        '要碰到第一位，得先擦到空串，再把四位全部写回来。',
        '同样只差一位，这一次，最短也要八步。']),
    ('几何构造', [
        '这棵树给了我们一把尺。两点之间最短的路，量出的就是最少操作数。',
        '把边加厚成管道，把分叉接起来，就能把离散的树变成连续的曲面。',
        '研究中，对可逆、每步成本为一、分支数有统一上界的系统，这样的构造能以任意小的相对误差保留距离。']),
    ('开放问题', [
        '我们的目标，是用这种几何语言研究有限的人工智能如何组织无限的知识。',
        '寻找和执行新方法都要计时。面对越来越大的布尔公式，机器总能在多项式时间内可靠地判断它是否可满足吗？',
        '从一棵可以数清步数的树出发，我们正在追问这个开放问题。']),
]


@lru_cache(None)
def font(kind, size):
    return ImageFont.truetype(str(FONTS[kind]), size)


@lru_cache(maxsize=640)
def glyph(s, size, color, kind):
    f = font(kind, size)
    box = f.getbbox(s, anchor='lt')
    img = Image.new('RGBA', (max(1, box[2]-box[0]+4), max(1, box[3]-box[1]+4)))
    ImageDraw.Draw(img).text((2-box[0], 2-box[1]), s, font=f, anchor='lt', fill=color)
    return img


def label(im, x, y, s, size, color=INK, kind='body', center=False):
    g = glyph(s, size, color, kind)
    im.paste(g, (round(x-g.width/2 if center else x), round(y)), g)


def dot(d, p, r, color, outline=None, width=1):
    x, y = p
    d.ellipse((x-r, y-r, x+r, y+r), fill=color, outline=outline, width=width)


def ease(t):
    t = max(0, min(1, t))
    return t*t*(3-2*t)


def mix(p, q, t):
    return tuple(a+(b-a)*t for a, b in zip(p, q))


@lru_cache(maxsize=2)
def stationery(dark):
    bg, fg, rule = (NIGHT, MINT, '#42615e') if dark else (PAPER, TEAL, HAIR)
    im = Image.new('RGB', (W,H), bg)
    d = ImageDraw.Draw(im)
    for x in range(50, W, 32):
        for y in range(108, 770, 32):
            d.point((x,y), fill=rule)
    d.line((62,82,1538,82), fill=rule, width=2)
    d.line((62,766,1538,766), fill=rule, width=2)
    # 小型分支符号与全文的二叉树使用同一图形语言。
    d.line([(65,52),(79,52),(91,41)], fill=fg, width=3)
    d.line([(79,52),(91,63)], fill=fg, width=3)
    for p in [(65,52),(91,41),(91,63)]:
        dot(d,p,3,fg)
    label(im,108,35,'知识几何化与计算极限',28,fg)
    label(im,1170,42,'IHKST   /   RESEARCH FILM',23,fg,'mono')
    return im


def caption(im, s, dark):
    color = WHITE if dark else INK
    size = 32
    while font('body',size).getlength(s) > W-150:
        size -= 1
    label(im,W/2,800,s,size,color,center=True)


def polar(center, r, a):
    return (center[0]+r*cos(a), center[1]+r*sin(a))


def radial(im, time, dark=False):
    """将二叉前缀树展开在同心圆环上，选定路径穿过各层。"""
    d = ImageDraw.Draw(im)
    c = (1175,424)
    soft, leaf, hi = ('#46716b',MINT,CORAL) if dark else ('#9eafa5',TEAL,ORANGE)
    rotation = -.38 + .018*time
    levels = 8
    def xy(level, i):
        return polar(c, 34*level, rotation + 2*pi*(i+.5)/2**level)
    for l in (2,4,6,8):
        r = l*34
        d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=soft,width=1)
    for i in range(120):
        a = 2*pi*i/120
        r = 285 if i%5 else 295
        d.line([polar(c,280,a),polar(c,r,a)],fill=soft,width=1 if i%5 else 2)
    for l in range(1,levels+1):
        for i in range(2**l):
            p,q = xy(l-1,i//2),xy(l,i)
            d.line((p,q),fill=leaf if l<=4 else soft,width=2)
            dot(d,q,3 if l==8 else 2,leaf)
    index = 0
    for l,bit in enumerate('01011010',1):
        p = xy(l-1,index)
        index = 2*index+int(bit)
        q = xy(l,index)
        d.line((p,q),fill=hi,width=5)
        dot(d,p,5,hi)
        if l==levels:
            dot(d,q,8,hi)
    label(im,c[0],735,'二进制前缀树  /  深度 8',19,leaf,center=True)


def node(word):
    level = len(word)
    idx = int(word,2) if word else 0
    return (725+level*174, 138 + 571*(idx+.5)/2**level)


WORDS = [format(i, '0%db'%l) for l in range(1,5) for i in range(2**l)]
START = '0101'


def path_between(a,b):
    common = 0
    while common < min(len(a),len(b)) and a[common] == b[common]:
        common += 1
    return [a[:i] for i in range(len(a),common-1,-1)] + [b[:i] for i in range(common+1,len(b)+1)]


def tree(im, path, steps, build=4, thick=0):
    d = ImageDraw.Draw(im)
    dark = thick > 0
    edge = '#68958d' if dark else '#94aaa1'
    active = CORAL if dark else ORANGE
    nodes = ['']+WORDS
    for word in WORDS:
        l = len(word)
        u = max(0,min(1,build-l+1))
        if u == 0:
            continue
        p,q = node(word[:-1]),mix(node(word[:-1]),node(word),u)
        if thick:
            d.line([p,q],fill='#316c65',width=round(2+16*thick))
            d.line([p,q],fill='#72b4a5',width=round(2+8*thick))
            # 等间隔的横截线标出加厚管道的方向。
            dx,dy = q[0]-p[0],q[1]-p[1]
            length = (dx*dx+dy*dy)**.5
            nx,ny = -dy/length,dx/length
            for j in range(1,9):
                x,y = mix(p,q,j/9)
                r = 6*thick
                d.line([(x-r*nx,y-r*ny),(x+r*nx,y+r*ny)],fill='#417e75',width=2)
        else:
            d.line([p,q],fill=edge,width=3)
    for word in nodes:
        if len(word)>build:
            continue
        p = node(word)
        dot(d,p,9 if thick else 5,edge)
        if len(word)==4:
            label(im,p[0]+16,p[1]-10,word,20,MINT if dark else MUTED,'mono')
    if not path:
        return
    for i in range(ceil(steps)):
        if i+1>=len(path):
            break
        p,q = node(path[i]),node(path[i+1])
        d.line([p,mix(p,q,min(1,steps-i))],fill=active,width=6)
    for w in path[:floor(steps)+1]:
        dot(d,node(w),6,active)
    i = min(floor(steps),len(path)-1)
    pos = mix(node(path[i]),node(path[min(i+1,len(path)-1)]),steps-i)
    dot(d,pos,12,NIGHT if dark else PAPER,active,4)
    dot(d,pos,4,active)


def headings(im, tag, lines, detail=None, dark=False):
    accent,fg = (MINT,WHITE) if dark else (TEAL,INK)
    label(im,75,154,tag,26,accent)
    for i,s in enumerate(lines):
        label(im,70,232+i*102,s,85,fg,'title')
    if detail:
        for i,s in enumerate(detail):
            label(im,76,515+i*49,s,30,accent)


def render(scene, cue, part, t, line, overall):
    dark = scene in (4,5)
    im = stationery(dark).copy()
    d = ImageDraw.Draw(im)
    if scene == 0:
        headings(im,'知识时空研究 · 一个可计算的例子',['改一个比特，','要走多远？'],['0101  →  0100','0101  →  1101'])
        radial(im,t)
    elif scene == 1:
        headings(im,'操作规则',['一棵树，','两种操作。'],['写入末位    01 → 010','擦掉末位    010 → 01'])
        tree(im,[],0,build=4*ease(t/4.8))
        label(im,728,716,'空串',20,MUTED,center=True)
        label(im,1421,716,'四位串',20,MUTED,center=True)
    elif scene in (2,3):
        short = scene == 2
        dest = '0100' if short else '1101'
        route = path_between(START,dest)
        n = len(route)-1
        steps = 0 if cue==0 else n*ease(min(1,part*1.12)) if cue==1 else n
        label(im,76,154,'同一套规则  /  '+('改末位' if short else '改首位'),26,TEAL)
        label(im,72,239,START+' → '+dest,55,INK,'mono')
        label(im,72,343,str(floor(steps+.00001)),153,ORANGE,'mono')
        label(im,191,429,'步',45,INK,'title')
        label(im,77,556,'当前字符串',26,MUTED)
        current = route[min(floor(steps),n)]
        label(im,75,616,current or '空串',48,INK,'mono' if current else 'body')
        tree(im,route,steps)
    elif scene == 4:
        headings(im,'条件性结果  /  计算图加厚',['把步数','变成距离。'],dark=True)
        label(im,75,497,'T   最少操作数',31,MINT)
        label(im,75,547,'d   曲面上两点的最短距离',31,MINT)
        label(im,75,636,'T ≤ d ≤ (1 + ε) T',42,WHITE,'mono')
        label(im,76,705,'单位边长取 1，误差 ε > 0 可任意指定。',23,MINT)
        # 始终使用深色图，第二句随“加厚”增大管径。
        width = .01 if cue==0 else max(.01,ease(part*1.8)) if cue==1 else 1.
        route = path_between(START,'1101')
        tree(im,route,8,thick=width)
    else:
        headings(im,'开放问题  /  内禀希尔伯特知识时空理论',['有限的 AI，','无限的知识。'],['寻找捷径本身也有成本。','判定公式可满足，总有多项式时间的方法吗？'],dark=True)
        radial(im,t,True)
        label(im,76,683,'研究文稿  github.com/xdgydkxc/knowledge-geometry',22,MINT)
    caption(im,line,dark)
    d.rectangle((0,H-6,round(W*overall),H),fill=MINT if dark else TEAL)
    return im


def main():
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        timeline = []
        sound = tmp/'voice.wav'
        rate = 24000
        with wave.open(str(sound),'wb') as audio:
            audio.setparams((1,2,rate,0,'NONE','not compressed'))
            for s,(_,lines) in enumerate(SCENES):
                for k,line in enumerate(lines):
                    aiff = tmp/'cue.aiff'
                    aiff.unlink(missing_ok=True)
                    subprocess.run(['say','-v','Tingting','-r','208','-o',str(aiff),line],check=True)
                    pcm = subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(aiff),'-ar',str(rate),'-ac','1','-f','s16le','-'])
                    if len(pcm)<rate//2:
                        raise RuntimeError('旁白音频过短：'+line)
                    lead = 6 if k==0 else 2
                    tail = 18 if k==len(lines)-1 else 5
                    count = lead+ceil(len(pcm)/2/rate*FPS)+tail
                    audio.writeframes(bytes(lead*rate//FPS*2)+pcm+bytes((count-lead)*rate//FPS*2-len(pcm)))
                    timeline.append((s,k,line,count))
        total = sum(item[-1] for item in timeline)
        encoded = tmp/'film.mp4'
        cmd = ['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}',
               '-r',str(FPS),'-i','-','-i',str(sound),'-c:v','libx264','-preset','veryfast','-crf','18',
               '-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',str(encoded)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as enc:
            elapsed = 0
            for s,k,line,count in timeline:
                if k==0:
                    start = elapsed
                    print(SCENES[s][0],flush=True)
                for i in range(count):
                    frame = render(s,k,i/(count-1),(elapsed-start)/FPS,line,(elapsed+1)/total)
                    enc.stdin.write(frame.tobytes())
                    elapsed += 1
            enc.stdin.close()
            if enc.wait():
                raise RuntimeError('影片编码失败')
        import shutil
        shutil.move(encoded,OUTPUT)
        print(f'{OUTPUT}  {total/FPS:.2f} 秒')


if __name__ == '__main__':
    main()
