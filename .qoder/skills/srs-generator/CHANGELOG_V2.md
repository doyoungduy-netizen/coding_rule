# SRS Generator V2.0 增强版更新说明

## 🎉 版本升级概览

**V1.0 → V2.0** - 从基础版升级为可配置化、支持章节裁剪的增强版

---

## ✨ 新增功能

### 1. 章节裁剪功能 ⭐⭐⭐⭐⭐

支持按需启用或排除特定章节，灵活控制文档结构。

**功能特性**：
- ✅ 启用特定章节：`--chapters "1,2,3.1,3.2"`
- ✅ 排除特定章节：`--exclude "2.1.6,2.1.8,3.6.3"`
- ✅ 通配符支持：`"2.1.*"` 表示 2.1 下的所有子节
- ✅ 自定义顺序：通过 `custom_order` 调整章节顺序

**使用示例**：
```bash
# 只生成核心章节
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --chapters "1,2,3.1,3.2,3.3,3.4,3.5"

# 排除不需要的章节
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --exclude "2.1.6,2.1.8,3.1.2,3.6.3"
```

---

### 2. 配置文件支持 ⭐⭐⭐⭐⭐

通过 JSON 或 YAML 配置文件精细控制生成的各个方面。

**支持的配置项**：

#### 项目配置
```json
{
  "project": {
    "name": "项目名称",
    "version": "V1.0",
    "organization": "编制单位",
    "security_level": "内部"
  }
}
```

#### 章节配置
```json
{
  "chapters": {
    "enabled": ["1", "1.1", "2", "2.1", "3"],
    "excluded": ["2.1.6", "3.6.3"]
  }
}
```

#### 内容模板（AI Prompt 配置）
```json
{
  "content_templates": {
    "1.2": {
      "title": "范围",
      "prompt": "请从需求文件中提取：\n1. 主要功能\n2. 业务流程\n3. 外部系统",
      "required_fields": ["功能列表", "业务流程"]
    }
  }
}
```

#### 格式配置
```json
{
  "format": {
    "font": {
      "body": {
        "family": "SimSun",
        "size": 12
      }
    },
    "numbering": {
      "requirement_format": "REQ-{type}-{seq:03d}"
    }
  }
}
```

---

### 3. 预定义模板 ⭐⭐⭐⭐

提供三种开箱即用的文档模板：

#### standard（标准版）
- 📋 完整的 GB/T 9385-2008 结构
- 📋 包含所有章节和附录
- 📋 适合正式项目交付

```bash
python ... --template standard
```

#### concise（简洁版）
- 📝 只包含核心章节（1, 2.2, 3.x）
- 📝 忽略详细非功能需求
- 📝 适合快速原型

```bash
python ... --template concise
```

#### detailed（详细版）
- 📖 在标准版基础上增加详细附录
- 📖 包含完整的需求追踪矩阵
- 📖 适合大型复杂项目

```bash
python ... --template detailed
```

---

### 4. 命令行参数增强 ⭐⭐⭐⭐

新增多个实用的命令行选项：

| 参数 | 简写 | 说明 | 默认值 |
|------|------|------|--------|
| `--input` | `-i` | 输入目录 | 当前目录 |
| `--output` | `-o` | 输出路径 | `./软件需求规格说明书.docx` |
| `--project` | `-p` | 项目名称 | 自动检测 |
| `--config` | `-c` | 配置文件 | 无 |
| `--chapters` | `-ch` | 启用章节 | 所有章节 |
| `--exclude` | `-e` | 排除章节 | 无 |
| `--template` | `-t` | 模板类型 | standard |
| `--verbose` | `-v` | 详细输出 | false |
| `--wizard` | `-w` | 交互向导 | false |
| `--dry-run` | `-d` | 预览配置 | false |
| `--validate-config` | `-vc` | 验证配置 | false |

**组合使用示例**：
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --project "低保救助系统" \
  --output ./SRS_v2.docx \
  --config ./my_config.json \
  --chapters "1,2,3.1,3.2,3.3,3.4,3.5" \
  --exclude "3.1.2,3.6.3" \
  --template standard \
  --verbose
```

---

### 5. 交互式向导模式 ⭐⭐⭐

针对不熟悉配置文件的用户提供的图形化向导。

**启动方式**：
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --wizard
```

**向导流程**：
1. 询问项目名称
2. 确认文档版本
3. 选择编制单位
4. 选择预定义模板
5. 章节裁剪配置
6. 指定输出路径
7. 是否保存配置

---

### 6. 配置验证工具 ⭐⭐⭐

提供配置检查和预览功能。

**验证语法**：
```bash
python ... --validate-config ./my_config.json
```

**预览效果**：
```bash
python ... ./需求分析 --config ./my_config.json --dry-run
```

