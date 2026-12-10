#!/usr/bin/env python3
"""Convert a .docx to Markdown, translating OMML equations to LaTeX.

Usage: python3 tools/docx_to_md.py INPUT.docx OUTPUT.md
"""

from __future__ import annotations

import re
import sys

from docx import Document
from docx.oxml.ns import qn

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

# ---------------------------------------------------------------- LaTeX tables

SYM = {
    "\u2212": "-",              # minus
    "\u00d7": r"\times ",
    "\u00b7": r"\cdot ",
    "\u22c5": r"\cdot ",
    "\u2264": r"\le ",
    "\u2265": r"\ge ",
    "\u2260": r"\ne ",
    "\u2248": r"\approx ",
    "\u2261": r"\equiv ",
    "\u2245": r"\cong ",
    "\u223c": r"\sim ",
    "\u221d": r"\propto ",
    "\u2192": r"\to ",
    "\u2190": r"\leftarrow ",
    "\u21d2": r"\Rightarrow ",
    "\u2933": r"\rightsquigarrow ",
    "\u27f3": r"\rightsquigarrow ",
    "\u221e": r"\infty ",
    "\u2202": r"\partial ",
    "\u2207": r"\nabla ",
    "\u2200": r"\forall ",
    "\u2203": r"\exists ",
    "\u2208": r"\in ",
    "\u2209": r"\notin ",
    "\u222a": r"\cup ",
    "\u2229": r"\cap ",
    "\u2295": r"\oplus ",
    "\u2297": r"\otimes ",
    "\u2299": r"\odot ",
    "\u2a00": r"\bigoplus ",
    "\u2a01": r"\bigoplus ",
    "\u2a06": r"\bigsqcup ",
    "\u22c3": r"\bigcup ",
    "\u22c2": r"\bigcap ",
    "\u2211": r"\sum ",
    "\u222b": r"\int ",
    "\u220f": r"\prod ",
    "\u22ef": r"\cdots ",
    "\u2026": r"\ldots ",
    "\u22ee": r"\vdots ",
    "\u22f1": r"\ddots ",
    "\u27e8": r"\langle ",
    "\u27e9": r"\rangle ",
    "\u27e6": r"\llbracket ",
    "\u27e7": r"\rrbracket ",
    "\u230a": r"\lfloor ",
    "\u230b": r"\rfloor ",
    "\u2308": r"\lceil ",
    "\u2309": r"\rceil ",
    "\u2016": r"\|",
    "\u2225": r"\|",
    "\u27c2": r"\perp ",
    "\u2218": r"\circ ",
    "\u2032": r"\prime ",
    "\u2033": r"\prime\prime ",
    "\u221a": r"\surd ",
    "{": r"\{",
    "}": r"\}",
    "\u2113": r"\ell ",
    "\u2102": r"\mathbb{C}",
    "\u211d": r"\mathbb{R}",
    "\u2115": r"\mathbb{N}",
    "\u2124": r"\mathbb{Z}",
    "\u211a": r"\mathbb{Q}",
    "\u03b1": r"\alpha ", "\u03b2": r"\beta ", "\u03b3": r"\gamma ",
    "\u03b4": r"\delta ", "\u03b5": r"\varepsilon ", "\u03b6": r"\zeta ",
    "\u03b7": r"\eta ", "\u03b8": r"\theta ", "\u03b9": r"\iota ",
    "\u03ba": r"\kappa ", "\u03bb": r"\lambda ", "\u03bc": r"\mu ",
    "\u03bd": r"\nu ", "\u03be": r"\xi ", "\u03c0": r"\pi ",
    "\u03c1": r"\rho ", "\u03c3": r"\sigma ", "\u03c4": r"\tau ",
    "\u03c5": r"\upsilon ", "\u03c6": r"\varphi ", "\u03c7": r"\chi ",
    "\u03c8": r"\psi ", "\u03c9": r"\omega ",
    "\u0393": r"\Gamma ", "\u0394": r"\Delta ", "\u0398": r"\Theta ",
    "\u039b": r"\Lambda ", "\u039e": r"\Xi ", "\u03a0": r"\Pi ",
    "\u03a3": r"\Sigma ", "\u03a6": r"\Phi ", "\u03a8": r"\Psi ",
    "\u03a9": r"\Omega ",
}

