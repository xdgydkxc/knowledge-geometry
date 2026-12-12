"""生成深色 4:3 的 k 粒子介绍。复用同目录的矢量渲染器、配音和接片帧。"""
import argparse
import tempfile
from pathlib import Path

from 生成时钟差与知识空泡 import W, H, label, line, render_movies
from 生成概率选择前导片 import fade, grow, NS, voice_track
from 生成研究片头 import splice_frame

HERE = Path(__file__).resolve().parent
OUT = HERE/'知识时空中的k粒子（深色）.svg'
DURATION = 13
CUES = [
    (.18, '词语、数字和字母，都可以是 k 粒子。'),
    (4.16, '光依次经过这些粒子，输出就逐词写下。'),
    (8.76, '一条光迹，一次输出。整句话也是知识。'),
]
# 节点、逐词显示和轨迹共用同一组坐标与抵达时刻。
# 最后一项是标签相对节点的基线偏移，避开入射和离开的轨迹。
PARTICLES = {
    '灭霸': (215, 461, 60), '是': (906, 389, -26), '爸爸': (525, 587, 60),
    '的': (592, 262, -26), '灭建国': (1162, 573, 60),
    '1': (255, 215, 60), '2': (142, 626, 60), '3': (786, 609, 60),
    '4': (1191, 232, 60), 'a': (821, 165, 60),
}
ROUTE = [('灭霸',3.30), ('的',4.65), ('爸爸',5.89), ('是',7.32), ('灭建国',8.78)]


def diagram():
    grid=[]
    for x in range(108,1340,84):
        grid.append(line(x,130,x,713,'stroke="var(--grid)"'))
    for y in range(138,714,84):
        grid.append(line(82,y,1358,y,'stroke="var(--grid)"'))
    tracks=[]
    markers=[]
    for (word,t),(next_word,arrival) in zip(ROUTE,ROUTE[1:]):
        x,y,_=PARTICLES[word]
        a,b,_=PARTICLES[next_word]
        path=f'M{x} {y} L{a} {b}'
        tracks.append(grow(path,t,arrival-t))
        markers.append(f'<circle r="8" fill="var(--teal)" visibility="hidden">'
                       f'<set attributeName="visibility" to="visible" begin="{t}s" end="{arrival}s"/>'
                       f'<animateMotion path="{path}" begin="{t}s" dur="{arrival-t:.4f}s" fill="freeze"/>'
                       '</circle>')
    arrivals=dict(ROUTE)
    points=[]
    for word,(x,y,offset) in PARTICLES.items():
        stroke='stroke="var(--muted)" stroke-width="3"'
        points.append(f'<circle cx="{x}" cy="{y}" r="9" fill="var(--bg)" {stroke}/>')
        points.append(label(x,y+offset,word,48,'text-anchor="middle"'))
        if word in arrivals:
            t=arrivals[word]
            highlight=(f'<circle cx="{x}" cy="{y}" r="9" fill="var(--teal)"/>'
                       +label(x,y+offset,word,48,'text-anchor="middle" fill="var(--teal)"'))
            points.append(fade(t,t+.10,highlight))
    # 各词显示在同一文本基线上，按抵达顺序紧接上一个词。
    output=[label(82,852,'本次输出',30,'fill="var(--muted)"')]
    cursor=304
    for word,t in ROUTE:
        output.append(fade(t,t+.12,label(cursor,863,word,64)))
        cursor+=64*len(word)
    return (''.join(grid+tracks+points+markers)
            +line(82,743,1358,743,'stroke="var(--grid)" stroke-width="1.6"')
            +''.join(output))


def make_svg():
    style,still=splice_frame()
    heading=label(82,80,'知识时空中的 k 粒子',54,'font-weight="500"')
    captions=[]
    for i,(start,words) in enumerate(CUES):
        text=fade(start,start+.12,label(82,1014,words,36))
        if i+1<len(CUES):
            end=CUES[i+1][0]
            text=fade(end-.18,end,text,False)
        captions.append(text)
    banner=heading+line(82,965,1358,965,'stroke="var(--grid)" stroke-width="1.6"')+''.join(captions)
    body=fade(12.02,12.61,banner+diagram(),False)
    # 片头与下一段原有的接点相同，插入本段后两端均可按帧衔接。
    page=(f'<svg xmlns="{NS}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
          'role="img" aria-labelledby="k-title k-desc"><title id="k-title">知识时空中的 k 粒子</title>'
          '<desc id="k-desc">十个词语或符号散布在知识时空中。'
          '光依次经过灭霸、的、爸爸、是、灭建国，同步组成一条完整输出。</desc>'
          f'<style>{style}</style><rect width="100%" height="100%" fill="var(--bg)"/>'
          f'<g fill="var(--ink)">{fade(0,.45,still,False)}{fade(.12,.60,body)}'
          f'{fade(12.42,12.88,still)}</g></svg>')
    OUT.write_text(page,encoding='utf-8')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--svg-only',action='store_true')
    args=parser.parse_args()
    make_svg()
    if not args.svg_only:
        with tempfile.TemporaryDirectory() as temp:
            audio=voice_track(Path(temp),cues=CUES,duration=DURATION,speed=235)
            render_movies(OUT,duration=DURATION,active_until=DURATION,narration=audio,
                          variants=(('dark',''),))
