"""从随附的单页Word母版生成可检索的PDF参考件，保留母版样式和公式字体。"""

from io import BytesIO
from pathlib import Path
import os
import re
import tempfile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

FOLDER = Path(__file__).resolve().parent
SOURCE = FOLDER.parent / "word-template" / "standard-word-template.docx"
TARGET = FOLDER / "standard-pdf-template.pdf"


def register_fonts():
    """仅嵌入本机已安装字体的使用子集，不用近似字体替换数学符号。"""
    folders = [
        Path("/System/Library/Fonts/Supplemental"),
        Path("/Library/Fonts"),
        Path.home() / "Library/Fonts",
        Path("/Applications/Microsoft Word.app/Contents/Resources/DFonts"),
        Path("/Applications/Microsoft Excel.app/Contents/Resources/DFonts"),
        Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts",
    ]
    if os.getenv("REPORT_FONT_DIR"):
        folders.insert(0, Path(os.environ["REPORT_FONT_DIR"]))
    fonts = {
        "Song": (["Songti.ttc"], 6),
        "SongBold": (["Songti.ttc"], 1),
        "Times": (["Times New Roman.ttf", "times.ttf"], 0),
        "TimesBold": (["Times New Roman Bold.ttf", "timesbd.ttf"], 0),
        "TimesItalic": (["Times New Roman Italic.ttf", "timesi.ttf"], 0),
        "Math": (["Cambria.ttc", "cambria.ttc"], 1),
    }
    for role, (names, index) in fonts.items():
        path = next((p / n for p in folders for n in names if (p / n).is_file()), None)
        if path is None:
            raise FileNotFoundError(f"缺少{names[0]}，请用REPORT_FONT_DIR指定字体目录。")
        pdfmetrics.registerFont(TTFont(role, str(path), subfontIndex=index))


def spans(text, bold=False):
    for run in re.findall(r"[\x00-\x7fσ]+|[^\x00-\x7fσ]+", text):
        face = "Times" if run[0].isascii() or run[0] == "σ" else "Song"
        yield face + ("Bold" if bold else ""), run


def width(text, size, bold=False):
    return sum(pdfmetrics.stringWidth(s, f, size) for f, s in spans(text, bold))


def points(value):
    return value.pt if value else 0