SPACES = {
    "\u2001": r"\quad ",
    "\u2002": r"\enspace ",
    "\u2003": r"\quad ",
    "\u2005": r"\ ",
    "\u2009": r"\, ",
    "\u200b": "",
    "\u3000": r"\quad ",
    "\u00a0": r"\ ",
}

# Words Word stores in "plain" (upright) style that have a real LaTeX operator.
UPRIGHT = {
    "log": r"\log ", "ln": r"\ln ", "exp": r"\exp ",
    "max": r"\max ", "min": r"\min ", "sup": r"\sup ", "inf": r"\inf ",
    "lim": r"\lim ", "det": r"\det ", "dim": r"\dim ",
    "sin": r"\sin ", "cos": r"\cos ", "tan": r"\tan ",
    "Cov": r"\operatorname{Cov}", "Var": r"\operatorname{Var}",
    "Tr": r"\operatorname{Tr}", "rank": r"\operatorname{rank}",
    "softmax": r"\operatorname{softmax}",
}

SCR = {
    "script": "mathcal",
    "double-struck": "mathbb",
    "fraktur": "mathfrak",
    "sans-serif": "mathsf",
    "monospace": "mathtt",
    "roman": "mathrm",
}

NARY = {
    "\u2211": r"\sum ", "\u222b": r"\int ", "\u220f": r"\prod ",
    "\u222c": r"\iint ", "\u222d": r"\iiint ", "\u222e": r"\oint ",
    "\u22c3": r"\bigcup ", "\u22c2": r"\bigcap ",
    "\u2a06": r"\bigsqcup ", "\u2a01": r"\bigoplus ",
}

DELIM = {
    "(": "(", ")": ")", "[": "[", "]": "]",
    "{": r"\{", "}": r"\}",
    "|": "|", "\u2016": r"\|", "\u2225": r"\|",
    "\u27e8": r"\langle", "\u27e9": r"\rangle",
    "\u3008": r"\langle", "\u3009": r"\rangle",
    "\u230a": r"\lfloor", "\u230b": r"\rfloor",
    "\u2308": r"\lceil", "\u2309": r"\rceil",
    "<": r"\langle", ">": r"\rangle",
}

ACCENT = {
    "\u0302": r"\hat", "\u0303": r"\tilde", "\u0304": r"\bar",
    "\u0305": r"\overline", "\u0307": r"\dot", "\u0308": r"\ddot",
    "\u20d7": r"\vec", "\u030c": r"\check", "\u0301": r"\acute",
    "\u0300": r"\grave", "\u0306": r"\breve",
}


def m_attr(pr, name, default=None):
    if pr is None:
        return default
    el = pr.find(M + name)
    if el is None:
        return default
    val = el.get(M + "val")
    return default if val is None else val


def m_on(pr, name):
    """True when an OMML on/off property such as <m:subHide/> is set."""
    if pr is None:
        return False
    el = pr.find(M + name)
    if el is None:
        return False
    return el.get(M + "val") not in ("0", "false", "off")


def w_off(rpr, name):
    """True when a Word on/off run property such as <w:b/> is explicitly off."""
    el = rpr.find(W + name) if rpr is not None else None
    if el is None:
        return None
    return el.get(W + "val") in ("0", "false", "off")


def text_to_latex(text, scr=None, upright=False):
    out = []
    buf = []

    def flush():
        if buf:
            word = "".join(buf)
            buf.clear()
            if scr:
                out.append("\\" + SCR[scr] + "{" + word + "}")
            elif upright and word in UPRIGHT:
                out.append(UPRIGHT[word])
            elif upright:
                out.append(r"\mathrm{" + word + "}")
            else:
                out.append(word)

    for ch in text:
        if ch.isspace():
            flush()
            out.append(SPACES.get(ch, " "))
            continue
        if ch.isascii() and ch.isalpha():
            buf.append(ch)
            continue
        flush()
        if ch in SYM:
            out.append(SYM[ch])
        elif scr and ch.isalpha():
            out.append("\\" + SCR[scr] + "{" + ch + "}")
        else:
            out.append(ch)
    flush()
    return "".join(out)


