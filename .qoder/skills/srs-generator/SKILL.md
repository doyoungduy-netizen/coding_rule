---
name: srs-generator
description: 根据需求调研文件自动生成符合 GB/T 9385-2008 标准的软件需求规格说明书（Word 格式），支持章节裁剪和配置化输出。当用户需要生成 SRS、需求规格说明书、需求文档，或提到"生成需求规格说明书"、"生成 SRS"、"需求分析文档"时使用。支持通过配置文件自定义章节结构、内容模板、格式要求等。
---

# SRS 自动生成工具（增强版）

根据需求调研文件，自动生成符合 **GB/T 9385-2008《计算机软件需求规格说明规范》** 的软件需求规格说明书（.docx），支持章节裁剪、内容配置和格式定制。

## 核心脚本

本 skill 自带独立脚本 `scripts/generate_srs.py`，包含文件扫描、解析、内容分析、Word 文档生成全流程，不依赖工作区中的任何文件。

### 技能集成

**srs-generator 现已集成 requirement-analyzer 技能**：

在生成 SRS 文档时，会自动调用 `requirement-analyzer` 技能进行智能需求分析：

1. **业务流程分析** - 识别文档中的业务流程，生成 Mermaid 状态图
2. **功能需求提取** - 使用 LLM 智能提取功能需求
3. **功能分类** - 基于 LLM 完全自主决定分类层级和维度
4. **结构化输出** - 将分析结果自动填充到 SRS 功能需求章节

**集成优势**：
- 功能需求章节内容由 LLM 智能分析生成，而非模板填充
- 自动识别业务流程并生成可视化状态图
- 支持从需求文档图片（流程图、UML图）中提取功能
- 功能分类完全由 LLM 自主决策，无需预设规则

**使用方式**：
- **命令行模式**：自动检测并使用 requirement-analyzer（如果可用）
- **主会话模式**：在主会话中运行时，自动注入 LLM 回调函数，充分利用当前会话的 LLM 能力

## 使用方式

### 基本用法

```bash
python <SKILL_DIR>/scripts/generate_srs.py [输入目录] [选项]
```

其中 `<SKILL_DIR>` 为本 skill 所在目录（即 `.qoder/skills/srs-generator`）。

### 命令行选项

| 选项 | 说明 | 默认值 |
|------|------|--------|
| `--input`, `-i` | 输入目录（需求调研文件所在目录） | 当前目录 |
| `--output`, `-o` | 输出文件路径 | `./软件需求规格说明书.docx` |
| `--project`, `-p` | 项目名称 | 从文件内容推断 |
| `--config`, `-c` | 配置文件路径（JSON/YAML） | 使用内置默认配置 |
| `--chapters`, `-ch` | 启用的章节列表（逗号分隔） | 启用所有章节 |
| `--exclude`, `-e` | 排除的章节列表（逗号分隔） | 无 |
| `--template`, `-t` | 文档模板（standard/concise/detailed） | `standard` |
| `--verbose`, `-v` | 显示详细输出 | 否 |

### 示例

```bash
# 基本用法：扫描 ./需求分析 目录，自动生成
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析

# 指定输出路径和项目名称
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --output ./SRS.docx \
  --project "射洪市低保救助服务场景系统"

# 使用配置文件（自定义章节和格式）
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config ./srs_config.json

# 只生成特定章节（第 1、2、3 章）
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --chapters "1,2,3"

# 排除某些章节
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --exclude "2.1.6,2.1.8,3.6.3"

# 使用简洁模板
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --template concise

# 组合使用多个选项
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --project "低保救助系统" \
  --output ./输出/SRS.docx \
  --config ./config.json \
  --chapters "1,2,3.1,3.2,3.3,3.4,3.5" \
  --template standard \
  --verbose
```

## 配置文件（可选）

通过配置文件可以精细控制 SRS 生成的各个方面。支持 JSON 和 YAML 格式。

### 配置文件示例（JSON）

创建 `srs_config.json`：

