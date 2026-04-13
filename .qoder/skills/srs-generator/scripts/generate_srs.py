# -*- coding: utf-8 -*-
"""
软件需求规格说明书 (SRS) 自动生成工具
======================================
根据指定目录下的需求调研文件，自动解析并生成符合 GB/T 9385-2008 标准的软件需求规格说明书 (Word 格式)。

支持的输入格式：
  - 文本文件：.txt, .md, .rst, .csv
  - Office 文件：.docx, .xlsx, .pptx, .doc
  - PDF 文件：.pdf
  - 图片文件：.png, .jpg, .jpeg, .bmp, .gif, .tiff

用法：
  python generate_srs.py [输入目录] [--output 输出文件路径] [--project 项目名称]

示例：
  python generate_srs.py ./需求分析
  python generate_srs.py ./需求分析 --output ./输出/SRS.docx --project "XX管理系统"
"""

import os
import sys
import argparse
import re
from datetime import datetime
from pathlib import Path
from collections import OrderedDict

# 导入功能需求分析器
try:
    from function_analyzer import FunctionRequirementAnalyzer
    _FUNC_ANALYZER_AVAILABLE = True
except ImportError:
    _FUNC_ANALYZER_AVAILABLE = False

# 导入 requirement-analyzer 桥接模块
try:
    from requirement_bridge import RequirementAnalyzerBridge, analyze_requirements_for_srs
    _REQUIREMENT_BRIDGE_AVAILABLE = True
except ImportError as e:
    _REQUIREMENT_BRIDGE_AVAILABLE = False
    print(f"[信息] requirement-analyzer 桥接模块不可用: {e}")

# ============================================================
# 第三方依赖导入（按需安装提示）
# ============================================================
_MISSING_PACKAGES = []

try:
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.oxml.ns import qn
except ImportError:
    _MISSING_PACKAGES.append("python-docx")

try:
    import openpyxl
except ImportError:
    _MISSING_PACKAGES.append("openpyxl")

try:
    from pptx import Presentation
except ImportError:
    _MISSING_PACKAGES.append("python-pptx")

try:
    import pdfplumber
except ImportError:
    _MISSING_PACKAGES.append("pdfplumber")

try:
    from PIL import Image
except ImportError:
    _MISSING_PACKAGES.append("Pillow")

if _MISSING_PACKAGES:
    print(f"[错误] 缺少以下依赖包，请先安装：")
    print(f"  pip install {' '.join(_MISSING_PACKAGES)}")
    sys.exit(1)


# ============================================================
# 常量定义
# ============================================================
TEXT_EXTENSIONS = {".txt", ".md", ".rst", ".csv"}
OFFICE_WORD_EXTENSIONS = {".docx", ".doc"}
OFFICE_EXCEL_EXTENSIONS = {".xlsx", ".xls"}
OFFICE_PPT_EXTENSIONS = {".pptx", ".ppt"}
PDF_EXTENSIONS = {".pdf"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".gif", ".tiff"}

ALL_SUPPORTED = (
    TEXT_EXTENSIONS
    | OFFICE_WORD_EXTENSIONS
    | OFFICE_EXCEL_EXTENSIONS
    | OFFICE_PPT_EXTENSIONS
    | PDF_EXTENSIONS
    | IMAGE_EXTENSIONS
)

EXCLUDED_DIRS = {
    ".git", ".svn", "node_modules", "__pycache__", ".qoder",
    ".vscode", ".idea", "venv", "env", ".env", "dist", "build",
}

REQ_COUNTER = {}


def next_req_id(prefix: str) -> str:
    """生成递增的需求编号，如 REQ-FUNC-001"""
    REQ_COUNTER.setdefault(prefix, 0)
    REQ_COUNTER[prefix] += 1
    return f"REQ-{prefix}-{REQ_COUNTER[prefix]:03d}"


# ============================================================
# 1. 文件扫描模块
# ============================================================
class FileScanner:
    """递归扫描目录下所有支持的文件"""

    def __init__(self, root_path: str):
        self.root_path = Path(root_path).resolve()
        self.files_found = []

    def scan(self) -> list:
        if not self.root_path.exists():
            print(f"[错误] 目录不存在：{self.root_path}")
            return []

        if self.root_path.is_file():
            ext = self.root_path.suffix.lower()
            if ext in ALL_SUPPORTED:
                file_type = self._classify(ext)
                self.files_found.append((self.root_path, file_type))
            return self.files_found

        for dirpath, dirnames, filenames in os.walk(self.root_path):
            dirnames[:] = [d for d in dirnames if d not in EXCLUDED_DIRS]
            for filename in filenames:
                if filename.startswith("~$"):
                    continue
                filepath = Path(dirpath) / filename
                ext = filepath.suffix.lower()
                if ext in ALL_SUPPORTED:
                    file_type = self._classify(ext)
                    self.files_found.append((filepath, file_type))

        return self.files_found

    @staticmethod
    def _classify(ext: str) -> str:
        if ext in TEXT_EXTENSIONS:
            return "text"
        elif ext in OFFICE_WORD_EXTENSIONS:
            return "word"
        elif ext in OFFICE_EXCEL_EXTENSIONS:
            return "excel"
        elif ext in OFFICE_PPT_EXTENSIONS:
            return "ppt"
        elif ext in PDF_EXTENSIONS:
            return "pdf"
        elif ext in IMAGE_EXTENSIONS:
            return "image"
        return "unknown"

    def print_summary(self):
        type_counts = {}
        for _, ft in self.files_found:
            type_counts[ft] = type_counts.get(ft, 0) + 1

        print(f"\n[扫描结果] 在 {self.root_path} 下共找到 {len(self.files_found)} 个支持的文件：")
        type_names = {
            "text": "文本文件", "word": "Word文档", "excel": "Excel表格",
            "ppt": "PPT演示", "pdf": "PDF文档", "image": "图片文件",
        }
        for ft, count in sorted(type_counts.items()):
            print(f"  - {type_names.get(ft, ft)}: {count} 个")