class ReferencePage:
    """只处理母版已有的段落、三线表与公式。超出模板能力时停止导出。"""

    def __init__(self, doc, stream):
        self.doc = doc
        self.section = section = doc.sections[0]
        self.left = section.left_margin.pt
        self.right = section.page_width.pt - section.right_margin.pt
        self.middle = (self.left + self.right) / 2
        self.y = section.page_height.pt - section.top_margin.pt
        self.canvas = Canvas(stream, pagesize=(section.page_width.pt, section.page_height.pt),
                             invariant=True, initialFontName="Times")
        self.canvas.setTitle(doc.paragraphs[0].text)
        self.canvas.setAuthor(doc.core_properties.author or "研究部")
        self.levels = [0, 0, 0]
        self.previous_gap = 0

    def text(self, x, y, text, style, align="left"):
        font = style.font
        size = font.size.pt
        length = width(text, size, font.bold)
        x -= length * {"left": 0, "center": 0.5, "right": 1}[align]
        self.canvas.setFillColor(HexColor("#" + str(font.color.rgb)))
        for face, run in spans(text, font.bold):
            self.canvas.setFont(face, size)
            self.canvas.drawString(x, y, run)
            x += pdfmetrics.stringWidth(run, face, size)

    def rule(self, y, weight, color="#000000"):
        self.canvas.setStrokeColor(HexColor(color))
        self.canvas.setLineWidth(weight)
        self.canvas.line(self.left, y, self.right, y)

    def margins(self):
        s = self.section
        for paragraph, y, right in [
            (s.header.paragraphs[0], s.page_height.pt - s.header_distance.pt - 10, self.right),
            (s.footer.paragraphs[0], s.footer_distance.pt + 2.5, self.middle),
        ]:
            left, other = paragraph.text.split("\t")
            self.text(self.left, y, left, paragraph.style)
            self.text(right, y, other, paragraph.style, "right" if right == self.right else "center")
            self.rule(y + (14 if right == self.middle else -7), 0.5, "#EBE3D6")

    def paragraph(self, paragraph):
        style = paragraph.style
        fmt = style.paragraph_format
        size = style.font.size.pt
        self.y -= max(self.previous_gap, points(fmt.space_before))
        self.previous_gap = points(fmt.space_after)
        text = paragraph.text
        if style.style_id.startswith("Heading"):
            level = int(style.style_id[-1])
            self.levels[level - 1] += 1
            self.levels[level:] = [0] * (3 - level)
            number = ".".join(map(str, self.levels[:level])) + ("." if level == 1 else "")
            text = number + " " + text
            anchor = "heading-" + number
            self.canvas.bookmarkHorizontalAbsolute(anchor, self.y)
            self.canvas.addOutlineEntry(text, anchor, level=level - 1)
        if style.name == "研究公式":
            self.equation(paragraph)
            return
        centered = fmt.alignment == WD_ALIGN_PARAGRAPH.CENTER
        x = self.left + points(fmt.first_line_indent)
        leading = fmt.line_spacing.pt
        while text:
            count = len(text)
            while count and width(text[:count], size, style.font.bold) > self.right - x + 0.1:
                count -= 1
            while count and count < len(text) and text[count] in "，。、；：）":
                count -= 1
            if not count:
                raise ValueError("段落超出版心。")
            self.text(self.middle if centered else x, self.y - (leading + size * .7) / 2,
                      text[:count], style, "center" if centered else "left")
            text = text[count:]
            x = self.left
            self.y -= leading

    def table(self, table):
        self.y -= self.previous_gap
        self.previous_gap = 0
        self.rule(self.y, 1.5)
        for index, row in enumerate(table.rows):
            x = self.left
            if index > 1 and row._tr.xpath("./w:tc/w:tcPr/w:tcBorders/w:top"):
                self.rule(self.y, 0.5)
            for cell in row.cells:
                paragraph = cell.paragraphs[0]
                style = paragraph.style
                right = paragraph.alignment == WD_ALIGN_PARAGRAPH.RIGHT
                if width(cell.text, style.font.size.pt, style.font.bold) > cell.width.pt - 12:
                    raise ValueError(f"请检查表格列宽。字段为{cell.text}")
                self.text(x + (cell.width.pt - 6 if right else 6), self.y - 14.5,
                          cell.text, style, "right" if right else "left")
                x += cell.width.pt
            self.y -= 22.5
            if index == 0:
                self.rule(self.y, 0.75)
        self.rule(self.y, 1.5)

    def equation(self, paragraph):
        # 读取母版的原生分式、上划线与根式。结构变化时禁止沿用旧公式。
        math = paragraph._p.find(qn("m:oMath"))
        runs = [t.text.strip() for t in math.iter(qn("m:t"))]
        if (runs != ["IR", "=", "IC", "σ", "(", "IC", ")", "×", "N"]
                or any(math.find(".//" + qn("m:" + key)) is None for key in ("f", "bar", "rad"))):
            raise ValueError("母版公式已变化，需要核对数学版式。")
        canvas = self.canvas
        mid, y = self.middle, self.y - 17
        canvas.setFillColor(HexColor("#1E1B18"))
        canvas.setStrokeColor(HexColor("#1E1B18"))
        canvas.setLineWidth(0.55)
        for face, x, dy, size, token in [
            ("TimesItalic", -37, 0, 12, runs[0]), ("Math", -24, 0, 12, runs[1]),
            ("TimesItalic", -2, 7, 11, runs[2]), ("TimesItalic", -11, -7, 11, runs[3]),
            ("Math", -5.8, -7, 11, runs[4]), ("TimesItalic", 1.5, -7, 11, runs[5]),
            ("Math", 9.5, -7, 11, runs[6]), ("Math", 21, 0, 12, runs[7]),
            ("Math", 31, -1.05, 13, "√"), ("TimesItalic", 40, 0, 11, runs[8]),
        ]:
            canvas.setFont(face, size)
            canvas.drawCentredString(mid + x, y + dy, token)
        for left, right, dy in [(-8, 4, 15.5), (-17, 13, 3.1), (35.4, 45, 10.5)]:
            canvas.line(mid + left, y + dy, mid + right, y + dy)
        self.text(self.right, y, paragraph.text.strip(), paragraph.style, "right")
        self.y -= 29

    def render(self):
        self.margins()
        for block in self.doc.element.body:
            if block.tag == qn("w:p"):
                self.paragraph(Paragraph(block, self.doc))
            elif block.tag == qn("w:tbl"):
                self.table(Table(block, self.doc))
        if self.y < self.section.bottom_margin.pt:
            raise ValueError("内容超出单页母版，请核对分页。")
        self.canvas.showPage()
        self.canvas.save()


def export_pdf():
    register_fonts()
    document = Document(SOURCE)
    if len(document.sections) != 1 or document.inline_shapes:
        raise ValueError("此脚本仅适用于随附的单页母版。正式报告请从Word直接导出。")
    stream = BytesIO()
    ReferencePage(document, stream).render()
    with tempfile.NamedTemporaryFile(dir=FOLDER, suffix=".pdf", delete=False) as output:
        temporary = Path(output.name)
        output.write(stream.getvalue())
    try:
        temporary.chmod(TARGET.stat().st_mode & 0o777 if TARGET.exists() else 0o644)
        temporary.replace(TARGET)
    finally:
        temporary.unlink(missing_ok=True)
    return TARGET


if __name__ == "__main__":
    export_pdf()
