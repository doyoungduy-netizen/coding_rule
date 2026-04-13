# SRS Generator 配置示例

本目录包含多个 SRS 生成配置文件示例，适用于不同的使用场景。

## 📁 配置文件列表

### 1. lowlife_assistance_config.json ⭐ 推荐
**适用场景**：射洪市低保救助服务场景系统（完整版）

这是最完整的配置，包含所有章节和详细的模板定义。

**特点**：
- ✅ 完整的 GB/T 9385-2008 章节结构
- ✅ 详细的 content_templates 定义
- ✅ 针对低保救助系统的定制 prompt
- ✅ 完整的格式配置
- ✅ 包含需求提取规则

**使用方式**：
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config .qoder/skills/srs-generator/examples/lowlife_assistance_config.json
```

---

### 2. concise_config.json
**适用场景**：快速原型、小型项目、初步方案

**特点**：
- ✅ 只包含核心章节（1, 2.2, 3.x）
- ✅ 忽略详细的非功能需求和附录
- ✅ 文档更简洁，生成速度更快
- ❌ 不包含需求追溯和索引

**使用方式**：
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config .qoder/skills/srs-generator/examples/concise_config.json \
  --output 简洁版 SRS.docx
```

---

### 3. agile_config.json
**适用场景**：敏捷开发团队、迭代式需求管理

**特点**：
- ✅ 采用用户故事（User Story）格式
- ✅ 包含验收标准（Given-When-Then）
- ✅ 支持优先级划分（Must/Should/Could/Won't）
- ✅ 需求编号格式：US-001, US-002...
- ❌ 不符合严格的 GB/T 9385 标准

**使用方式**：
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config .qoder/skills/srs-generator/examples/agile_config.json \
  --output Sprint1_需求说明.docx
```

---

### 4. config_example.yaml
**适用场景**：喜欢 YAML 格式的用户

这是 `lowlife_assistance_config.json` 的 YAML 版本，功能完全相同。

**特点**：
- ✅ YAML 格式，更易读和编辑
- ✅ 支持注释
- ✅ 结构与 JSON 版本一致
- ✅ 完整的配置项

**使用方式**：
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config .qoder/skills/srs-generator/examples/config_example.yaml
```

---

## 🔧 配置项详解

### 项目配置（project）

```yaml
project:
  name: "项目名称"           # 或使用 ${auto_detect} 自动检测
  version: "V1.0"            # 文档版本号
  organization: "编制单位"    # 或使用 [待补充]
  security_level: "内部"     # 文档密级
  date_format: "%Y年%m月%d日" # 日期格式
```

### 章节配置（chapters）

```yaml
chapters:
  enabled:
    - "1"         # 第 1 章整体
    - "1.1"       # 1.1 节
    - "2.1.*"     # 2.1 下的所有子节（通配符）
  
  excluded:
    - "2.1.6"     # 排除特定章节
    - "3.6.3"     # 排除不需要的章节
  
  custom_order: []  # 自定义顺序，空表示使用默认
```

### 内容模板（content_templates）

针对每个章节定义内容生成规则：

```yaml
content_templates:
  "1.1":  # 章节编号
    title: "目的"  # 章节标题
    template: |  # 内容模板
      本文档旨在明确"{project_name}"的软件需求规格。
    variables:  # 模板变量
      project_name: "${project.name}"
  
  "1.2":
    title: "范围"
    prompt: |  # AI 提示词
      请从需求文件中提取以下信息：
      1. 系统的主要功能模块
      2. 涉及的业务流程
    required_fields:  # 必填字段
      - 功能列表
      - 业务流程
  
  "3.2":
    title: "功能需求"
    structure: "按业务模块展开"  # 内容组织结构
    subsections:  # 子节列表
      - "介绍"
      - "输入"
      - "处理"
      - "输出"
    modules:  # 功能模块列表
      - "低保申请受理"
      - "跨部门信息查询"
```

### 格式配置（format）

```yaml
format:
  font:
    body:
      family: "SimSun"   # 宋体
      size: 12           # 12pt
      line_spacing: 1.5  # 1.5 倍行距
    
    heading1:
      family: "SimHei"   # 黑体
      size: 16
      bold: true
  
  page:
    top_margin: 2.54     # 上边距（cm）
    bottom_margin: 2.54
    left_margin: 3.17    # 左边距（cm）
    right_margin: 3.17
    paper_size: "A4"
  
  numbering:
    requirement_format: "REQ-{type}-{seq:03d}"
    type_mapping:
      FUNC: "功能需求"
      PERF: "性能需求"
```

### 输出配置（output）