STYLE_CHAIN = re.compile(r"(?:\\\w+\{[A-Za-z]\})+")


def tidy_latex(tex):
    """Merge chains like \\mathrm{c}\\mathrm{o} -> \\mathrm{co}."""
    def repl(match):
        chain = match.group(0)
        items = re.findall(r"\\(\w+)\{([A-Za-z])\}", chain)
        if len({cmd for cmd, _ in items}) != 1:
            return chain
        return "\\" + items[0][0] + "{" + "".join(ch for _, ch in items) + "}"

    prev = None
    while prev != tex:
        prev = tex
        tex = STYLE_CHAIN.sub(repl, tex)
    return tex


def conv_math(el):
    if el is None:
        return ""
    tag = el.tag
    if not isinstance(tag, str):          # comments, PIs
        return ""

    if tag == M + "r":
        rpr = el.find(M + "rPr")
        scr = m_attr(rpr, "scr") if rpr is not None else None
        sty = m_attr(rpr, "sty") if rpr is not None else None
        text = "".join(t.text or "" for t in el.findall(M + "t"))
        return text_to_latex(text, scr=scr, upright=(sty == "p"))
    if tag == W + "r":
        return text_to_latex("".join(t.text or "" for t in el.findall(W + "t")))
    if tag == M + "t":
        return text_to_latex(el.text or "")

    if tag == M + "oMathPara":
        return tidy_latex("".join(conv_math(c) for c in el if c.tag == M + "oMath"))
    if tag == M + "oMath":
        return tidy_latex("".join(conv_math(c) for c in el if c.tag != M + "oMathParaPr"))

    if tag == M + "sSub":
        return conv_math(el.find(M + "e")) + "_{" + conv_math(el.find(M + "sub")) + "}"
    if tag == M + "sSup":
        return conv_math(el.find(M + "e")) + "^{" + conv_math(el.find(M + "sup")) + "}"
    if tag == M + "sSubSup":
        return (conv_math(el.find(M + "e")) + "_{" + conv_math(el.find(M + "sub"))
                + "}^{" + conv_math(el.find(M + "sup")) + "}")
    if tag == M + "sPre":
        return ("{}_{" + conv_math(el.find(M + "sub")) + "}^{"
                + conv_math(el.find(M + "sup")) + "}" + conv_math(el.find(M + "e")))

    if tag == M + "f":
        return "\\frac{" + conv_math(el.find(M + "num")) + "}{" + conv_math(el.find(M + "den")) + "}"

    if tag == M + "rad":
        pr = el.find(M + "radPr")
        body = conv_math(el.find(M + "e"))
        deg = el.find(M + "deg")
        if deg is not None and not m_on(pr, "degHide"):
            return "\\sqrt[" + conv_math(deg) + "]{" + body + "}"
        return "\\sqrt{" + body + "}"

    if tag == M + "d":
        pr = el.find(M + "dPr")
        beg = m_attr(pr, "begChr")
        end = m_attr(pr, "endChr")
        sep = m_attr(pr, "sepChr")
        parts = [conv_math(e) for e in el.findall(M + "e")]
        body = (" " + sep + " " if sep else "").join(parts)
        if beg is None and end is None:
            return body
        left = "\\left" + DELIM.get(beg, beg) if beg else "\\left."
        right = "\\right" + DELIM.get(end, end) if end else "\\right."
        return left + body + right

    if tag == M + "nary":
        pr = el.find(M + "naryPr")
        ch = m_attr(pr, "chr", "\u222b")
        out = NARY.get(ch) or ("\\mathop{" + (SYM.get(ch) or ch) + "}")
        sub = el.find(M + "sub")
        sup = el.find(M + "sup")
        if sub is not None and not m_on(pr, "subHide"):
            out += "_{" + conv_math(sub) + "}"
        if sup is not None and not m_on(pr, "supHide"):
            out += "^{" + conv_math(sup) + "}"
        body = el.find(M + "e")
        return out + " " + conv_math(body) if body is not None else out

    if tag == M + "func":
        return conv_math(el.find(M + "fName")) + " " + conv_math(el.find(M + "e"))

    if tag == M + "limLow":
        return conv_math(el.find(M + "e")) + "_{" + conv_math(el.find(M + "lim")) + "}"
    if tag == M + "limUpp":
        return conv_math(el.find(M + "e")) + "^{" + conv_math(el.find(M + "lim")) + "}"

    if tag == M + "acc":
        pr = el.find(M + "accPr")
        ch = m_attr(pr, "chr", "\u0302")
        cmd = ACCENT.get(ch, r"\hat")
        if cmd == r"\overline":
            return "\\overline{" + conv_math(el.find(M + "e")) + "}"
        return cmd + "{" + conv_math(el.find(M + "e")) + "}"

    if tag == M + "bar":
        pr = el.find(M + "barPr")
        pos = m_attr(pr, "pos", "bot")
        body = conv_math(el.find(M + "e"))
        return ("\\overline{" if pos == "top" else "\\underline{") + body + "}"

    if tag == M + "m":
        rows = []
        for mr in el.findall(M + "mr"):
            rows.append(" & ".join(conv_math(e) for e in mr.findall(M + "e")))
        return "\\begin{pmatrix}" + r" \\ ".join(rows) + "\\end{pmatrix}"

    if tag == M + "eqArr":
        rows = [conv_math(e) for e in el.findall(M + "e")]
        return r" \\ ".join(rows)

    # Structural containers (oMath, e, num, den, sub, sup, deg, lim, fName,
    # box, groupChr, ...) and property elements: recurse, ignoring properties.
    if tag.endswith("Pr"):
        return ""
    return "".join(conv_math(c) for c in el)


