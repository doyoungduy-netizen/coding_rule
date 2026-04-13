# 需求分析师专家使用 srs-generator 技能指南

## 📋 概述

需求分析师专家已集成 `srs-generator` 技能，可以高效生成符合 GB/T 9385-2008 标准的软件需求规格说明书。

## 🎯 技能复用策略

### 优先使用 srs-generator 的场景

| 场景 | 输入 | 处理方式 | 输出 |
|------|------|---------|------|
| **有需求调研文件** | .md/.txt/.docx 文件 | srs-generator 自动分析 | 标准化 SRS 文档 |
| **政府/企业项目** | 完整需求文档 | srs-generator + standard 模板 | 符合国标的 SRS |
| **快速原型** | 初步需求 | srs-generator + concise 模板 | 简洁版 SRS |
| **批量处理** | 多个需求文件 | srs-generator 批量扫描 | 完整 SRS + 索引 |

### 需要手动分析的场景

| 场景 | 原因 | 替代方案 |
|------|------|---------|
| 只有口头描述 | 无书面文件 | 手动编写 User Story |
| 高度定制化需求 | 超出模板范围 | 手动编写 PRD |
| 敏捷迭代中 | 需要快速响应变化 | 使用看板工具 |

## 🚀 快速开始

### 1. 准备需求文件

将需求调研文件整理到统一目录：

```
需求分析/
├── 业务需求.md
├── 用户访谈记录.txt
├── 竞品分析.docx
└── 会议纪要.md
```

### 2. 基本使用

```bash
# 最简单的方式
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析
```

### 3. 指定项目信息

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --project "指标管理系统" \
  --output ./软件需求规格说明书.docx
```

### 4. 使用配置文件（推荐）

创建 `srs_config.json`:

```json
{
  "project": {
    "name": "指标管理系统",
    "version": "V1.0",
    "organization": "数据管理部"
  },
  "chapters": {
    "enabled": ["1", "2", "3.1", "3.2", "3.3", "3.4", "3.5"],
    "excluded": ["2.1.6", "2.1.8"]
  },
  "content_templates": {
    "3.2": {
      "title": "功能需求",
      "structure": "按模块展开",
      "prompt": "请详细描述每个功能的用途、输入、处理逻辑和输出"
    }
  }
}
```

执行：

```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config ./srs_config.json
```

## 📊 不同项目类型的配置模板

### 后台管理系统配置

```json
{
  "project": {
    "name": "指标管理系统",
    "version": "V1.0"
  },
  "chapters": {
    "enabled": ["1", "2", "3.1", "3.2", "3.3", "3.4", "3.5"]
  },
  "content_templates": {
    "3.2": {
      "title": "功能需求",
      "structure": "按业务模块展开",
      "subsections": ["介绍", "输入", "处理", "输出", "业务规则"]
    }
  }
}
```

### 数据中台项目配置

```json
{
  "project": {
    "name": "血缘管理系统",
    "version": "V1.0"
  },
  "chapters": {
    "enabled": ["1", "2", "3"],
    "custom_order": ["3.2", "3.1", "3.3", "3.4", "3.5"]
  },
  "content_templates": {
    "3.2": {
      "title": "功能需求",
      "structure": "按数据流程展开",
      "prompt": "请描述数据采集、存储、处理、分析、展示各环节的功能需求"
    },
    "3.5.3": {
      "title": "安全性",
      "template": "系统应具备完善的数据安全防护机制",
      "prompt": "请提取数据安全相关的需求，包括加密、脱敏、访问控制等"
    }
  }
}
```

### 快速原型配置

```json
{
  "project": {
    "name": "快速原型项目",
    "version": "V0.1"
  },
  "chapters": {
    "enabled": ["1.2", "2.2", "3.2"]
  },
  "output": {
    "mark_incomplete": true,
    "incomplete_marker": "[TODO]",
    "generate_index": false
  }
}
```

### 政府项目完整配置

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
    "excluded": []
  },
  "format": {
    "font": {
      "body": {
        "family": "SimSun",
        "size": 12,
        "line_spacing": 1.5
      }
    },
    "numbering": {
      "requirement_format": "REQ-{type}-{chapter}-{seq:03d}"
    }
  },
  "output": {
    "mark_incomplete": true,
    "include_source_trace": true,
    "generate_index": true,
    "add_revision_history": true
  }
}
```

## 🔄 典型工作流程

### 流程 1：标准项目需求分析

```
1. 收集需求文件
   ↓
2. 整理到统一目录
   ↓
3. 创建配置文件（可选）
   ↓
4. 执行 srs-generator
   ↓
5. 检查生成的 SRS 文档
   ↓
6. 补充 [待补充] 章节
   ↓
7. 组织需求评审
   ↓
8. 更新需求文档
```

### 流程 2：敏捷项目需求分析

```
1. 用户故事工作坊
   ↓
2. 记录用户故事到 Markdown 文件
   ↓
3. 执行 srs-generator（使用 agile 配置）
   ↓
4. 生成 User Story 文档
   ↓
5. 放入 Product Backlog
```

## 📝 与其他专家的协作

### 与系统架构师的协作

**输入给架构师：**
- SRS 文档（由 srs-generator 生成）
- 业务流程图
- 非功能需求清单

**从架构师获取：**
- 技术可行性评审意见
- 技术约束条件

### 与数据库架构师的协作