```yaml
output:
  mark_incomplete: true          # 标注不完整章节
  incomplete_marker: "[待补充]"   # 标记文本
  include_source_trace: true     # 包含来源追溯
  generate_index: true           # 生成索引
  add_revision_history: true     # 添加修订历史
  add_cover_page: true           # 添加封面
  add_toc: true                  # 添加目录
  toc_depth: 3                   # 目录深度
```

---

## 🎯 快速开始

### 方法 1：使用预定义模板

```bash
# 标准版（完整 GB/T 9385 结构）
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --template standard

# 简洁版（核心章节）
python .qoder/skills/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --template concise

# 详细版（含完整附录和索引）
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --template detailed
```

### 方法 2：基于示例配置修改

1. 复制一个最接近的示例配置
2. 修改项目名称和章节列表
3. 调整 content_templates 中的 prompt
4. 运行生成命令

```bash
cp .qoder/skills/srs-generator/examples/concise_config.json ./my_config.json

# 编辑 my_config.json，修改：
# - project.name
# - chapters.enabled
# - content_templates

python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config ./my_config.json
```

### 方法 3：交互式向导

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --wizard
```

向导会依次询问：
1. 项目名称
2. 文档版本
3. 编制单位
4. 选择模板
5. 章节裁剪
6. 输出路径
7. 是否保存配置

---

## 💡 最佳实践

### 1. 第一次使用

建议先使用 `concise_config.json` 快速生成一个简化版，了解基本流程：

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config .qoder/skills/srs-generator/examples/concise_config.json
```

### 2. 正式项目

使用 `lowlife_assistance_config.json` 或 `config_example.yaml` 生成完整版：

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config .qoder/skills/srs-generator/examples/lowlife_assistance_config.json
```

### 3. 定制化需求

基于示例配置，根据实际需求调整：

```yaml
# 只关注功能需求
chapters:
  enabled: ["1.2", "2.2", "3.2"]

# 强调安全性
content_templates:
  "3.5.3":
    title: "安全性"
    required_fields: ["认证", "授权", "加密", "审计", "隐私"]
```

### 4. 多环境复用

为不同环境创建不同配置：

```bash
# 开发版
python ... --config dev_config.json --output SRS_Dev.docx

# 生产版
python ... --config prod_config.json --output SRS_Prod.docx
```

---

## 🔍 配置验证

使用以下命令验证配置文件是否正确：

```bash
# 验证语法
python .qoder/skills/srs-generator/scripts/generate_srs.py \
  --validate-config ./my_config.json

# 预览效果（不生成文档）
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config ./my_config.json \
  --dry-run
```

---

## 📝 自定义 Prompt 技巧

好的 prompt 能显著提升内容质量：

### ❌ 不好的 Prompt

```yaml
prompt: "描述功能需求"  # 太笼统
```

### ✅ 好的 Prompt

```yaml
prompt: |
  请详细描述该功能，包括：
  
  1. 【业务场景】
     - 什么情况下使用此功能
     - 主要用户角色是谁
  
  2. 【输入数据】
     - 需要哪些输入参数
     - 数据来源是什么
     - 数据格式要求
  
  3. 【处理逻辑】
     - 业务规则有哪些
     - 如何处理异常情况
     - 是否需要与其他系统集成
  
  4. 【输出结果】
     - 生成什么结果
     - 结果的格式
     - 如何呈现给用户
```

---

## 🆘 常见问题

### Q: 配置文件太复杂，看不懂怎么办？

A: 从 `concise_config.json` 开始，只修改 `project.name`，其他保持默认。

### Q: 如何添加自定义章节？

A: 在 `chapters.enabled` 中添加章节编号（如 `"3.7"`），并在 `content_templates` 中定义模板。

### Q: 能否混合使用命令行参数和配置文件？

A: 可以！命令行参数会覆盖配置文件中的设置。

```bash
python ... --config ./my_config.json --project "新项目名称"
# 最终使用"新项目名称"
```

### Q: 如何复用配置？

A: 将配置文件复制到项目目录，加入版本控制：

```bash
cp .qoder/skills/srs-generator/examples/lowlife_assistance_config.json \
   ./project/srs_config.json

git add ./project/srs_config.json
```

---

## 📚 相关文档

- [主 SKILL.md](../SKILL.md) - 完整的技能说明
- [GB/T 9385-2008](https://www.chinesestandard.net/) - 计算机软件需求规格说明规范
- [python-docx](https://python-docx.readthedocs.io/) - Word 文档生成库

---

## 📞 技术支持

遇到问题时：
1. 查看 [SKILL.md](../SKILL.md) 中的"常见问题"部分
2. 使用 `--verbose` 查看详细日志
3. 使用 `--dry-run` 预览配置效果