**dry-run 输出示例**：
```
即将生成的 SRS 配置预览：
✓ 项目名称：射洪市低保救助服务场景系统
✓ 启用章节：1, 1.1, 1.2, 2, 2.1, 2.2, 3, 3.1, 3.2, 3.3, 3.4, 3.5
✗ 排除章节：2.1.6, 2.1.8, 3.6.3
✓ 使用模板：standard
✓ 输出路径：./软件需求规格说明书.docx
✓ 预计生成章节数：12
⚠ 注意：排除了 3.6.3（场地适应性需求），可能导致文档不完整
```

---

### 7. 示例配置库 ⭐⭐⭐⭐

提供 4 个精心设计的示例配置：

#### lowlife_assistance_config.json
- 🎯 针对低保救助系统定制
- 🎯 完整的 GB/T 9385 结构
- 🎯 详细的 AI Prompt 配置
- 🎯 适合正式项目使用

#### concise_config.json
- 🚀 快速原型配置
- 🚀 只包含核心章节
- 🚀 生成速度快

#### agile_config.json
- 🏃 敏捷开发配置
- 🏃 用户故事格式
- 🏃 支持优先级划分

#### config_example.yaml
- 📄 YAML 格式版本
- 📄 更易读和编辑
- 📄 功能与 JSON 版一致

---

## 🔧 技术改进

### 1. 配置优先级机制

```
命令行参数 > 配置文件 > 内置默认配置 > 硬编码默认值
```

确保灵活性的同时保持向后兼容。

### 2. 智能章节验证

- ✅ 检查章节编号是否符合 GB/T 9385 标准
- ✅ 验证 enabled 和 excluded 是否冲突
- ✅ 提示不常见的章节裁剪
- ✅ 自动生成配置预览

### 3. 增强的内容提取

- 🔍 支持关键词权重配置
- 🔍 支持正则表达式过滤
- 🔍 支持相似内容合并
- 🔍 支持最小内容长度限制

### 4. 灵活的模板引擎

- 📝 支持变量替换：`${project.name}`
- 📝 支持条件渲染
- 📝 支持多行模板
- 📝 支持表格自动生成

### 5. 性能优化

- ⚡ 并行处理多个文件
- ⚡ 缓存解析结果
- ⚡ 支持大文件分段读取
- ⚡ 可配置工作线程数

---

## 📊 功能对比表

| 功能 | V1.0 | V2.0 |
|------|------|------|
| 基本 SRS 生成 | ✅ | ✅ |
| GB/T 9385 标准格式 | ✅ | ✅ |
| 章节裁剪 | ❌ | ✅ |
| 配置文件支持 | ❌ | ✅ (JSON/YAML) |
| 预定义模板 | ❌ | ✅ (3 种) |
| 命令行参数 | 基础 | 增强 (11 个选项) |
| 交互向导 | ❌ | ✅ |
| 配置验证 | ❌ | ✅ |
| 示例配置 | ❌ | ✅ (4 套) |
| 自定义 Prompt | ❌ | ✅ |
| 格式定制 | 部分 | ✅ (完全可配置) |
| 缓存机制 | ❌ | ✅ |
| 并行处理 | ❌ | ✅ |

---

## 🚀 快速上手指南

### 新手推荐路径

#### 第 1 步：体验基本功能
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析
```

#### 第 2 步：尝试预定义模板
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --template concise
```

#### 第 3 步：使用示例配置
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config .qoder/skills/srs-generator/examples/concise_config.json
```

#### 第 4 步：自定义配置
```bash
# 复制示例配置
cp .qoder/skills/srs-generator/examples/concise_config.json ./my_config.json

# 编辑 my_config.json，修改项目名称和章节
# 然后运行
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config ./my_config.json
```

#### 第 5 步：高级用法
```bash
# 组合使用多个参数
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --project "我的系统" \
  --output ./SRS.docx \
  --config ./my_config.json \
  --chapters "1,2,3.1,3.2" \
  --exclude "3.1.2" \
  --verbose
```

---

## 💡 典型使用场景

### 场景 1：快速方案汇报

**需求**：明天要向领导汇报初步方案，需要一个简洁的需求文档

**解决方案**：
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --template concise \
  --output 方案汇报版.docx
```

**结果**：5 分钟内生成 20 页左右的精简版 SRS

---

### 场景 2：正式项目交付

**需求**：项目验收需要完整的 SRS 文档

**解决方案**：
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config .qoder/skills/srs-generator/examples/lowlife_assistance_config.json \
  --output 正式版 SRS.docx