```json
{
  "project": {
    "name": "射洪市低保救助服务场景系统",
    "version": "V1.0",
    "organization": "[待补充]",
    "date_format": "%Y年%m月%d日"
  },
  
  "chapters": {
    "enabled": [
      "1", "1.1", "1.2", "1.3", "1.4", "1.5",
      "2", "2.1", "2.1.1", "2.1.2", "2.1.3", "2.1.4", "2.1.5", "2.1.6", "2.1.7", "2.1.8",
      "2.2", "2.3", "2.4", "2.5",
      "3", "3.1", "3.1.1", "3.1.2", "3.1.3", "3.1.4",
      "3.2", "3.3", "3.4", "3.5", "3.6",
      "4", "5"
    ],
    "excluded": [
      "2.1.6",
      "2.1.8",
      "3.1.2",
      "3.6.3"
    ],
    "custom_order": []
  },
  
  "content_templates": {
    "1.1": {
      "title": "目的",
      "template": "本文档旨在明确\"{project_name}\"的软件需求规格，为系统设计、开发、测试和验收提供依据。文档遵循 GB/T 9385-2008《计算机软件需求规格说明规范》标准，详细描述系统的功能需求、性能需求、接口需求和设计约束。",
      "variables": {
        "project_name": "${project.name}"
      }
    },
    "1.2": {
      "title": "范围",
      "template": "本系统为{project_name}，主要建设内容包括：\n{content_list}",
      "prompt": "请从需求文件中提取以下信息：\n1. 系统的主要功能模块\n2. 涉及的业务流程\n3. 对接的外部系统\n4. 服务的用户群体",
      "required_fields": ["功能列表", "业务流程", "外部系统", "用户群体"]
    },
    "3.2": {
      "title": "功能需求",
      "structure": "按模块展开",
      "subsections": ["介绍", "输入", "处理", "输出"],
      "prompt": "针对每个功能模块，请描述：\n1. 功能用途和业务场景\n2. 需要的输入数据和参数\n3. 处理逻辑和业务规则\n4. 产生的输出结果"
    }
  },
  
  "format": {
    "font": {
      "body": {
        "family": "SimSun",
        "size": 12,
        "line_spacing": 1.5
      },
      "heading1": {
        "family": "SimHei",
        "size": 16,
        "bold": true
      },
      "heading2": {
        "family": "SimHei",
        "size": 14,
        "bold": true
      },
      "heading3": {
        "family": "SimHei",
        "size": 13,
        "bold": true
      }
    },
    "page": {
      "top_margin": 2.54,
      "bottom_margin": 2.54,
      "left_margin": 3.17,
      "right_margin": 3.17,
      "paper_size": "A4"
    },
    "numbering": {
      "requirement_format": "REQ-{type}-{seq:03d}",
      "type_mapping": {
        "FUNC": "功能需求",
        "PERF": "性能需求",
        "IFACE": "接口需求",
        "SEC": "安全需求",
        "OTHER": "其他需求"
      }
    }
  },
  
  "extraction_rules": {
    "keywords": [
      "功能", "需求", "应该", "必须", "支持", "提供",
      "用户", "系统", "数据", "接口", "查询", "预警"
    ],
    "ignore_patterns": [
      "^\\s*#",
      "^\\s*-",
      "^[0-9]+\\."
    ],
    "min_content_length": 50,
    "merge_similar": true
  },
  
  "output": {
    "mark_incomplete": true,
    "incomplete_marker": "[待补充]",
    "include_source_trace": true,
    "generate_index": true,
    "add_revision_history": true
  }
}
```

### 配置文件示例（YAML）

创建 `srs_config.yaml`：

```yaml
project:
  name: 射洪市低保救助服务场景系统
  version: V1.0
  organization: "[待补充]"
  date_format: "%Y年%m月%d日"

chapters:
  enabled:
    - "1"
    - "1.1"
    - "1.2"
    - "2"
    - "2.1"
    - "3"
    - "3.1"
    - "3.2"
  excluded:
    - "2.1.6"
    - "2.1.8"
    - "3.1.2"

content_templates:
  "1.1":
    title: 目的
    template: |
      本文档旨在明确"{project_name}"的软件需求规格，
      为系统设计、开发、测试和验收提供依据。
  "1.2":
    title: 范围
    prompt: |
      请从需求文件中提取：
      1. 系统的主要功能
      2. 业务范围
      3. 用户群体

format:
  font:
    body:
      family: SimSun
      size: 12
      line_spacing: 1.5
  page:
    top_margin: 2.54
    left_margin: 3.17

output:
  mark_incomplete: true
  incomplete_marker: "[待补充]"
```

