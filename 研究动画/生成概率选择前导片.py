"""重制 4:3 中文前导片。与生成时钟差与知识空泡.py 共用渲染器。
运行 python3 生成概率选择前导片.py（依赖同目录的空泡 SVG 及 macOS 系统语音）。
"""
import argparse
import subprocess
import tempfile
import wave
import xml.etree.ElementTree as ET
from pathlib import Path

from 生成时钟差与知识空泡 import H, W, label, line, render_movies

HERE = Path(__file__).resolve().parent
OUT = HERE/'从概率选择到传播成本（深色）.svg'
NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)
DURATION = 15
CUES = [
    (.20, '两种说法都进入知识时空。'),
    (2.85, '它接着说：“不对，就是。”改口也保留。'),
    (7.10, '要可靠观察少见的续写，常需多次尝试。'),
    (10.75, '能否用传播的快慢，表达可靠抵达的计算成本？'),
]


def fade(start, end, content, incoming=True):
    a,b=(0,1) if incoming else (1,0)
    return (f'<g opacity="{a}"><animate attributeName="opacity" from="{a}" to="{b}" '
            f'begin="{start}s" dur="{end-start:.4f}s" fill="freeze"/>{content}</g>')


def grow(path, start, duration):
    return (f'<path d="{path}" fill="none" stroke="var(--teal)" stroke-width="4" '
            f'pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1">'
            f'<animate attributeName="stroke-dashoffset" from="1" to="0" begin="{start}s" '
            f'dur="{duration}s" fill="freeze"/></path>')


def centered(x,y,text,size,attrs=''):
    return label(x,y,text,size,'text-anchor="middle" '+attrs)


def branches():
    mid=465
    prefix=label(82,mid+21,'灭霸的爸爸',62)
    arms=[prefix,grow(f'M404 {mid} H445',.12,.30),
          fade(.38,.53,f'<circle cx="445" cy="{mid}" r="5.5" fill="var(--teal)"/>')]
    compare=[]
    for sign,choice,p in [(-1,'是','99%'),(1,'不是','1%')]:
        y=mid+sign*101
        arms.extend([grow(f'M445 {mid} Q466 {mid} 491 {mid+sign*48} T549 {y} H570',.42,.72),
                     fade(.90,1.25,centered(654,y+20,choice,58)),
                     grow(f'M728 {y} H797',1.19,.48),
                     fade(1.5,1.8,label(815,y+21,'灭建国',62))])
        compare.append(centered(550,y-22 if sign<0 else y+45,p,35,'class="math" fill="var(--teal)"'))
    compare.append(centered(445,mid-144,'示例概率',27,'fill="var(--muted)"'))
    arms.append(fade(.96,1.4,''.join(compare)))
    # 直接接在已有文本后，保留同一条历史中改口前后的全部输出。
    y=mid+101
    arms.append(fade(3.05,3.37,label(1001,y+21,'，不对',55)))
    arms.append(fade(3.64,3.98,label(1166,y+21,'，就是',55)))
    return ('<g><animateTransform attributeName="transform" type="translate" from="0 0" to="0 -97" '
            'begin="6.49s" dur=".55s" fill="freeze"/>'+''.join(arms)+'</g>')


def trial_plot():
    # 同一二元分布的一组可能样本；不从样本估算屏幕上的模型概率。
    x0,x1=250,1284
    n=100
    rare=63
    content=[label(155,607,'从原前缀独立重试',36),
             label(x1,607,'一组可能的结果',28,'text-anchor="end" fill="var(--muted)"')]
    for y,word in [(694,'是'),(778,'不是')]:
        content.extend([label(199,y+10,word,30,'text-anchor="end"'),
                        line(x0-8,y,x1+8,y,'stroke="var(--grid)" stroke-width="1.7"')])
    for i in range(n):
        x=x0+i*(x1-x0)/(n-1)
        y=778 if i==rare else 694
        mark=line(x,y-14,x,y+14,'stroke="var(--teal)" stroke-width="4.5"')
        content.append(fade(7.10+2.48*i/(n-1),7.19+2.48*i/(n-1),mark))
    content.append(label(x0,846,'每个标记记录一次尝试的首个分叉',27,'fill="var(--muted)"'))
    return fade(6.75,7.08,''.join(content))