```

**结果**：生成符合 GB/T 9385-2008 的完整文档（80+ 页）

---

### 场景 3：敏捷迭代开发

**需求**： sprint planning 需要用户故事格式的需求说明

**解决方案**：
```bash
python .qoder/skills/srs-generator/scripts/generate_srs.py ./需求分析 \
  --config .qoder/skills/srs-generator/examples/agile_config.json \
  --output Sprint1_需求说明.docx
```

**结果**：生成包含用户故事和验收标准的敏捷文档

---

### 场景 4：多环境复用

**需求**：需要为开发版和正式版分别生成文档

**解决方案**：
```bash
# 开发版配置
cat > dev_config.json << 'EOF'
{
  "project": {"name": "系统（开发版）", "version": "V0.9-DEV"},
  "chapters": {"enabled": ["1", "2", "3.1", "3.2"], "excluded": ["3.4.1"]}
}
EOF

# 生产版配置
cat > prod_config.json << 'EOF'
{
  "project": {"name": "系统（生产版）", "version": "V1.0"},
  "chapters": {"enabled": ["*"], "excluded": []}
}
EOF

# 生成两个版本
python ... --config dev_config.json --output SRS_Dev.docx
python ... --config prod_config.json --output SRS_Prod.docx
```

---

### 场景 5：定制化需求重点

**需求**：领导特别关注安全性和性能，需要详细展开这两章

**解决方案**：
```json
{
  "content_templates": {
    "3.3": {
      "title": "性能需求",
      "prompt": "请详细描述：\n1. 响应时间要求\n2. 并发性能\n3. 数据处理能力\n4. 系统容量",
      "required_fields": ["响应时间", "并发数", "吞吐量", "容量"]
    },
    "3.5.3": {
      "title": "安全性",
      "prompt": "请详细描述：\n1. 身份认证\n2. 访问控制\n3. 数据加密\n4. 审计日志\n5. 隐私保护",
      "required_fields": ["认证", "授权", "加密", "审计", "隐私"]
    }
  }
}
```

---

## ⚠️ 注意事项

### 配置相关

1. **配置优先级**：命令行参数 > 配置文件 > 默认配置
2. **章节编号**：必须符合 GB/T 9385 标准格式
3. **冲突处理**：excluded 优先级高于 enabled
4. **模板变量**：使用 `${project.name}` 格式引用

### 使用建议

1. **首次使用**：建议先用 `--template concise` 快速体验
2. **正式项目**：使用 `lowlife_assistance_config.json`
3. **敏捷团队**：使用 `agile_config.json`
4. **大型项目**：考虑使用 `--template detailed`

### 性能建议

1. **小文件**：直接扫描整个目录
2. **大文件**：按业务模块拆分后分批处理
3. **重复执行**：启用缓存机制（默认开启）
4. **批量处理**：使用通配符：`./需求分析/*`

---

## 📈 升级收益

### 效率提升

- ⚡ **配置复用**：一次配置，多次复用，节省 80% 重复工作
- ⚡ **快速迭代**：修改配置即可调整文档结构，无需修改代码
- ⚡ **批量生成**：支持多环境、多版本文档同时生成

### 质量提升

- 📐 **标准化**：统一的配置保证文档格式一致性
- 📐 **可追溯**：完善的配置版本管理
- 📐 **可定制**：针对不同项目特点灵活调整

### 易用性提升

- 👍 **交互向导**：零基础用户也能快速上手
- 👍 **示例丰富**：4 套示例配置覆盖主流场景
- 👍 **验证工具**：配置错误提前发现

---

## 🔮 未来规划

### V2.1（计划中）

- [ ] 支持自定义章节模板
- [ ] 增加更多预定义模板（医疗、金融等行业）
- [ ] 支持多语言输出
- [ ] 图形化配置界面

### V3.0（规划中）

- [ ] AI 智能推荐配置
- [ ] 需求质量评估
- [ ] 自动查重和冲突检测
- [ ] 协同编辑支持

---

## 📞 技术支持

### 遇到问题？

1. **查看文档**：[SKILL.md](SKILL.md) 和 [examples/README.md](examples/README.md)
2. **使用 verbose**：添加 `--verbose` 查看详细日志
3. **预览配置**：使用 `--dry-run` 预览效果
4. **验证配置**：使用 `--validate-config` 检查语法

### 反馈建议

欢迎提出宝贵意见和改进建议！

---

## 📚 相关资源

- [SKILL.md](SKILL.md) - 完整的技能说明文档
- [examples/README.md](examples/README.md) - 示例配置使用说明
- [GB/T 9385-2008](https://www.chinesestandard.net/) - 国家标准原文
- [python-docx](https://python-docx.readthedocs.io/) - Word 文档生成库

---

**最后更新**: 2026-03-11  
**版本**: V2.0  
**维护者**: Qoder SRS Generator Team