### 配置项说明

#### 项目配置（project）

| 字段 | 说明 | 默认值 |
|------|------|--------|
| `name` | 项目名称 | 从文件推断 |
| `version` | 文档版本号 | V1.0 |
| `organization` | 编制单位 | [待补充] |
| `date_format` | 日期格式 | %Y年%m月%d日 |

#### 章节配置（chapters）

| 字段 | 说明 | 类型 |
|------|------|------|
| `enabled` | 启用的章节编号列表 | Array[String] |
| `excluded` | 排除的章节编号列表 | Array[String] |
| `custom_order` | 自定义章节顺序 | Array[String] |

**章节编号规则：**
- `"1"` - 表示第 1 章整体
- `"1.1"` - 表示 1.1 节
- `"3.2.1"` - 表示 3.2.1 小节
- 支持通配符：`"2.1.*"` 表示 2.1 下的所有子节

#### 内容模板（content_templates）

针对每个章节配置内容生成规则：

| 字段 | 说明 | 类型 |
|------|------|------|
| `title` | 章节标题 | String |
| `template` | 内容模板字符串 | String |
| `prompt` | AI 提示词，用于指导内容提取 | String |
| `variables` | 模板变量映射 | Object |
| `required_fields` | 必填字段列表 | Array[String] |
| `structure` | 内容结构（如"按模块展开"） | String |
| `subsections` | 子节列表（如["介绍","输入","处理","输出"]） | Array[String] |

#### 格式配置（format）

| 字段 | 说明 | 子字段 |
|------|------|-------|
| `font.body` | 正文字体 | family, size, line_spacing |
| `font.heading1/2/3` | 标题字体 | family, size, bold |
| `page` | 页面设置 | top/bottom/left/right_margin, paper_size |
| `numbering` | 编号规则 | requirement_format, type_mapping |

#### 提取规则（extraction_rules）

| 字段 | 说明 | 类型 |
|------|------|------|
| `keywords` | 需求关键词列表 | Array[String] |
| `ignore_patterns` | 忽略的正则模式 | Array[String] |
| `min_content_length` | 最小内容长度 | Integer |
| `merge_similar` | 是否合并相似内容 | Boolean |

#### 输出配置（output）

| 字段 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| `mark_incomplete` | 标注不完整章节 | Boolean | true |
| `incomplete_marker` | 不完整标记 | String | [待补充] |
| `include_source_trace` | 包含来源追溯 | Boolean | true |
| `generate_index` | 生成索引 | Boolean | true |
| `add_revision_history` | 添加修订历史 | Boolean | true |

## 预定义模板

使用 `--template` 选项快速选择文档风格：

### standard（标准版）

完整的 GB/T 9385-2008 结构，包含所有章节，适合正式项目交付。

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --template standard
```

### concise（简洁版）

只包含核心章节（1, 2, 3.1, 3.2, 3.3, 3.4, 3.5），适合快速原型或小型项目。

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --template concise
```

### detailed（详细版）