# ------------------------------------------------------------ plain text layer

MD_ESCAPE = {
    "\\": r"\\",
    "*": r"\*",
    "_": r"\_",
    "`": r"\`",
}


def esc(text):
    return "".join(MD_ESCAPE.get(ch, ch) for ch in text)


def w_run(r):
    rpr = r.find(W + "rPr")
    bold = w_off(rpr, "b") is False
    ital = w_off(rpr, "i") is False
    text = "".join(t.text or "" for t in r.findall(W + "t"))
    return text, bold, ital


def wrap_emphasis(text, mark):
    core = text.strip()
    if not core:
        return text
    lead = text[: len(text) - len(text.lstrip())]
    trail = text[len(text.rstrip()):]
    return lead + mark + core + mark + trail


class Converter:
    def __init__(self, path):
        self.doc = Document(path)
        self.rels = self.doc.part.rels

    # -- inline -----------------------------------------------------------
    def inline_segments(self, p):
        segs = []
        for ch in (p._p if hasattr(p, '_p') else p):
            tag = ch.tag
            if not isinstance(tag, str):
                continue
            if tag == W + "r":
                text, bold, ital = w_run(ch)
                if text:
                    segs.append(["text", text, bold, ital])
            elif tag == W + "hyperlink":
                text = "".join(t.text or "" for t in ch.findall(".//" + W + "t"))
                rid = ch.get(R + "id")
                url = self.rels[rid].target_ref if rid else ""
                if text:
                    segs.append(["link", text, url])
            elif tag == M + "oMath":
                segs.append(["math", conv_math(ch), False])
            elif tag == M + "oMathPara":
                segs.append(["math", conv_math(ch), True])
            elif tag == W + "fldSimple":
                text = "".join(t.text or "" for t in ch.findall(".//" + W + "t"))
                if text:
                    segs.append(["text", text, False, False])
        # merge adjacent equal-format text runs
        merged = []
        for seg in segs:
            if (seg[0] == "text" and merged and merged[-1][0] == "text"
                    and merged[-1][2] == seg[2] and merged[-1][3] == seg[3]):
                merged[-1][1] += seg[1]
            else:
                merged.append(seg)
        return merged

    def render_inline(self, p):
        out = []
        for seg in self.inline_segments(p):
            if seg[0] == "text":
                s = esc(seg[1])
                if seg[2] and seg[3]:
                    s = wrap_emphasis(s, "***")
                elif seg[2]:
                    s = wrap_emphasis(s, "**")
                elif seg[3]:
                    s = wrap_emphasis(s, "*")
                out.append(s)
            elif seg[0] == "link":
                out.append("[" + esc(seg[1]) + "](" + seg[2] + ")")
            else:  # math
                latex = " ".join(seg[1].split())
                if seg[2]:
                    out.append("$$" + latex + "$$")
                else:
                    out.append("$" + latex + "$")
        return "".join(out)

    # -- blocks -----------------------------------------------------------
    def paragraph(self, p):
        style = p.style.name if p.style is not None else ""
        segs = self.inline_segments(p)
        has_display = any(s[0] == "math" and s[2] for s in segs)

        if style == "Title":
            return "# " + self.render_inline(p).strip()
        if style in ("Subtitle", "Subheading"):
            return self.render_inline(p).strip()
        if style.startswith("Heading "):
            level = int(style.split()[-1]) + 1
            return "#" * level + " " + self.render_inline(p).strip()

        if has_display:
            blocks = []
            buf = []
            for seg in segs:
                if seg[0] == "math" and seg[2]:
                    if buf:
                        blocks.append(self._render_seg_list(buf))
                        buf = []
                    blocks.append("$$\n" + " ".join(seg[1].split()) + "\n$$")
                else:
                    buf.append(seg)
            if buf:
                blocks.append(self._render_seg_list(buf))
            return "\n\n".join(b for b in blocks if b.strip())

        return self.render_inline(p).strip()

    def _render_seg_list(self, segs):
        return self.render_inline_from_segs(segs).strip()

    def render_inline_from_segs(self, segs):
        out = []
        for seg in segs:
            if seg[0] == "text":
                s = esc(seg[1])
                if seg[2] and seg[3]:
                    s = wrap_emphasis(s, "***")
                elif seg[2]:
                    s = wrap_emphasis(s, "**")
                elif seg[3]:
                    s = wrap_emphasis(s, "*")
                out.append(s)
            elif seg[0] == "link":
                out.append("[" + esc(seg[1]) + "](" + seg[2] + ")")
            else:
                out.append("$" + " ".join(seg[1].split()) + "$")
        return "".join(out)

    def table_cell(self, cell):
        parts = []
        for p in cell.paragraphs:
            txt = self.render_inline(p).strip().replace("|", r"\|")
            if txt:
                parts.append(txt)
        return "<br>".join(parts)

    def table(self, tbl):
        rows = []
        for row in tbl.rows:
            rows.append([self.table_cell(c) for c in row.cells])
        if not rows:
            return ""
        ncol = max(len(r) for r in rows)
        rows = [r + [""] * (ncol - len(r)) for r in rows]
        lines = ["| " + " | ".join(rows[0]) + " |",
                 "| " + " | ".join(["---"] * ncol) + " |"]
        for r in rows[1:]:
            lines.append("| " + " | ".join(r) + " |")
        return "\n".join(lines)

    def convert(self):
        body = self.doc.element.body
        blocks = []
        for child in body:
            if child.tag == W + "p":
                block = self.paragraph(self._wrap_p(child))
                if block.strip():
                    blocks.append(block)
            elif child.tag == W + "tbl":
                from docx.table import Table
                block = self.table(Table(child, self.doc))
                if block.strip():
                    blocks.append(block)
        text = "\n\n".join(blocks)
        return text.rstrip() + "\n"

    def _wrap_p(self, p_el):
        from docx.text.paragraph import Paragraph
        return Paragraph(p_el, self.doc)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    md = Converter(src).convert()
    with open(dst, "w", encoding="utf-8") as fh:
        fh.write(md)
    print(f"wrote {dst} ({len(md)} chars)")


if __name__ == "__main__":
    main()