**输入给数据库架构师：**
- SRS 第 5 章：数据需求
- 数据实体清单
- 数据流图

**从数据库架构师获取：**
- 数据建模建议
- 数据库选型建议

### 与测试工程师的协作

**输入给测试工程师：**
- SRS 第 8 章：验收标准
- 业务规则清单

**从测试工程师获取：**
- 可测试性评审意见
- 测试场景建议

## 🎯 质量检查清单

### 生成前检查

- [ ] 需求文件已整理到统一目录
- [ ] 需求文件格式正确（.md/.txt/.docx）
- [ ] 项目名称已确认
- [ ] 配置文件已准备（如使用）
- [ ] 章节裁剪已确认

### 生成后检查

- [ ] 所有章节编号正确
- [ ] 需求编号连续
- [ ] 图表已正确插入
- [ ] `[待补充]` 章节已识别
- [ ] 需求跟踪矩阵完整

### 评审前检查

- [ ] 需求清晰度 > 90%
- [ ] 需求可测试性 > 95%
- [ ] 需求一致性 > 98%
- [ ] 技术可行性已确认
- [ ] 业务方已审阅

## ⚠️ 注意事项

### 1. 文件组织

**推荐结构：**
```
需求分析/
├── 01-业务需求/
│   ├── 业务流程.md
│   └── 业务规则.md
├── 02-用户需求/
│   ├── 用户角色.md
│   └── 使用场景.md
├── 03-功能需求/
│   ├── 模块 A 需求.md
│   └── 模块 B 需求.md
└── 04-非功能需求/
    ├── 性能需求.md
    └── 安全需求.md
```

### 2. 配置优化

- 首次使用建议使用 `--wizard` 交互式向导
- 正式项目建议使用 `--template standard`
- 快速原型使用 `--template concise`
- 大型项目使用 `--template detailed`

### 3. 需求变更

- 需求变更时，更新需求文件后重新执行 srs-generator
- 使用 `--output` 指定不同文件名保留历史版本
- 在配置文件中启用 `add_revision_history: true`

## 📚 参考资源

### srs-generator 文档

- 技能位置：`.qoder/skills/srs-generator/SKILL.md`
- 支持格式：.md, .txt, .docx, .pdf, .xlsx 等
- 输出格式：.docx（Word 格式）

### 需求分析师专家配置

- 配置文件：`.qoder/agents/requirements-analyst.md`
- 完整工作流程：包含 10 个步骤的需求分析流程
- 成果物清单：6 类需求交付物

### 国家标准

- GB/T 9385-2008《计算机软件需求规格说明规范》
- 符合国标的文档结构和格式要求

## 💡 最佳实践

### 1. 需求文件编写技巧

**好的需求描述：**
```markdown
## 功能：指标配置

### 业务场景
业务人员需要配置各类指标的 calculation 规则，支持定时自动计算。

### 功能描述
系统应提供指标配置界面，支持：
1. 指标基本信息录入（名称、编码、描述）
2. 计算公式定义（支持 SQL 表达式）
3. 计算频率设置（实时/每天/每周）
4. 数据来源配置

### 输入要求
- 指标名称：必填，长度 2-50 字符
- 指标编码：必填，符合命名规范
- 计算公式：必填，SQL 语法正确

### 处理逻辑
1. 验证输入数据完整性
2. 检查指标编码唯一性
3. 验证 SQL 表达式语法
4. 保存配置到数据库

### 输出结果
- 保存成功：显示"配置成功"提示
- 保存失败：显示具体错误信息

### 业务规则
- BR-001: 指标编码全局唯一
- BR-002: 计算公式必须可执行
```

**模糊的需求描述（应避免）：**
```markdown
系统应该支持指标配置，大概需要录入一些信息，
然后保存到数据库，最好能自动计算。
```

### 2. 配置文件复用

建立项目配置库：

```
srs-configs/
├── backend-system.json      # 后台管理系统配置
├── data-platform.json       # 数据中台配置
├── government.json          # 政府项目配置
├── agile.json              # 敏捷项目配置
└── quick-prototype.json    # 快速原型配置
```

### 3. 版本管理

```bash
# 版本 1.0 - 初始版本
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --project "指标管理系统" \
  --output ./SRS_v1.0.docx

# 版本 1.1 - 需求变更后
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析_v2 \
  --project "指标管理系统" \
  --output ./SRS_v1.1.docx
```

### 4. 需求评审准备

生成 SRS 后，准备评审材料：

```bash
# 生成评审版（带详细索引）
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config review_config.json \
  --output ./SRS_评审版.docx

# 生成汇报 PPT（使用 qoderwork-ppt 技能）
# 基于 SRS 内容生成需求评审汇报 PPT
```

## 🎓 培训材料

### 新手入门

1. **第一次使用**：从 `--wizard` 交互式向导开始
2. **理解配置**：阅读 srs-generator 的 SKILL.md 文档
3. **实践练习**：用一个小型项目练手
4. **建立模板**：积累适合本组织的配置模板

### 进阶使用

1. **定制模板**：根据项目类型定制 content_templates
2. **批量处理**：同时处理多个需求目录
3. **自动化集成**：集成到 CI/CD 流程
4. **质量度量**：建立需求质量评估指标

---

**文档版本**: V1.0  
**更新日期**: 2026-04-07  
**维护者**: 需求分析师专家