在标准版基础上，增加详细的附录、索引和需求追踪矩阵，适合大型复杂项目。

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --template detailed
```

## 执行工作流

当用户请求生成 SRS 时，按以下步骤执行：

### 步骤 1：确定输入目录和配置

1. 如果用户指定了目录，使用该目录
2. 如果用户提供配置文件，加载配置
3. 解析命令行参数（章节裁剪、模板选择等）
4. 用 Glob 工具预览目录下的文件，向用户确认

**配置优先级：**
```
命令行参数 > 配置文件 > 内置默认配置 > 硬编码默认值
```

### 步骤 2：检查并安装依赖

运行以下命令确认依赖已安装：

```bash
pip install python-docx openpyxl python-pptx pdfplumber Pillow pyyaml
```

### 步骤 2.5：解析配置并验证

1. **加载配置文件**（如果提供）
   - 支持 JSON 和 YAML 格式
   - 自动检测文件格式

2. **合并配置**
   ```python
   final_config = {
     **default_config,      # 内置默认配置
     **file_config,         # 配置文件
     **cli_args             # 命令行参数
   }
   ```

3. **验证章节编号**
   - 检查章节编号是否符合 GB/T 9385-2008 标准
   - 验证 enabled 和 excluded 是否有冲突
   - 提示用户确认不常见的章节裁剪

4. **生成配置预览**
   ```
   即将生成的 SRS 配置：
   ✓ 项目名称：射洪市低保救助服务场景系统
   ✓ 启用章节：1, 1.1, 1.2, 2, 2.1, 2.2, 3, 3.1, 3.2, 3.3, 3.4, 3.5
   ✗ 排除章节：2.1.6, 2.1.8, 3.6.3
   ✓ 使用模板：standard
   ✓ 输出路径：./软件需求规格说明书.docx
   是否继续？[Y/n]
   ```

### 步骤 3：定位脚本并执行

**定位脚本路径**：脚本位于本 skill 目录下 `scripts/generate_srs.py`。使用以下方式构建正确路径：

```bash
# 项目级 skill（推荐）
python .qoder/skills/srs-generator/scripts/generate_srs.py <输入目录> --output <输出路径> --project "<项目名称>"

# 用户级 skill
python ~/.qoder/skills/srs-generator/scripts/generate_srs.py <输入目录> --output <输出路径> --project "<项目名称>"
```

- 输出路径默认为输入目录的父目录下 `软件需求规格说明书.docx`
- 项目名称留空则自动从文件内容推断

### 步骤 4：汇报结果

向用户汇报：
- 扫描到的文件数量和类型
- 成功/失败的解析文件
- 生成的文档路径
- 待补充章节清单（`[待补充]` 标记的内容）

## 支持的输入格式

| 类型 | 扩展名 | 解析方式 |
|------|--------|----------|
| 文本 | .txt .md .rst .csv | 直接读取（多编码自动尝试） |
| Word | .docx | python-docx 提取文本和表格 |
| Word旧格式 | .doc | pypandoc 转换（需额外安装） |
| Excel | .xlsx | openpyxl 读取工作表 |
| PPT | .pptx | python-pptx 提取幻灯片文本 |
| PDF | .pdf | pdfplumber 提取文本和表格 |
| 图片 | .png .jpg .jpeg .bmp .gif .tiff | Pillow 元信息 + pytesseract OCR（可选） |

## 生成的文档结构（GB/T 9385-2008）

```
封面页（项目名称、版本号、日期等）
修订历史表
目录
1 引言
  1.1 目的
  1.2 范围
  1.3 定义、首字母缩写词和缩略语
  1.4 引用文件
  1.5 概述
2 总体描述
  2.1 产品前景
    2.1.1~2.1.8 系统/用户/硬件/软件/通信接口、内存约束、运行、场地适应性
  2.2 产品功能
  2.3 用户特征
  2.4 约束
  2.5 假设和依赖
3 具体需求
  3.1 外部接口需求（用户/硬件/软件/通信接口）
  3.2 功能需求（按模块展开：介绍、输入、处理、输出）
  3.3 性能需求
  3.4 设计约束（符合标准、硬件限制）
  3.5 软件系统属性（可靠性、可用性、安全性、可维护性、可移植性）
  3.6 其他需求（数据库、操作、场地适应性）