# ============================================================
# 2. 文件解析模块
# ============================================================
class FileParser:
    """根据文件类型解析文件内容"""

    def __init__(self):
        self.parsed_contents = []
        self.errors = []

    def parse_all(self, file_list: list) -> list:
        for filepath, file_type in file_list:
            result = self._parse_one(filepath, file_type)
            self.parsed_contents.append(result)
        return self.parsed_contents

    def _parse_one(self, filepath: Path, file_type: str) -> dict:
        result = {
            "filename": filepath.name,
            "filepath": str(filepath),
            "type": file_type,
            "content": "",
            "error": None,
        }
        try:
            if file_type == "text":
                result["content"] = self._parse_text(filepath)
            elif file_type == "word":
                result["content"] = self._parse_word(filepath)
            elif file_type == "excel":
                result["content"] = self._parse_excel(filepath)
            elif file_type == "ppt":
                result["content"] = self._parse_ppt(filepath)
            elif file_type == "pdf":
                result["content"] = self._parse_pdf(filepath)
            elif file_type == "image":
                result["content"] = self._parse_image(filepath)
            else:
                result["error"] = f"不支持的文件类型: {file_type}"
        except Exception as e:
            result["error"] = str(e)
            self.errors.append((filepath, str(e)))
            print(f"  [警告] 解析失败 {filepath.name}: {e}")
        return result

    @staticmethod
    def _parse_text(filepath: Path) -> str:
        encodings = ["utf-8", "gbk", "gb2312", "gb18030", "latin-1"]
        for enc in encodings:
            try:
                return filepath.read_text(encoding=enc)
            except (UnicodeDecodeError, UnicodeError):
                continue
        return filepath.read_text(encoding="utf-8", errors="replace")

    @staticmethod
    def _parse_word(filepath: Path) -> str:
        ext = filepath.suffix.lower()
        if ext == ".doc":
            try:
                import pypandoc
                text = pypandoc.convert_file(str(filepath), "plain", format="doc")
                return text
            except Exception:
                return f"[注意] .doc 格式文件需要安装 LibreOffice 或将其转换为 .docx 后重新处理。文件: {filepath.name}"

        doc = Document(str(filepath))
        parts = []

        for para in doc.paragraphs:
            text = para.text.strip()
            if text:
                if para.style and para.style.name.startswith("Heading"):
                    level = para.style.name.replace("Heading ", "")
                    parts.append(f"{'#' * int(level) if level.isdigit() else '#'} {text}")
                else:
                    parts.append(text)

        for table_idx, table in enumerate(doc.tables):
            parts.append(f"\n[表格 {table_idx + 1}]")
            for row_idx, row in enumerate(table.rows):
                cells = [cell.text.strip() for cell in row.cells]
                parts.append(" | ".join(cells))

        return "\n".join(parts)

    @staticmethod
    def _parse_excel(filepath: Path) -> str:
        ext = filepath.suffix.lower()
        if ext == ".xls":
            return f"[注意] .xls 旧格式文件需要转换为 .xlsx 后重新处理。文件: {filepath.name}"

        wb = openpyxl.load_workbook(str(filepath), read_only=True, data_only=True)
        parts = []
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            parts.append(f"\n[工作表: {sheet_name}]")
            for row in ws.iter_rows(values_only=True):
                cells = [str(cell) if cell is not None else "" for cell in row]
                if any(cells):
                    parts.append(" | ".join(cells))
        wb.close()
        return "\n".join(parts)

    @staticmethod
    def _parse_ppt(filepath: Path) -> str:
        ext = filepath.suffix.lower()
        if ext == ".ppt":
            return f"[注意] .ppt 旧格式文件需要转换为 .pptx 后重新处理。文件: {filepath.name}"

        prs = Presentation(str(filepath))
        parts = []
        for slide_idx, slide in enumerate(prs.slides):
            parts.append(f"\n[幻灯片 {slide_idx + 1}]")
            for shape in slide.shapes:
                if shape.has_text_frame:
                    for para in shape.text_frame.paragraphs:
                        text = para.text.strip()
                        if text:
                            parts.append(text)
                if shape.has_table:
                    table = shape.table
                    for row in table.rows:
                        cells = [cell.text.strip() for cell in row.cells]
                        parts.append(" | ".join(cells))
        return "\n".join(parts)

    @staticmethod
    def _parse_pdf(filepath: Path) -> str:
        parts = []
        with pdfplumber.open(str(filepath)) as pdf:
            for page_idx, page in enumerate(pdf.pages):
                text = page.extract_text()
                if text:
                    parts.append(f"[第 {page_idx + 1} 页]")
                    parts.append(text)

                tables = page.extract_tables()
                for t_idx, table in enumerate(tables):
                    parts.append(f"[第 {page_idx + 1} 页 - 表格 {t_idx + 1}]")
                    for row in table:
                        cells = [str(cell) if cell else "" for cell in row]
                        parts.append(" | ".join(cells))
        return "\n".join(parts)

    @staticmethod
    def _parse_image(filepath: Path) -> str:
        img = Image.open(str(filepath))
        info = f"[图片文件: {filepath.name}, 尺寸: {img.size[0]}x{img.size[1]}, 格式: {img.format}]"

        try:
            import pytesseract
            text = pytesseract.image_to_string(img, lang="chi_sim+eng")
            if text.strip():
                return f"{info}\n[OCR 识别内容]:\n{text.strip()}"
        except ImportError:
            pass
        except Exception:
            pass

        return f"{info}\n[提示] 如需识别图片文字，请安装 Tesseract OCR 和 pytesseract (pip install pytesseract)"

    def print_summary(self):
        success = [p for p in self.parsed_contents if not p["error"]]
        failed = [p for p in self.parsed_contents if p["error"]]

        print(f"\n[解析结果] 成功: {len(success)} 个, 失败: {len(failed)} 个")
        if failed:
            print("  失败文件：")
            for p in failed:
                print(f"    - {p['filename']}: {p['error']}")


