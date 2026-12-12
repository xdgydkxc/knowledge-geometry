"""生成 8 秒深色片头。运行 python3 生成研究片头.py，或加 --svg-only。
和同目录的概率选择片段共用调色板、版式、渲染器与配音环境。
"""
import argparse
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET

from 生成时钟差与知识空泡 import H, W, label, line, render_movies
from 生成概率选择前导片 import NS, OUT as NEXT_SHOT, centered, fade

HERE = Path(__file__).resolve().parent
TITLE = 'P 与 NP：求解难度的知识几何研究'
OUT = HERE/'P与NP：求解难度的知识几何研究（片头）.svg'
DURATION = 8
SUBTITLES = [
    (0, '我们尝试把发现方法、选择路径'),
    (2.47, '和执行计算所需的资源，'),
    (4.22, '统一表示为知识时空中的有效传播成本。'),
]


def splice_frame():
    root = ET.parse(NEXT_SHOT).getroot()
    style = root.find(f'{{{NS}}}style').text
    for parent in root.iter():
        for child in list(parent):
            tag = child.tag.split('}')[-1]
            # 该片段的动画起始值均写在父元素上，零时刻的淡入元素透明。
            if tag in ('animate', 'animateTransform') or child.get('opacity') == '0':
                parent.remove(child)
    still = ''.join(ET.tostring(el, encoding='unicode') for el in root
                    if el.tag.split('}')[-1] in ('defs', 'rect', 'g'))
    return style, still


def write_svg():
    style, still = splice_frame()
    cx = W/2
    eq = (centered(cx-196, 530, 'P', 174, 'class="math"')
          + centered(cx+182, 530, 'NP', 174, 'class="math"')
          + centered(cx-32, 510, '=', 113, 'fill="var(--teal)"')
          + centered(cx-32, 410, '?', 60, 'class="math" fill="var(--teal)"'))
    formula = ('<g><animateTransform attributeName="transform" type="translate" '
               'from="0 0" to="0 -67" begin=".60s" dur=".85s" fill="freeze"/>'
               + eq + '</g>')
    title = centered(cx, 618, TITLE, 65, 'font-weight="500"')
    captions = []
    for i, (start, words) in enumerate(SUBTITLES):
        caption = label(82, 1014, words, 36)
        if i:
            caption = fade(start, start+.12, caption)
        if i+1<len(SUBTITLES):
            end = SUBTITLES[i+1][0]
            caption = fade(end-.12, end, caption, False)
        captions.append(caption)
    shot = (formula + fade(.98, 1.65, title)
            + line(82, 965, 1358, 965, 'stroke="var(--grid)" stroke-width="1.6"')
            + ''.join(captions))
    result = (f'<svg xmlns="{NS}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
              'role="img" aria-labelledby="intro-title intro-desc">'
              f'<title id="intro-title">{TITLE}</title><desc id="intro-desc">'
              '先呈现 P 与 NP 的开放问题，随后以陈述式介绍知识几何的研究方向。</desc>'
              f'<style>{style}</style><rect width="100%" height="100%" fill="var(--bg)"/>'
              '<g fill="var(--ink)">'+fade(7.58,7.90,shot,False)+fade(7.65,7.95,still)+'</g></svg>')
    OUT.write_text(result, encoding='utf-8')


def make_narration(folder):
    voice = folder/'speech.aiff'
    subprocess.run(['say', '-v', 'Tingting', '-r', '245', '-o', str(voice),
                    ''.join(words for _,words in SUBTITLES)], check=True)
    length = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration',
                                            '-of','csv=p=0',str(voice)], text=True))
    if not 0 < length <= DURATION-.15:
        raise ValueError('旁白长度超出片头时间')
    audio = folder/'speech.wav'
    subprocess.run(['ffmpeg','-v','error','-i',str(voice),'-af','adelay=80,apad',
                    '-t',str(DURATION),'-ar','24000','-ac','1',str(audio)],check=True)
    return audio


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--svg-only', action='store_true')
    options = parser.parse_args()
    write_svg()
    if not options.svg_only:
        with tempfile.TemporaryDirectory() as temp:
            render_movies(OUT, duration=DURATION, active_until=DURATION,
                          narration=make_narration(Path(temp)), variants=(('dark',''),))