4 附录（来源文件清单、原始摘要、需求追踪矩阵）
5 索引
```

## 高级配置示例

### 示例 1：只生成核心功能需求

适用于快速原型设计，只关注功能需求，忽略其他非功能需求。

**配置文件 `quick_func_config.json`：**

```json
{
  "chapters": {
    "enabled": ["1", "1.1", "1.2", "2", "2.2", "3", "3.2"],
    "excluded": []
  },
  "content_templates": {
    "3.2": {
      "title": "功能需求",
      "structure": "按业务模块展开",
      "subsections": ["介绍", "输入", "处理", "输出"],
      "prompt": "请详细描述每个功能的：1)用途 2)输入数据 3)处理逻辑 4)输出结果"
    }
  },
  "output": {
    "mark_incomplete": false,
    "include_source_trace": false,
    "generate_index": false
  }
}
```

**使用方式：**

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config quick_func_config.json \
  --output 快速功能规格说明书.docx
```

### 示例 2：详细安全需求专项

适用于安全敏感系统，需要详细的安全需求章节。

**配置文件 `security_config.json`：**

```json
{
  "project": {
    "name": "XX 安全管理系统",
    "version": "V2.0"
  },
  "chapters": {
    "enabled": ["1", "2", "3"],
    "custom_order": ["3.5.3"]
  },
  "content_templates": {
    "3.5.3": {
      "title": "安全性",
      "template": "系统应具备完善的安全防护机制，包括：\n{security_list}",
      "prompt": "请从需求文件中提取所有与安全相关的需求，包括：\n1. 身份认证要求\n2. 访问控制策略\n3. 数据加密要求\n4. 审计日志需求\n5. 安全防护措施",
      "required_fields": ["认证", "授权", "加密", "审计", "防护"]
    }
  },
  "format": {
    "numbering": {
      "requirement_format": "SEC-{seq:04d}",
      "type_mapping": {
        "AUTH": "认证需求",
        "AUTHZ": "授权需求",
        "ENC": "加密需求",
        "AUDIT": "审计需求"
      }
    }
  }
}
```

**使用方式：**

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config security_config.json \
  --output 安全需求规格说明书.docx
```

### 示例 3：多环境部署配置

针对不同部署环境生成不同的 SRS 文档。

**开发环境配置 `dev_config.yaml`：**

```yaml
project:
  name: 低保救助系统（开发版）
  version: V0.9-DEV

chapters:
  enabled:
    - "1"
    - "2"
    - "3.1"
    - "3.2"
    - "3.3"
  excluded:
    - "3.4.1"  # 不需要符合正式标准
    - "3.5"    # 简化系统属性

content_templates:
  "1.1":
    title: 目的
    template: |
      本文档为{project_name}的开发阶段需求规格说明，
      用于指导迭代开发和功能验证。

output:
  mark_incomplete: true
  incomplete_marker: "[TODO]"
```

**生产环境配置 `prod_config.yaml`：**

```yaml
project:
  name: 低保救助系统（生产版）
  version: V1.0

chapters:
  enabled:
    - "1"
    - "2"
    - "3"
    - "4"
    - "5"

format:
  font:
    body:
      family: SimSun
      size: 12
  page:
    top_margin: 2.54
    left_margin: 3.17

output:
  mark_incomplete: true
  incomplete_marker: "[待补充]"
  include_source_trace: true
  generate_index: true
```

**使用方式：**

```bash
# 开发版
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config dev_config.yaml \
  --output SRS_开发版.docx

# 生产版
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config prod_config.yaml \
  --output SRS_生产版.docx
```

### 示例 4：敏捷开发轻量级配置

适用于敏捷开发团队，采用迭代式需求管理。

**配置文件 `agile_config.json`：**

```json
{
  "project": {
    "name": "低保救助系统",
    "version": "Sprint-1"
  },
  "chapters": {
    "enabled": ["1.2", "2.2", "3.2"],
    "custom_order": []
  },
  "content_templates": {
    "3.2": {
      "title": "用户故事与功能需求",
      "structure": "按用户角色展开",
      "subsections": ["用户故事", "验收标准", "功能描述"],
      "prompt": "请按以下格式描述需求：\n作为【用户角色】\n我想要【功能】\n以便于【业务价值】\n验收标准：【可验证的标准】"
    }
  },
  "format": {
    "font": {
      "body": {
        "size": 11
      }
    }
  },
  "output": {
    "mark_incomplete": false,
    "generate_index": false,
    "add_revision_history": false
  }
}
```

**使用方式：**

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config agile_config.json \
  --output Sprint1_需求说明.docx
```