def first_frame():
    root=ET.parse(HERE/'时钟差与知识空泡.svg').getroot()
    # 取后片 t=0 时的同一幅矢量画面，保留样式、图例、坐标系和两只钟。
    for parent in root.iter():
        for child in list(parent):
            name=child.tag.split('}')[-1]
            if name=='set':
                if float(child.get('begin','0s').rstrip('s'))==0:
                    parent.set(child.attrib['attributeName'],child.attrib['to'])
                parent.remove(child)
            elif name in ('animate','animateTransform'):
                parent.remove(child)
    return root


def make_svg():
    frame=first_frame()
    style=frame.find(f'{{{NS}}}style').text
    # 固定深色调色板，独立 SVG 在浅色系统上也按深色绘制。
    style += ':root { --bg:#161e20; --ink:#e0eae6; --muted:#a2b6b3; --grid:#2a3536; --axis:#657b78; --teal:#62c7b5; --orange:#d58d59 }'
    diagram=''.join(ET.tostring(c,encoding='unicode') for c in frame
                    if c.tag.split('}')[-1] in ('defs','rect','g'))
    base=line(82,965,1358,965,'stroke="var(--grid)" stroke-width="1.6"')
    first=label(82,1014,'两种说法都进入知识时空。概率描述模型怎样续写。',36)
    correction=label(82,1014,'同一次运行还可以改口，先前的输出也保留在这条历史里。',36)
    repeat=label(82,1014,'少见的续写也可能一次出现。可靠观察通常需要多次尝试。',36)
    question=label(82,1014,'能否用传播的快慢，表达可靠抵达的计算成本？',36)
    title=label(82,80,'从概率选择到传播成本',54,'font-weight="500"')
    opening=(title+branches()+trial_plot()+base+fade(2.64,2.82,first,False)
             +fade(6.76,6.94,fade(2.84,3.04,correction),False)+fade(6.96,7.16,repeat))
    # 遮住来自下一镜的字幕，先问出研究问题，再回到准确的接点。
    overlay=f'<rect x="0" y="973" width="{W}" height="{H-973}" fill="var(--bg)"/>'+question
    closing=diagram+fade(14.58,14.94,overlay,False)
    result=(f'<svg xmlns="{NS}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
            'aria-labelledby="pretitle predesc"><title id="pretitle">从概率选择到传播成本</title>'
            '<desc id="predesc">同一次运行在否定后仍可改口。两种续写和后续历史都保留，独立重试另行计数。结尾提出钟速几何化问题。</desc>'
            f'<style>{style}</style><rect width="100%" height="100%" fill="var(--bg)"/><g fill="var(--ink)">'
            +fade(10.36,10.83,opening,False)+fade(10.65,11.18,closing)+'</g></svg>')
    OUT.write_text(result,encoding='utf-8')


def voice_track(folder, *, cues=CUES, duration=DURATION, speed=225):
    rate=24000
    buf=bytearray(rate*2*duration)
    for i,(start,text) in enumerate(cues):
        aiff=folder/f'cue{i}.aiff'
        subprocess.run(['say','-v','Tingting','-r',str(speed),'-o',str(aiff),text],check=True)
        sound=subprocess.check_output(['ffmpeg','-v','error','-i',str(aiff),'-ar',str(rate),
                                       '-ac','1','-f','s16le','-'])
        a=round(start*rate)*2
        end=cues[i+1][0] if i+1<len(cues) else duration
        if not sound or a+len(sound)>int(end*rate)*2:
            raise ValueError(f'配音时长超出分镜：{text}')
        buf[a:a+len(sound)]=sound
    out=folder/'旁白.wav'
    with wave.open(str(out),'wb') as wav:
        wav.setparams((1,2,rate,0,'NONE','uncompressed'))
        wav.writeframes(buf)
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--svg-only',action='store_true')
    options=parser.parse_args()
    make_svg()
    if not options.svg_only:
        with tempfile.TemporaryDirectory() as temp:
            render_movies(OUT,duration=DURATION,active_until=DURATION,narration=voice_track(Path(temp)),
                          variants=(('dark',''),))