# ============================================================
# 3. 内容分析与组织模块
# ============================================================
class ContentAnalyzer:
    """将解析到的原始内容组织到 GB/T 9385-2008 SRS 的各个章节"""

    SECTION_KEYWORDS = {
        "purpose": ["目的", "目标", "意义", "背景", "概述"],
        "scope": ["范围", "边界", "建设内容", "主要内容", "项目范围"],
        "definitions": ["术语", "定义", "缩写", "名词解释", "缩略语"],
        "references": ["引用", "参考", "依据", "标准", "规范", "法规", "政策"],
        "system_interfaces": ["系统接口", "对接", "集成", "数据共享", "部门"],
        "user_interfaces": ["用户界面", "UI", "界面", "操作界面", "前端", "Web"],
        "hardware_interfaces": ["硬件", "服务器", "设备", "网络设备"],
        "software_interfaces": ["软件接口", "中间件", "数据库", "操作系统"],
        "comm_interfaces": ["通信", "协议", "HTTP", "API", "接口方式"],
        "functions": ["功能", "业务流程", "流程", "模块", "子系统", "服务", "场景",
                      "申请", "审核", "审批", "查询", "预警", "管理", "统计"],
        "performance": ["性能", "响应时间", "并发", "吞吐", "容量"],
        "security": ["安全", "权限", "认证", "加密", "审计", "访问控制"],
        "reliability": ["可靠", "可用性", "容错", "备份", "恢复"],
        "maintainability": ["维护", "可维护", "扩展", "升级"],
        "portability": ["移植", "兼容", "跨平台", "容器"],
        "constraints": ["约束", "限制", "条件", "前提"],
        "assumptions": ["假设", "依赖", "前提条件"],
        "users": ["用户", "角色", "操作人员", "管理员", "使用者"],
        "data": ["数据", "数据库", "数据表", "字段", "数据项", "数据源"],
    }

    def __init__(self, parsed_contents: list, project_name: str = ""):
        self.parsed_contents = parsed_contents
        self.project_name = project_name
        self.sections = OrderedDict()
        self._init_sections()

    def _init_sections(self):
        section_keys = [
            "raw_all", "purpose", "scope", "definitions", "references",
            "overview", "product_perspective", "system_interfaces",
            "user_interfaces", "hardware_interfaces", "software_interfaces",
            "comm_interfaces", "memory_constraints", "operations",
            "site_requirements", "product_functions", "user_characteristics",
            "constraints", "assumptions", "ext_user_if", "ext_hw_if",
            "ext_sw_if", "ext_comm_if", "functional_reqs", "performance_reqs",
            "design_constraints", "reliability", "availability", "security",
            "maintainability", "portability", "database", "operations_reqs",
            "site_adapt_reqs", "appendix_data",
        ]
        for key in section_keys:
            self.sections[key] = []

    def analyze(self) -> dict:
        for item in self.parsed_contents:
            if item["error"] or not item["content"]:
                continue
            content = item["content"]
            source = item["filename"]
            self.sections["raw_all"].append({"source": source, "content": content})
            paragraphs = self._split_into_paragraphs(content)
            for para in paragraphs:
                self._classify_paragraph(para, source)

        if not self.project_name:
            self.project_name = self._infer_project_name()

        return self.sections

    def _split_into_paragraphs(self, content: str) -> list:
        paragraphs = re.split(r'\n\s*\n', content)
        return [p.strip() for p in paragraphs if p.strip()]

    def _classify_paragraph(self, paragraph: str, source: str):
        entry = {"text": paragraph, "source": source}

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["functions"]):
            self.sections["functional_reqs"].append(entry)
            self.sections["product_functions"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["system_interfaces"]):
            self.sections["system_interfaces"].append(entry)
            self.sections["ext_sw_if"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["user_interfaces"]):
            self.sections["user_interfaces"].append(entry)
            self.sections["ext_user_if"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["security"]):
            self.sections["security"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["performance"]):
            self.sections["performance_reqs"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["reliability"]):
            self.sections["reliability"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["constraints"]):
            self.sections["constraints"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["assumptions"]):
            self.sections["assumptions"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["users"]):
            self.sections["user_characteristics"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["definitions"]):
            self.sections["definitions"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["references"]):
            self.sections["references"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["purpose"]):
            self.sections["purpose"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["scope"]):
            self.sections["scope"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["data"]):
            self.sections["database"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["hardware_interfaces"]):
            self.sections["hardware_interfaces"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["comm_interfaces"]):
            self.sections["comm_interfaces"].append(entry)
            self.sections["ext_comm_if"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["maintainability"]):
            self.sections["maintainability"].append(entry)

        if any(kw in paragraph for kw in self.SECTION_KEYWORDS["portability"]):
            self.sections["portability"].append(entry)

        self.sections["appendix_data"].append(entry)

    def _infer_project_name(self) -> str:
        all_text = ""
        for item in self.sections["raw_all"][:3]:
            all_text += item["content"][:2000] + "\n"

        patterns = [
            r'(?:项目名称|项目|系统|平台)[：:]\s*[《""]?(.+?)[》""]\s',
            r'[《""](.+?(?:系统|平台|项目|工程))[》""]',
            r'关于[《""]?(.+?)[》""]?的',
        ]
        for pattern in patterns:
            match = re.search(pattern, all_text)
            if match:
                name = match.group(1).strip()
                if 3 <= len(name) <= 50:
                    return name

        return "软件系统"