### 示例 5：政府项目完整配置

严格按照 GB/T 9385-2008 标准，包含所有章节和详细的需求追踪。

**配置文件 `gov_standard_config.json`：**

```json
{
  "project": {
    "name": "射洪市低保救助服务场景系统",
    "version": "V1.0",
    "organization": "射洪市民政局",
    "security_level": "内部"
  },
  "chapters": {
    "enabled": ["*"],
    "excluded": [],
    "custom_order": []
  },
  "content_templates": {
    "1.3": {
      "title": "定义、首字母缩写词和缩略语",
      "table_columns": ["术语/缩写", "全称", "解释"],
      "prompt": "请列出文档中所有专业术语、缩写词及其定义"
    },
    "1.4": {
      "title": "引用文件",
      "list_style": "numbered",
      "prompt": "请列出所有引用的政策法规、标准规范和技术文档"
    },
    "3.2": {
      "title": "功能需求",
      "structure": "按业务流程展开",
      "subsections": ["介绍", "输入", "处理", "输出", "业务规则", "异常处理"],
      "prompt": "针对每个功能，请详细描述：\n1. 功能用途和业务场景\n2. 输入数据和参数要求\n3. 处理逻辑和业务规则\n4. 输出结果和格式\n5. 异常情况处理"
    }
  },
  "format": {
    "font": {
      "body": {
        "family": "SimSun",
        "size": 12,
        "line_spacing": 1.5
      },
      "heading1": {
        "family": "SimHei",
        "size": 16,
        "bold": true
      },
      "heading2": {
        "family": "SimHei",
        "size": 14,
        "bold": true
      },
      "heading3": {
        "family": "SimHei",
        "size": 13,
        "bold": true
      }
    },
    "page": {
      "top_margin": 2.54,
      "bottom_margin": 2.54,
      "left_margin": 3.17,
      "right_margin": 3.17,
      "paper_size": "A4"
    },
    "numbering": {
      "requirement_format": "REQ-{type}-{chapter}-{seq:03d}",
      "type_mapping": {
        "FUNC": "功能需求",
        "IFACE": "接口需求",
        "PERF": "性能需求",
        "SEC": "安全需求",
        "OTHER": "其他需求"
      }
    }
  },
  "extraction_rules": {
    "keywords": [
      "应", "应该", "必须", "需", "需要",
      "支持", "提供", "实现", "具备", "具有"
    ],
    "ignore_patterns": [
      "^\\s*#",
      "^\\s*-",
      "^[0-9]+\\.",
      "^[（(][0-9]+[）)]"
    ],
    "min_content_length": 30,
    "merge_similar": true,
    "preserve_formatting": true
  },
  "output": {
    "mark_incomplete": true,
    "incomplete_marker": "[待补充]",
    "include_source_trace": true,
    "generate_index": true,
    "add_revision_history": true,
    "add_cover_page": true,
    "add_toc": true
  }
}
```

**使用方式：**

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config gov_standard_config.json \
  --output 软件需求规格说明书（正式版）.docx
```

## 交互式配置向导

对于不熟悉配置文件的用户，可以使用交互式向导模式：

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --wizard
```

向导会依次询问：

1. **项目名称**：请输入项目全称
2. **文档版本**：V1.0（直接回车使用默认值）
3. **编制单位**：[待补充]（直接回车跳过）
4. **选择模板**：standard / concise / detailed（输入选项编号）
5. **章节裁剪**：是否需要排除某些章节？（Y/N）
   - 如果选 Y，列出可选章节供选择
6. **输出路径**：./软件需求规格说明书.docx（直接回车使用默认值）
7. **是否生成配置文件**：以便下次复用（Y/N）

向导结束后，会自动生成 SRS 文档，并可选择保存配置文件供下次使用。

## 配置验证工具

提供配置验证命令，检查配置文件是否正确：

```bash
# 验证配置文件
python .qoder/skills/srs-generator/scripts/generate_srs.py \
  --validate-config ./srs_config.json

# 预览配置效果（不生成文档）
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config ./srs_config.json \
  --dry-run
```

