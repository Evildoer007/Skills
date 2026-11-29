"""从相邻的Word母版导出同版式的PDF参考件。"""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from xml.etree import ElementTree


def export_pdf():
    template_dir = Path(__file__).resolve().parent
    source = template_dir.parent / "word-template" / "standard-word-template.docx"
    target = template_dir / "standard-pdf-template.pdf"
    soffice = shutil.which("soffice")
    if soffice is None:
        raise RuntimeError("未找到LibreOffice。可在Word中打开母版并直接导出PDF。")

    with tempfile.TemporaryDirectory(prefix="standard-format-pdf-") as temp:
        work = Path(temp)
        env = os.environ.copy()
        mac_fonts = Path("/System/Library/Fonts/Supplemental")
        if mac_fonts.is_dir() and not env.get("FONTCONFIG_FILE"):
            # macOS的无界面导出需要显式找到系统宋体，避免中文渲染成方框。
            fonts = ElementTree.Element("fontconfig")
            ElementTree.SubElement(fonts, "dir").text = str(mac_fonts)
            ElementTree.SubElement(fonts, "cachedir").text = str(work / "font-cache")
            config = work / "fonts.conf"
            ElementTree.ElementTree(fonts).write(config, encoding="utf-8", xml_declaration=True)
            env["FONTCONFIG_FILE"] = str(config)

        subprocess.run(
            [soffice, f"-env:UserInstallation={(work / 'profile').as_uri()}",
             "--headless", "--convert-to", "pdf:writer_pdf_Export",
             "--outdir", str(work), str(source)],
            check=True, env=env, timeout=90,
        )
        exported = work / f"{source.stem}.pdf"
        if not exported.is_file() or not exported.stat().st_size:
            raise RuntimeError("Word母版导出失败，PDF参考件仍为原版本。")

        # 先写同目录临时文件，导出成功后再替换参考件。
        with tempfile.NamedTemporaryFile(dir=template_dir, suffix=".pdf", delete=False) as output:
            temporary = Path(output.name)
        try:
            shutil.copyfile(exported, temporary)
            temporary.replace(target)
        finally:
            temporary.unlink(missing_ok=True)
    return target


if __name__ == "__main__":
    print(export_pdf())