# ============================================================
# 4. Word 文档生成模块 (GB/T 9385-2008)
# ============================================================
class SRSDocumentGenerator:
    """按 GB/T 9385-2008 标准生成 Word 格式的 SRS 文档"""

    def __init__(self, sections: dict, project_name: str, output_path: str, llm_callback=None, input_path: str = None):
        self.sections = sections
        self.project_name = project_name
        self.output_path = output_path
        self.doc = None
        self.todo_list = []
        self.llm_callback = llm_callback
        self.input_path = input_path
        self.requirement_analysis_result = None  # requirement-analyzer 分析结果

    def generate(self):
        self.doc = self._setup_document()
        
        # 在生成文档前，调用 requirement-analyzer 进行智能分析
        self._analyze_requirements_with_llm()

        self._add_cover_page()
        self._add_revision_history()
        self._add_toc_placeholder()
        self._add_chapter_1_introduction()
        self._add_chapter_2_overall_description()
        self._add_chapter_3_detailed_requirements()
        self._add_chapter_4_appendix()
        self._add_chapter_5_index()

        self.doc.save(self.output_path)
        return self.todo_list
    
    def _analyze_requirements_with_llm(self):
        """
        调用 requirement-analyzer 进行智能需求分析
        将分析结果用于后续章节生成
        """
        if not _REQUIREMENT_BRIDGE_AVAILABLE:
            print("[信息] requirement-analyzer 不可用，使用传统方式生成")
            return
        
        if not self.input_path:
            print("[信息] 未指定输入路径，跳过智能分析")
            return
        
        try:
            print("\n" + "="*60)
            print("正在使用 requirement-analyzer 进行智能需求分析...")
            print("="*60)
            
            # 创建桥接器
            bridge = RequirementAnalyzerBridge(self.llm_callback)
            
            # 分析输入路径（文件或目录）
            from pathlib import Path
            path = Path(self.input_path)
            
            if path.is_file():
                self.requirement_analysis_result = bridge.analyze_document(
                    str(path),
                    self.project_name
                )
            elif path.is_dir():
                self.requirement_analysis_result = bridge.analyze_directory(
                    str(path),
                    self.project_name
                )
            else:
                print(f"[警告] 输入路径不存在: {self.input_path}")
                return
            
            # 如果分析成功，转换为 SRS 格式并更新 sections
            if self.requirement_analysis_result.get('has_analysis'):
                print("[信息] 智能分析完成，将分析结果应用到 SRS 生成")
                
                # 转换功能需求为 SRS 格式
                srs_functions = bridge.convert_to_srs_format(self.requirement_analysis_result)
                if srs_functions:
                    self.sections['functional_reqs'] = srs_functions
                    print(f"[信息] 已转换 {len(srs_functions)} 个功能模块到 SRS 格式")
                
                # 获取业务流程 Markdown（用于附录）
                flow_md = bridge.get_business_flow_markdown(self.requirement_analysis_result)
                if flow_md:
                    self.sections['business_flow'] = flow_md
                    print("[信息] 已提取业务流程信息")
            else:
                print("[信息] 智能分析未获取有效结果，使用传统方式生成")
                
        except Exception as e:
            print(f"[警告] 智能需求分析失败: {e}")
            import traceback
            traceback.print_exc()
            print("[信息] 将使用传统方式继续生成")

    def _setup_document(self) -> Document:
        doc = Document()

        style = doc.styles["Normal"]
        font = style.font
        font.name = "SimSun"
        font.size = Pt(12)
        style.element.rPr.rFonts.set(qn("w:eastAsia"), "SimSun")
        style.paragraph_format.line_spacing = 1.5

        for section in doc.sections:
            section.top_margin = Cm(2.54)
            section.bottom_margin = Cm(2.54)
            section.left_margin = Cm(3.17)
            section.right_margin = Cm(3.17)

        for i in range(1, 4):
            hs = doc.styles[f"Heading {i}"]
            hs.font.name = "SimHei"
            hs.element.rPr.rFonts.set(qn("w:eastAsia"), "SimHei")
            hs.font.color.rgb = RGBColor(0, 0, 0)
            hs.font.bold = True

        doc.styles["Heading 1"].font.size = Pt(16)
        doc.styles["Heading 2"].font.size = Pt(14)
        doc.styles["Heading 3"].font.size = Pt(13)

        return doc

    def _add_heading(self, text: str, level: int = 1):
        self.doc.add_heading(text, level=level)

    def _add_para(self, text: str, bold: bool = False):
        p = self.doc.add_paragraph(text)
        if bold and p.runs:
            p.runs[0].font.bold = True
        return p

    def _add_bullet(self, text: str):
        self.doc.add_paragraph(text, style="List Bullet")

    def _add_placeholder(self, section_name: str):
        self._add_para("[待补充]")
        self.todo_list.append(section_name)

    def _add_table(self, headers: list, rows: list):
        table = self.doc.add_table(rows=1 + len(rows), cols=len(headers))
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER

        for i, header in enumerate(headers):
            cell = table.rows[0].cells[i]
            cell.text = header
            for para in cell.paragraphs:
                for run in para.runs:
                    run.font.bold = True
                para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        for r_idx, row_data in enumerate(rows):
            for c_idx, cell_data in enumerate(row_data):
                if c_idx < len(headers):
                    table.rows[r_idx + 1].cells[c_idx].text = str(cell_data)

        return table

    def _sections_text(self, key: str, deduplicate: bool = True) -> str:
        items = self.sections.get(key, [])
        if not items:
            return ""

        texts = []
        seen = set()
        for item in items:
            t = item["text"].strip()
            if deduplicate:
                sig = t[:100]
                if sig in seen:
                    continue
                seen.add(sig)
            texts.append(t)

        return "\n\n".join(texts)

    def _has_content(self, key: str) -> bool:
        return bool(self.sections.get(key))

    def _add_function_details(self, func_content: dict, level: int, prefix: str):
        """添加功能详情（介绍、输入、处理、输出）"""
        # 介绍
        self._add_heading(f"{prefix}.1 介绍", level=level)
        intro = func_content.get("intro", "") if isinstance(func_content, dict) else ""
        self._add_para(intro if intro else "[待补充]")
        
        # 输入
        self._add_heading(f"{prefix}.2 输入", level=level)
        inputs = func_content.get("inputs", []) if isinstance(func_content, dict) else []
        if inputs:
            for inp in inputs:
                self._add_bullet(inp)
        else:
            self._add_bullet("[待补充]")
        
        # 处理
        self._add_heading(f"{prefix}.3 处理", level=level)
        processes = func_content.get("processes", []) if isinstance(func_content, dict) else []
        if processes:
            for proc in processes:
                self._add_bullet(proc)
        else:
            self._add_bullet("[待补充]")
        
        # 输出
        self._add_heading(f"{prefix}.4 输出", level=level)
        outputs = func_content.get("outputs", []) if isinstance(func_content, dict) else []
        if outputs:
            for out in outputs:
                self._add_bullet(out)
        else:
            self._add_bullet("[待补充]")

    def _add_function_details_letter(self, func_content: dict, level: int):
        """添加功能详情，使用字母编号（a/b/c/d）用于子功能"""
        letters = ['a', 'b', 'c', 'd']
        
        # 介绍
        self._add_heading(f"({letters[0]}) 介绍", level=level)
        intro = func_content.get("intro", "") if isinstance(func_content, dict) else ""
        self._add_para(intro if intro else "[待补充]")
        
        # 输入
        self._add_heading(f"({letters[1]}) 输入", level=level)
        inputs = func_content.get("inputs", []) if isinstance(func_content, dict) else []
        if inputs:
            for inp in inputs:
                self._add_bullet(inp)
        else:
            self._add_bullet("[待补充]")
        
        # 处理
        self._add_heading(f"({letters[2]}) 处理", level=level)
        processes = func_content.get("processes", []) if isinstance(func_content, dict) else []
        if processes:
            for proc in processes:
                self._add_bullet(proc)
        else:
            self._add_bullet("[待补充]")
        
        # 输出
        self._add_heading(f"({letters[3]}) 输出", level=level)
        outputs = func_content.get("outputs", []) if isinstance(func_content, dict) else []
        if outputs:
            for out in outputs:
                self._add_bullet(out)
        else:
            self._add_bullet("[待补充]")

    # ---------- 封面 ----------

    def _add_cover_page(self):
        title = self.doc.add_heading("软件需求规格说明书", level=0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = title.runs[0]
        run.font.size = Pt(22)
        run.font.bold = True

        subtitle = self.doc.add_paragraph(f"\n{self.project_name}")
        subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
        subtitle.runs[0].font.size = Pt(16)
        subtitle.runs[0].font.bold = True

        info_lines = [
            "\n\n\n\n",
            "版 本 号：V1.0",
            f"编制日期：{datetime.now().strftime('%Y 年 %m 月 %d 日')}",
            "编制单位：[待补充]",
            "密    级：内部",
        ]
        for line in info_lines:
            p = self.doc.add_paragraph(line)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if p.runs:
                p.runs[0].font.size = Pt(12)

        self.doc.add_page_break()

    # ---------- 修订历史 ----------

    def _add_revision_history(self):
        self._add_heading("修订历史", level=1)
        self._add_table(
            headers=["版本号", "修订日期", "修订内容", "作者", "审核人"],
            rows=[
                ["V1.0", datetime.now().strftime("%Y-%m-%d"), "初始版本（由工具自动生成）", "[待补充]", "[待补充]"]
            ],
        )
        self.doc.add_page_break()

    # ---------- 目录 ----------

    def _add_toc_placeholder(self):
        self._add_heading("目  录", level=1)
        self._add_para('（请在 Word 中使用"引用" -> "目录"功能生成自动目录）')
        self.doc.add_page_break()

    # ---------- 第1章 引言 ----------

    def _add_chapter_1_introduction(self):
        self._add_heading("1 引言", level=1)

        self._add_heading("1.1 目的", level=2)
        if self._has_content("purpose"):
            self._add_para(self._sections_text("purpose"))
        else:
            self._add_para(
                f'本文档旨在明确\u201c{self.project_name}\u201d的软件需求规格，'
                f'为系统设计、开发、测试和验收提供依据。'
                f'文档遵循 GB/T 9385-2008《计算机软件需求规格说明规范》标准，'
                f'详细描述系统的功能需求、性能需求、接口需求和设计约束。'
            )

        self._add_heading("1.2 范围", level=2)
        if self._has_content("scope"):
            self._add_para(self._sections_text("scope"))
        else:
            self._add_para(f'本系统为\u201c{self.project_name}\u201d，主要建设内容包括：')
            self._add_placeholder("1.2 范围 - 系统建设内容")

        self._add_heading("1.3 定义、首字母缩写词和缩略语", level=2)
        if self._has_content("definitions"):
            self._add_para(self._sections_text("definitions"))
        else:
            self._add_table(
                headers=["术语/缩写", "全称及解释"],
                rows=[["[待补充]", "[待补充]"]],
            )
            self.todo_list.append("1.3 定义、首字母缩写词和缩略语")

        self._add_heading("1.4 引用文件", level=2)
        refs = [
            "GB/T 9385-2008《计算机软件需求规格说明规范》",
        ]
        if self._has_content("references"):
            self._add_para(self._sections_text("references"))
        else:
            for ref in refs:
                self._add_bullet(ref)
            self._add_bullet("[待补充] - 其他引用文件")
            self.todo_list.append("1.4 引用文件")

        self._add_heading("1.5 概述", level=2)
        self._add_para(
            "本文档第 2 章总体描述产品的前景、功能、用户特征和约束条件；"
            "第 3 章详细描述具体需求，包括外部接口、功能需求、性能需求等；"
            "第 4 章为附录，包含原始需求调研资料；第 5 章为索引。"
        )

    # ---------- 第2章 总体描述 ----------

    def _add_chapter_2_overall_description(self):
        self._add_heading("2 总体描述", level=1)

        self._add_heading("2.1 产品前景", level=2)
        if self._has_content("product_perspective"):
            self._add_para(self._sections_text("product_perspective"))
        elif self._has_content("purpose"):
            self._add_para(self._sections_text("purpose"))
        else:
            self._add_placeholder("2.1 产品前景")

        self._add_heading("2.1.1 系统接口", level=3)
        if self._has_content("system_interfaces"):
            self._add_para(self._sections_text("system_interfaces"))
        else:
            self._add_placeholder("2.1.1 系统接口")

        self._add_heading("2.1.2 用户接口", level=3)
        if self._has_content("user_interfaces"):
            self._add_para(self._sections_text("user_interfaces"))
        else:
            self._add_placeholder("2.1.2 用户接口")

        self._add_heading("2.1.3 硬件接口", level=3)
        if self._has_content("hardware_interfaces"):
            self._add_para(self._sections_text("hardware_interfaces"))
        else:
            self._add_placeholder("2.1.3 硬件接口")

        self._add_heading("2.1.4 软件接口", level=3)
        if self._has_content("software_interfaces"):
            self._add_para(self._sections_text("software_interfaces"))
        else:
            self._add_placeholder("2.1.4 软件接口")

        self._add_heading("2.1.5 通信接口", level=3)
        if self._has_content("comm_interfaces"):
            self._add_para(self._sections_text("comm_interfaces"))
        else:
            self._add_placeholder("2.1.5 通信接口")

        self._add_heading("2.1.6 内存约束", level=3)
        self._add_placeholder("2.1.6 内存约束")

        self._add_heading("2.1.7 运行", level=3)
        self._add_placeholder("2.1.7 运行环境")

        self._add_heading("2.1.8 场地适应性需求", level=3)
        self._add_placeholder("2.1.8 场地适应性需求")

        self._add_heading("2.2 产品功能", level=2)
        if self._has_content("product_functions"):
            self._add_para(f"{self.project_name}核心功能包括：")
            funcs = self._extract_function_summaries()
            if funcs:
                for func in funcs:
                    self._add_bullet(func)
            else:
                self._add_para(self._sections_text("product_functions"))
        else:
            self._add_placeholder("2.2 产品功能")

        self._add_heading("2.3 用户特征", level=2)
        if self._has_content("user_characteristics"):
            self._add_para(self._sections_text("user_characteristics"))
        else:
            self._add_table(
                headers=["用户类别", "主要职责", "计算机水平"],
                rows=[["[待补充]", "[待补充]", "[待补充]"]],
            )
            self.todo_list.append("2.3 用户特征")

        self._add_heading("2.4 约束", level=2)
        if self._has_content("constraints"):
            self._add_para(self._sections_text("constraints"))
        else:
            self._add_placeholder("2.4 约束")

        self._add_heading("2.5 假设和依赖", level=2)
        if self._has_content("assumptions"):
            self._add_para(self._sections_text("assumptions"))
        else:
            self._add_placeholder("2.5 假设和依赖")

    # ---------- 第3章 具体需求 ----------

    def _add_chapter_3_detailed_requirements(self):
        self._add_heading("3 具体需求", level=1)

        self._add_heading("3.1 外部接口需求", level=2)

        self._add_heading("3.1.1 用户接口", level=3)
        if self._has_content("ext_user_if"):
            self._add_para(self._sections_text("ext_user_if"))
        else:
            self._add_placeholder("3.1.1 用户接口")

        self._add_heading("3.1.2 硬件接口", level=3)
        if self._has_content("ext_hw_if"):
            self._add_para(self._sections_text("ext_hw_if"))
        else:
            self._add_placeholder("3.1.2 硬件接口")

        self._add_heading("3.1.3 软件接口", level=3)
        if self._has_content("ext_sw_if"):
            self._add_para(self._sections_text("ext_sw_if"))
        else:
            self._add_placeholder("3.1.3 软件接口")

        self._add_heading("3.1.4 通信接口", level=3)
        if self._has_content("ext_comm_if"):
            self._add_para(self._sections_text("ext_comm_if"))
        else:
            self._add_placeholder("3.1.4 通信接口")

        self._add_heading("3.2 功能需求", level=2)
        if self._has_content("functional_reqs"):
            func_groups = self._group_functional_requirements()
            func_idx = 1
            
            for func_name, func_content in func_groups.items():
                # 检查是否是模块（包含子功能）还是单个功能
                if isinstance(func_content, OrderedDict) and func_content:
                    first_value = next(iter(func_content.values()))
                    if isinstance(first_value, dict) and "intro" in first_value:
                        # 这是一个模块，包含子功能
                        self._add_heading(f"3.2.{func_idx} {func_name}", level=3)
                        
                        sub_idx = 1
                        for sub_name, sub_content in func_content.items():
                            # 子功能直接使用 3.2.x.x 格式，不再添加额外的子编号
                            self._add_heading(f"3.2.{func_idx}.{sub_idx} {sub_name}", level=4)
                            # 子功能内部使用 a/b/c/d 而不是数字编号
                            self._add_function_details_letter(sub_content, level=5)
                            sub_idx += 1
                    else:
                        # 单个功能
                        self._add_heading(f"3.2.{func_idx} {func_name}", level=3)
                        self._add_function_details(func_content, level=4, prefix=f"3.2.{func_idx}")
                else:
                    # 单个功能
                    self._add_heading(f"3.2.{func_idx} {func_name}", level=3)
                    self._add_function_details(func_content, level=4, prefix=f"3.2.{func_idx}")
                
                func_idx += 1
        else:
            self._add_heading("3.2.1 功能需求 1", level=3)
            self._add_placeholder("3.2 功能需求")

        self._add_heading("3.3 性能需求", level=2)
        if self._has_content("performance_reqs"):
            self._add_para(self._sections_text("performance_reqs"))
        else:
            default_perf = [
                (f"{next_req_id('PER')}", "普通查询操作响应时间不超过 3 秒"),
                (f"{next_req_id('PER')}", "系统应支持不低于 [待补充] 个用户并发访问"),
                (f"{next_req_id('PER')}", "系统容量应支持存储至少 [待补充] 年的历史数据"),
            ]
            for rid, desc in default_perf:
                self._add_bullet(f"{rid}: {desc}")
            self.todo_list.append("3.3 性能需求")

        self._add_heading("3.4 设计约束", level=2)

        self._add_heading("3.4.1 符合标准", level=3)
        self._add_bullet(f"{next_req_id('STD')}: 应符合 GB/T 9385-2008《计算机软件需求规格说明规范》")
        if self._has_content("design_constraints"):
            self._add_para(self._sections_text("design_constraints"))

        self._add_heading("3.4.2 硬件限制", level=3)
        self._add_placeholder("3.4.2 硬件限制")

        self._add_heading("3.5 软件系统属性", level=2)

        self._add_heading("3.5.1 可靠性", level=3)
        if self._has_content("reliability"):
            self._add_para(self._sections_text("reliability"))
        else:
            self._add_bullet(f"{next_req_id('REL')}: 系统可用性应达到 99% 以上")
            self._add_bullet(f"{next_req_id('REL')}: 应具备数据备份和恢复机制")
            self._add_bullet(f"{next_req_id('REL')}: 关键业务操作应有日志记录")

        self._add_heading("3.5.2 可用性", level=3)
        if self._has_content("availability"):
            self._add_para(self._sections_text("availability"))
        else:
            self._add_bullet(f"{next_req_id('AVA')}: 系统应提供 7x24 小时服务")
            self._add_bullet(f"{next_req_id('AVA')}: 界面应简洁易用，减少操作步骤")

        self._add_heading("3.5.3 安全性", level=3)
        if self._has_content("security"):
            self._add_para(self._sections_text("security"))
        else:
            self._add_bullet(f"{next_req_id('SEC')}: 应采用 HTTPS 加密传输数据")
            self._add_bullet(f"{next_req_id('SEC')}: 用户密码应加密存储")
            self._add_bullet(f"{next_req_id('SEC')}: 应实现基于角色的访问控制 (RBAC)")
            self._add_bullet(f"{next_req_id('SEC')}: 敏感数据应脱敏显示")
            self._add_bullet(f"{next_req_id('SEC')}: 应记录安全审计日志")

        self._add_heading("3.5.4 可维护性", level=3)
        if self._has_content("maintainability"):
            self._add_para(self._sections_text("maintainability"))
        else:
            self._add_bullet(f"{next_req_id('MNT')}: 系统应采用模块化设计")
            self._add_bullet(f"{next_req_id('MNT')}: 应提供系统配置管理功能")

        self._add_heading("3.5.5 可移植性", level=3)
        if self._has_content("portability"):
            self._add_para(self._sections_text("portability"))
        else:
            self._add_bullet(f"{next_req_id('POR')}: 系统应支持主流操作系统和数据库")
            self._add_placeholder("3.5.5 可移植性")

        self._add_heading("3.6 其他需求", level=2)

        self._add_heading("3.6.1 数据库", level=3)
        if self._has_content("database"):
            self._add_para(self._sections_text("database"))
        else:
            self._add_placeholder("3.6.1 数据库")

        self._add_heading("3.6.2 操作", level=3)
        if self._has_content("operations_reqs"):
            self._add_para(self._sections_text("operations_reqs"))
        else:
            self._add_bullet(f"{next_req_id('OPS')}: 应提供用户管理功能")
            self._add_bullet(f"{next_req_id('OPS')}: 应提供角色权限配置功能")
            self._add_bullet(f"{next_req_id('OPS')}: 应提供数据导入导出功能")
            self._add_bullet(f"{next_req_id('OPS')}: 应提供统计报表功能")

        self._add_heading("3.6.3 场地适应性需求", level=3)
        self._add_placeholder("3.6.3 场地适应性需求")

    # ---------- 第4章 附录 ----------

    def _add_chapter_4_appendix(self):
        self._add_heading("4 附录", level=1)

        self._add_heading("附录 A：需求来源文件清单", level=2)
        self._add_para("本文档基于以下需求调研文件自动生成：")
        sources_seen = set()
        for item in self.sections.get("raw_all", []):
            src = item["source"]
            if src not in sources_seen:
                sources_seen.add(src)
                self._add_bullet(src)

        if not sources_seen:
            self._add_para("（无输入文件）")

        self._add_heading("附录 B：原始需求摘要", level=2)
        self._add_para("以下为从各需求文件中提取的原始内容摘要：")
        for item in self.sections.get("raw_all", []):
            src = item["source"]
            content = item["content"]
            summary = content[:500]
            if len(content) > 500:
                summary += "..."
            self._add_para(f"[{src}]", bold=True)
            self._add_para(summary)

        self._add_heading("附录 C：需求追踪矩阵", level=2)
        self._add_para("[待补充] - 需要完善需求追踪矩阵表格")
        self.todo_list.append("附录 C：需求追踪矩阵")

    # ---------- 第5章 索引 ----------

    def _add_chapter_5_index(self):
        self._add_heading("5 索引", level=1)
        self._add_para(
            "功能需求 .............. 3.2\n"
            "非功能需求 ............ 3.3-3.6\n"
            "外部接口需求 .......... 3.1\n"
            "性能需求 .............. 3.3\n"
            "安全性 ................ 3.5.3\n"
            "可靠性 ................ 3.5.1\n"
            "可维护性 .............. 3.5.4\n"
            "设计约束 .............. 3.4\n"
            "总体描述 .............. 2\n"
            "引言 .................. 1\n"
            "附录 .................. 4"
        )

    # ---------- 辅助分析方法 ----------

    def _extract_function_summaries(self) -> list:
        items = self.sections.get("product_functions", [])
        summaries = []
        seen = set()

        for item in items:
            text = item["text"]
            lines = text.split("\n")
            for line in lines:
                line = line.strip()
                if not line or len(line) < 4:
                    continue
                cleaned = re.sub(r'^[\d\.\-\)\（\）•●○·]+\s*', '', line)
                if cleaned and len(cleaned) >= 4 and cleaned[:20] not in seen:
                    seen.add(cleaned[:20])
                    summaries.append(cleaned)
                    if len(summaries) >= 20:
                        return summaries

        return summaries

    def _group_functional_requirements(self) -> OrderedDict:
        """
        对功能需求进行智能分组和分类
        优先使用 FunctionRequirementAnalyzer 进行智能分析
        """
        items = self.sections.get("functional_reqs", [])
        if not items:
            return OrderedDict()

        all_text = "\n\n".join(item["text"] for item in items)
        
        # 尝试使用智能分析器
        if _FUNC_ANALYZER_AVAILABLE:
            try:
                analyzer = FunctionRequirementAnalyzer()
                classified_funcs = analyzer.analyze(all_text)
                
                if classified_funcs:
                    # 打印分析摘要
                    print(f"\n[功能需求分析] {analyzer.get_summary()}")
                    return classified_funcs
            except Exception as e:
                print(f"\n[警告] 智能功能分析失败，使用默认分组: {e}")
        
        # 回退到原有的基于标题的分组逻辑
        func_groups = OrderedDict()
        heading_patterns = [
            r'#+\s*(.+)',
            r'(\d+[\.\、]\d*\s*.+)',
            r'[（\(]?\d+[）\)]\s*(.+)',
        ]

        paragraphs = re.split(r'\n\s*\n', all_text)
        current_func = None

        for para in paragraphs:
            para = para.strip()
            if not para:
                continue

            is_heading = False
            for pattern in heading_patterns:
                match = re.match(pattern, para)
                if match:
                    title = match.group(1).strip()
                    if 2 <= len(title) <= 50:
                        current_func = title
                        if current_func not in func_groups:
                            func_groups[current_func] = {
                                "intro": "", "inputs": [], "processes": [], "outputs": []
                            }
                        is_heading = True
                        break

            if not is_heading and current_func:
                existing = func_groups[current_func]["intro"]
                func_groups[current_func]["intro"] = (existing + "\n" + para).strip()

        if not func_groups:
            func_groups["系统核心功能"] = {
                "intro": all_text[:2000],
                "inputs": ["[待补充]"],
                "processes": ["[待补充]"],
                "outputs": ["[待补充]"],
            }
            self.todo_list.append("3.2 功能需求 - 需要细化功能模块")

        return func_groups


# ============================================================
# 5. 主程序入口
# ============================================================
def main():
    parser = argparse.ArgumentParser(
        description="SRS 自动生成工具 - 基于 GB/T 9385-2008 标准",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法：
  python generate_srs.py ./需求分析
  python generate_srs.py ./需求分析 --output ./SRS.docx --project "XX管理系统"
  python generate_srs.py                  # 使用当前目录
        """,
    )
    parser.add_argument(
        "input_dir",
        nargs="?",
        default=".",
        help="需求调研文件所在目录 (默认: 当前目录)",
    )
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="输出文件路径 (默认: <输入目录>/软件需求规格说明书.docx)",
    )
    parser.add_argument(
        "--project", "-p",
        default="",
        help="项目名称 (若不指定则自动从文件内容推断)",
    )
    parser.add_argument(
        "--template", "-t",
        choices=["standard", "concise", "detailed"],
        default=None,
        help="指定输出模板类型（若不指定将进入交互式选择）",
    )

    args = parser.parse_args()
    
    # 模板选择逻辑
    selected_template = args.template if args.template else None
    
    # 如果没有指定模板，进入交互式选择
    if not selected_template:
        print("\n" + "=" * 60)
        print(" 请选择 SRS 文档输出模板：")
        print("=" * 60)
        print("\n[1] 标准版 (standard)")
        print("    - 完整的 GB/T 9385-2008 结构")
        print("    - 包含所有章节和附录")
        print("    - 适合正式项目交付")
        print("    - 预计页数：80-120 页")
        print("\n[2] 简洁版 (concise)")
        print("    - 只包含核心章节（1, 2.2, 3.x）")
        print("    - 忽略详细的非功能需求")
        print("    - 适合快速原型或小型项目")
        print("    - 预计页数：20-40 页")
        print("\n[3] 详细版 (detailed)")
        print("    - 在标准版基础上增加详细附录")
        print("    - 包含完整的需求追踪矩阵")
        print("    - 适合大型复杂项目")
        print("    - 预计页数：120-200 页")
        print("")
        
        try:
            choice = input("请输入选项 [1-3]（默认为 1）：").strip()
            if choice == "2":
                selected_template = "concise"
            elif choice == "3":
                selected_template = "detailed"
            else:
                selected_template = "standard"
            
            template_name_map = {"standard": "标准版", "concise": "简洁版", "detailed": "详细版"}
            print(f"\n✓ 已选择：{template_name_map.get(selected_template, '标准版')} ({selected_template})")
        except Exception as e:
            print(f"\n[警告] 输入读取失败，使用默认模板：standard")
            selected_template = "standard"

    input_dir = os.path.abspath(args.input_dir)
    if args.output:
        output_path = os.path.abspath(args.output)
    else:
        output_path = os.path.join(os.path.dirname(input_dir), "软件需求规格说明书.docx")

    project_name = args.project

    print("=" * 60)
    print("  软件需求规格说明书 (SRS) 自动生成工具")
    print("  标准：GB/T 9385-2008")
    print("=" * 60)
    print(f"输入目录：{input_dir}")
    print(f"输出文件：{output_path}")

    # 步骤 1：扫描文件
    print("\n[步骤 1/4] 扫描文件...")
    scanner = FileScanner(input_dir)
    file_list = scanner.scan()
    scanner.print_summary()

    if not file_list:
        print("\n[错误] 未找到任何支持的文件，请检查输入目录。")
        sys.exit(1)

    # 步骤 2：解析文件
    print("\n[步骤 2/4] 解析文件内容...")
    parser_engine = FileParser()
    parsed = parser_engine.parse_all(file_list)
    parser_engine.print_summary()

    # 步骤 3：分析内容
    print("\n[步骤 3/4] 分析内容并归类到 SRS 章节...")
    analyzer = ContentAnalyzer(parsed, project_name)
    sections = analyzer.analyze()
    project_name = analyzer.project_name
    print(f"  推断的项目名称：{project_name}")

    filled = 0
    total = 0
    for key, items in sections.items():
        if key in ("raw_all", "appendix_data"):
            continue
        total += 1
        if items:
            filled += 1
    print(f"  章节覆盖率：{filled}/{total} ({filled*100//max(total,1)}%)")

    # 步骤 4：生成文档
    print(f"\n[步骤 4/4] 生成 Word 文档...")
    
    # 检查是否有 LLM 回调函数（在主会话中运行时）
    llm_callback = None
    if 'llm_callback' in globals():
        llm_callback = globals()['llm_callback']
    
    # 传入输入路径，以便调用 requirement-analyzer
    input_path_for_analysis = input_dir if os.path.isdir(input_dir) else file_list[0]['path'] if file_list else None
    
    generator = SRSDocumentGenerator(
        sections, 
        project_name, 
        output_path,
        llm_callback=llm_callback,
        input_path=input_path_for_analysis
    )
    todo_list = generator.generate()

    print(f"\n{'=' * 60}")
    print(f"  文档已成功生成：{output_path}")
    print(f"{'=' * 60}")

    if todo_list:
        print(f"\n[待补充内容清单] 共 {len(todo_list)} 项：")
        for i, item in enumerate(todo_list, 1):
            print(f"  {i}. {item}")
        print("\n请根据实际情况补充上述内容。")
    else:
        print("\n所有章节均已填充内容。建议人工复核各章节的准确性和完整性。")

    return 0


if __name__ == "__main__":
    sys.exit(main())