`--dry-run` 模式会显示：
- 将启用的章节列表
- 将排除的章节列表
- 预计生成的文档结构
- 配置中的潜在问题

## 文档格式规范

- **正文字体**：宋体（SimSun）12pt，1.5 倍行距
- **一级标题**：黑体（SimHei）16pt，加粗
- **二级标题**：黑体（SimHei）14pt，加粗
- **三级标题**：黑体（SimHei）13pt，加粗
- **页边距**：上下 2.54cm，左右 3.17cm（可通过配置修改）
- **纸张大小**：A4（可通过配置修改）
- **需求编号**：`REQ-{类型}-{序号}`（如 REQ-FUNC-001、REQ-PER-001，可通过配置自定义）
- **不完整标记**：`[待补充]`（可通过配置修改）

## 注意事项

### 配置相关

1. **配置优先级**
   ```
   命令行参数 > 配置文件 > 内置默认配置
   ```
   如果同时使用了命令行参数和配置文件，命令行参数会覆盖配置文件中的设置。

2. **章节编号验证**
   - 章节编号必须符合 GB/T 9385-2008 标准格式
   - 不支持自定义章节编号（如"第 1 章"、"A 附录"）
   - 如果启用和排除列表有冲突，排除列表优先

3. **模板变量**
   - 使用 `${project.name}` 引用项目配置中的字段
   - 使用`${chapters.total}` 获取章节总数
   - 支持自定义变量（在配置文件中定义）

4. **内容提取**
   - AI 会自动从需求文件中提取相关内容
   - 对于模糊或不完整的信息，会标注 `[待补充]`
   - 可以通过 `extraction_rules` 配置调整提取策略

### 文件格式相关

1. **输入文件编码**
   - 自动尝试 UTF-8、GBK、GB2312、GB18030、Latin-1
   - 推荐统一使用 UTF-8 编码的源文件

2. **Word 文档兼容性**
   - 生成.docx 格式（Office 2007+）
   - 兼容 WPS Office、LibreOffice 等开源办公软件
   - 字体依赖：SimSun（宋体）、SimHei（黑体）

3. **图片和表格**
   - 自动提取 Word 文档中的表格内容
   - 图片 OCR 需要额外安装 Tesseract
   - PDF 中的表格优先使用 pdfplumber 提取

### 性能优化

1. **大文件处理**
   - 单个文件超过 10MB 时会分段读取
   - 图片文件会自动压缩后处理
   - 建议将大型附件单独存放

2. **批量处理**
   - 支持同时处理多个目录
   - 可以使用通配符：`./需求分析/*`
   - 建议按模块或业务域组织需求文件

3. **缓存机制**
   - 解析结果会缓存在临时目录
   - 重复执行时使用缓存加速
   - 使用 `--no-cache` 禁用缓存

### 常见问题

**Q1: 为什么某些章节显示"[待补充]"？**

A: 当从需求文件中无法提取到足够信息时，系统会自动标注 `[待补充]`。这是为了避免编造内容，保证需求的真实性。解决方法：
- 补充相关需求文档
- 手动编辑生成的文档
- 在配置文件中提供模板内容

**Q2: 如何自定义章节标题？**

A: 在配置文件的 `content_templates` 中指定：
```json
{
  "content_templates": {
    "1.1": {
      "title": "自定义标题"
    }
  }
}
```

**Q3: 能否生成英文 SRS？**

A: 目前主要针对中文优化，但可以通过配置实现：
```json
{
  "format": {
    "font": {
      "body": {
        "family": "Times New Roman",
        "size": 12
      }
    }
  },
  "content_templates": {
    "1.1": {
      "template": "This document specifies..."
    }
  }
}
```

**Q4: 如何调整需求编号格式？**

A: 修改 `format.numbering.requirement_format`：
```json
{
  "format": {
    "numbering": {
      "requirement_format": "{project}-{type}-{seq:04d}"
      // 生成：PROJ-FUNC-0001
    }
  }
}
```

**Q5: 配置文件太复杂，有没有快速上手的方法？**

A: 有三种方式：
1. 使用预定义模板：`--template standard/concise/detailed`
2. 使用交互式向导：`--wizard`
3. 基于示例修改：复制一个示例配置，只修改项目名称和章节列表

**Q6: 生成的文档格式错乱怎么办？**

A: 检查以下几点：
- 确保安装了中文字体（SimSun、SimHei）
- 使用 Word 打开（而非 WPS 旧版本）
- 检查配置中的字体名称是否正确
- 尝试删除配置中的自定义格式设置

**Q7: 如何处理数百页的大型需求文档？**

A: 建议采用分治策略：
1. 按业务模块拆分成多个小文件
2. 使用 `--chapters` 分批生成
3. 最后手动合并或使用脚本合并
4. 考虑使用 `--template concise` 先生成核心版本

**Q8: 能否导出为 PDF 或其他格式？**

A: 目前只支持.docx 格式。可以：
1. 用 Word 另存为 PDF
2. 使用脚本批量转换：
   ```bash
   libreoffice --headless --convert-to pdf *.docx
   ```

### 技术支持

遇到问题时，可以：
1. 使用 `--verbose` 查看详细日志
2. 使用 `--dry-run` 预览配置效果
3. 检查配置文件的 JSON/YAML语法
4. 查看示例配置文件

## 功能需求智能分类

### LLM完全自主分类

srs-generator 支持基于大语言模型的**完全自主**功能分类，**无任何预设规则**：

1. **是否需要分类**：完全由LLM根据业务逻辑决定（不限功能数量）
2. **分类层级**：完全由LLM决定（1层、2层、3层或更多）
3. **分类维度**：完全由LLM决定（可使用创新分类方式）
4. **分类结构**：完全由LLM设计最优结构

**核心特点**：
- 无功能数量限制：3个功能可以分3层，30个功能可以不分层
- 无固定维度限制：LLM可以创新分类维度
- 无层级数量限制：支持任意深度的层级结构
- 递归解析：自动处理LLM返回的任意层级嵌套结构

### 使用方法

在代码中设置 LLM 回调函数：

```python
from scripts.function_analyzer import FunctionRequirementAnalyzer

# 创建分析器并设置LLM回调
analyzer = FunctionRequirementAnalyzer()
analyzer.set_llm_callback(llm_callback)

# 分析文本（自动使用LLM智能分类）
classified_functions = analyzer.analyze(text, use_llm_classification=True)
```

### LLM分类示例

LLM可能输出的分类结构：

```json
{
    "分类决策": {
        "需要分类": true,
        "分类层级": 2,
        "分类维度": "业务领域",
        "分类理由": "按业务领域分类更清晰"
    },
    "分类结构": {
        "数据查询服务": {
            "跨部门查询": ["跨部门信息查询", "数据比对分析"],
            "核实确认": ["信息核实确认", "家庭经济状况信息核对"]
        },
        "预警管理服务": {
            "预警生成": ["正向预警生成", "反向预警生成"],
            "预警处置": ["预警信息推送", "低保退出办理"]
        }
    }
}
```

### 传统分类（LLM不可用时）

当 LLM 不可用时，系统使用基于规则的传统分类：
- 功能数量 ≥ 10 时启用分层分类
- 按业务领域自动分组
- 详见 [FUNCTION_CLASSIFICATION.md](FUNCTION_CLASSIFICATION.md)

---

## 版本历史

| 版本 | 日期 | 更新内容 |
|------|------|----------|
| V1.0 | 2025-11 | 初始版本，支持基本 SRS 生成功能 |
| V2.0 | 2026-03 | 增强版：支持章节裁剪、配置化输出、交互式向导 |
| V2.1 | 2026-03 | 新增LLM智能功能分类，由LLM决定分类层级和维度 |

## 相关资源

- GB/T 9385-2008《计算机软件需求规格说明规范》
- 《社会救助暂行办法》
- 遂宁市数字政府建设相关文件
- python-docx 官方文档：https://python-docx.readthedocs.io/
