> # 模板使用说明
>
> **适用专家**: 需求分析师  
> **使用方式**: 复制此模板，将占位符替换为实际项目信息  
> **输出位置**: `docs/01-requirements/flow/BPF_{模块名}_{流程名}.md`
>
> ## 占位符列表
>
> | 占位符 | 说明 | 示例 |
> |--------|------|------|
> | `{文档编号}` | 文档唯一编号 | BPF-001 |
> | `{版本号}` | 文档版本 | V1.0 |
> | `{日期}` | 文档日期 | 2026-04-10 |
> | `{模块名}` | 功能模块名称 | UserMgmt |
> | `{流程名}` | 业务流程名称 | CRUD |
> | `{项目名称}` | 项目/系统名称 | PermAuth |
> | `{实体名}` | 业务实体名称 | 用户 |
> | `{操作名}` | 操作名称 | 创建 |
> | `{角色/系统}` | 参与者角色或系统 | 系统管理员 |
> | `{错误码}` | 错误码 | USER_001 |
>
> ---

# 业务流程图 - {实体名} {操作名}流程

**文档编号**: {文档编号}  
**版本**: {版本号}  
**日期**: {日期}  
**状态**: 草案  

---

## 1. 流程概述

本文档描述 {项目名称} 系统中{模块名}模块的完整业务流程，包括{实体名}的<!-- 在此填写: 流程范围，如创建、查询、修改、删除 -->等核心操作。

### 1.1 流程参与者

| 参与者 | 职责 |
|--------|------|
| <!-- 在此填写: 参与者1，如系统管理员 --> | <!-- 在此填写: 职责1 --> |
| <!-- 在此填写: 参与者2，如{实体名}管理服务 --> | <!-- 在此填写: 职责2 --> |
| <!-- 在此填写: 参与者3，如数据库 --> | <!-- 在此填写: 职责3 --> |
| <!-- 在此填写: 参与者4，如审计服务 --> | <!-- 在此填写: 职责4 --> |

---

## 2. {实体名}创建流程

### 2.1 流程图

```mermaid
flowchart TD
    Start([开始]) --> Input[输入{实体名}信息<br/><!-- 在此填写: 字段1/字段2/字段3 -->]
    Input --> ValidateFormat{校验参数格式?}
    
    ValidateFormat -->|格式错误| FormatError[返回格式错误<br/>{错误码}]
    FormatError --> End1([结束])
    
    ValidateFormat -->|格式正确| CheckUnique{<!-- 在此填写: 唯一性校验条件，如编码已存在? -->}
    CheckUnique -->|是| UniqueError[返回错误<br/>{错误码}]
    UniqueError --> End1
    
    CheckUnique -->|否| ProcessData[<!-- 在此填写: 数据处理，如加密/格式化 -->]
    ProcessData --> CreateRecord[创建{实体名}记录]
    CreateRecord --> AuditLog1[记录审计日志<br/>操作类型: CREATE_{实体名}]
    AuditLog1 --> ReturnSuccess1[返回成功<br/>{实体名}ID + createTime]
    ReturnSuccess1 --> End1
```

### 2.2 流程说明

| 步骤 | 活动 | 输入 | 输出 | 异常处理 |
|------|------|------|------|----------|
| 1 | 输入{实体名}信息 | <!-- 在此填写: 输入字段 --> | - | - |
| 2 | 校验参数格式 | 所有输入字段 | 校验结果 | 格式错误返回 {错误码} |
| 3 | 校验唯一性 | <!-- 在此填写: 唯一性字段 --> | 是否存在 | 存在返回 {错误码} |
| 4 | <!-- 在此填写: 数据处理 --> | <!-- 在此填写: 输入 --> | <!-- 在此填写: 输出 --> | - |
| 5 | 创建{实体名}记录 | {实体名}数据 | {实体名}ID | - |
| 6 | 记录审计日志 | 操作信息 | 日志记录 | - |
| 7 | 返回结果 | {实体名}ID | 响应数据 | - |

---

## 3. {实体名}查询流程

### 3.1 流程图

```mermaid
flowchart TD
    Start2([开始]) --> InputQuery[输入查询条件<br/><!-- 在此填写: 查询字段/分页参数 -->]
    InputQuery --> ValidatePage{校验分页参数?}
    
    ValidatePage -->|参数错误| PageError[返回参数错误]
    PageError --> End2([结束])
    
    ValidatePage -->|参数正确| BuildQuery[构建动态查询条件]
    BuildQuery --> QueryDB[执行分页查询]
    QueryDB --> ProcessResult[处理查询结果<br/><!-- 在此填写: 如脱敏敏感字段 -->]
    ProcessResult --> ReturnData[返回{实体名}列表<br/>+ 分页信息]
    ReturnData --> End2
```

### 3.2 流程说明

| 步骤 | 活动 | 输入 | 输出 | 异常处理 |
|------|------|------|------|----------|
| 1 | 输入查询条件 | <!-- 在此填写: 查询字段 -->（模糊）、<!-- 状态字段 -->、页码、每页条数 | - | - |
| 2 | 校验分页参数 | page, size | 校验结果 | 参数非法返回 400 |
| 3 | 构建查询条件 | 查询参数 | SQL 条件 | - |
| 4 | 执行查询 | 查询条件 | {实体名}列表 | - |
| 5 | 处理结果 | 原始数据 | 处理后的数据 | - |
| 6 | 返回结果 | 处理后的数据 | JSON 响应 | - |

---

## 4. {实体名}修改流程

### 4.1 流程图

```mermaid
flowchart TD
    Start3([开始]) --> InputUpdate[输入修改信息<br/>{实体名}ID + 修改字段]
    InputUpdate --> CheckEntity{{实体名}存在?}
    
    CheckEntity -->|不存在| EntityNotFound[返回错误<br/>{错误码}]
    EntityNotFound --> End3([结束])
    
    CheckEntity -->|存在| CheckField{修改了<!-- 字段 -->?}
    CheckField -->|是| CheckExist{新值已存在?}
    CheckExist -->|是| ExistError[返回错误<br/>{错误码}]
    ExistError --> End3
    CheckExist -->|否| UpdateRecord[更新{实体名}记录]
    CheckField -->|否| UpdateRecord
    
    UpdateRecord --> AuditLog2[记录审计日志<br/>操作类型: UPDATE_{实体名}]
    AuditLog2 --> ReturnSuccess2[返回成功<br/>更新后的{实体名}信息]
    ReturnSuccess2 --> End3
```

### 4.2 流程说明

| 步骤 | 活动 | 输入 | 输出 | 异常处理 |
|------|------|------|------|----------|
| 1 | 输入修改信息 | {实体名}ID、<!-- 在此填写: 可修改字段 --> | - | - |
| 2 | 校验{实体名}存在性 | {实体名}ID | 是否存在 | 不存在返回 {错误码} |
| 3 | 校验唯一性 | 新值（如修改） | 是否被占用 | 占用返回 {错误码} |
| 4 | 更新{实体名}记录 | 修改后的数据 | 影响行数 | - |
| 5 | 记录审计日志 | 操作信息 | 日志记录 | - |
| 6 | 返回结果 | 更新后的数据 | JSON 响应 | - |

---

## 5. {实体名}删除流程

### 5.1 流程图

```mermaid
flowchart TD
    Start4([开始]) --> InputDelete[输入删除信息<br/>{实体名}ID + 删除类型]
    InputDelete --> CheckEntity2{{实体名}存在?}
    
    CheckEntity2 -->|不存在| EntityNotFound2[返回错误<br/>{错误码}]
    EntityNotFound2 --> End4([结束])
    
    CheckEntity2 -->|存在| CheckDeleteType{删除类型?}
    
    CheckDeleteType -->|物理删除| CheckRelation{{实体名}有关联?}
    CheckRelation -->|是| HasRelationError[返回错误<br/>{错误码}]
    HasRelationError --> End4
    CheckRelation -->|否| PhysicalDelete[物理删除{实体名}<br/>清理关联数据]
    PhysicalDelete --> AuditLog3[记录审计日志<br/>操作类型: DELETE_{实体名}_PHYSICAL]
    AuditLog3 --> ReturnSuccess3[返回成功]
    ReturnSuccess3 --> End4
    
    CheckDeleteType -->|逻辑删除| LogicalDelete[更新状态为DELETED]
    LogicalDelete --> AuditLog4[记录审计日志<br/>操作类型: DELETE_{实体名}_LOGICAL]
    AuditLog4 --> ReturnSuccess4[返回成功]
    ReturnSuccess4 --> End4
```

### 5.2 流程说明

| 步骤 | 活动 | 输入 | 输出 | 异常处理 |
|------|------|------|------|----------|
| 1 | 输入删除信息 | {实体名}ID、删除类型（逻辑/物理） | - | - |
| 2 | 校验{实体名}存在性 | {实体名}ID | 是否存在 | 不存在返回 {错误码} |
| 3 | 判断删除类型 | 删除类型 | 逻辑/物理 | - |
| 4 | 物理删除检查 | {实体名}ID | 是否有关联 | 有关联返回 {错误码} |
| 5 | 物理删除 | {实体名}ID | 删除结果 | - |
| 6 | 逻辑删除 | {实体名}ID | 更新结果 | - |
| 7 | 记录审计日志 | 操作信息 | 日志记录 | - |
| 8 | 返回结果 | 操作结果 | JSON 响应 | - |

---

## 6. {实体名}状态变更流程

### 6.1 流程图

```mermaid
flowchart TD
    Start5([开始]) --> InputStatus[输入状态变更信息<br/>{实体名}ID + 目标状态]
    InputStatus --> CheckEntity3{{实体名}存在?}
    
    CheckEntity3 -->|不存在| EntityNotFound3[返回错误<br/>{错误码}]
    EntityNotFound3 --> End5([结束])
    
    CheckEntity3 -->|存在| CheckCurrentStatus{获取当前状态}
    CheckCurrentStatus --> CompareStatus{当前状态=目标状态?}
    
    CompareStatus -->|是| SameStatusError[返回错误<br/>{错误码}]
    SameStatusError --> End5
    
    CompareStatus -->|否| UpdateStatus[更新{实体名}状态]
    UpdateStatus --> CheckTargetStatus{目标状态?}
    
    CheckTargetStatus -->|DISABLED| ProcessDisable[<!-- 在此填写: 禁用时的附加处理，如清除会话 -->]
    ProcessDisable --> AuditLog5[记录审计日志<br/>操作类型: DISABLE_{实体名}]
    AuditLog5 --> ReturnSuccess5[返回成功]
    ReturnSuccess5 --> End5
    
    CheckTargetStatus -->|ENABLED| AuditLog6[记录审计日志<br/>操作类型: ENABLE_{实体名}]
    AuditLog6 --> ReturnSuccess6[返回成功]
    ReturnSuccess6 --> End5
```

### 6.2 流程说明

| 步骤 | 活动 | 输入 | 输出 | 异常处理 |
|------|------|------|------|----------|
| 1 | 输入状态变更信息 | {实体名}ID、目标状态（ENABLED/DISABLED） | - | - |
| 2 | 校验{实体名}存在性 | {实体名}ID | 是否存在 | 不存在返回 {错误码} |
| 3 | 获取当前状态 | {实体名}ID | 当前状态 | - |
| 4 | 比较状态 | 当前状态 vs 目标状态 | 是否相同 | 相同返回 {错误码} |
| 5 | 更新状态 | 目标状态 | 更新结果 | - |
| 6 | 禁用处理 | {实体名}ID | <!-- 处理结果 --> | - |
| 7 | 记录审计日志 | 操作信息 | 日志记录 | - |
| 8 | 返回结果 | 操作结果 | JSON 响应 | - |

---

## 7. 完整{实体名}生命周期流程

### 7.1 泳道图

```mermaid
flowchart TB
    subgraph {角色/系统}
        A1[创建{实体名}] --> A2[<!-- 后续操作1 -->]
        A2 --> A3[日常使用]
        A3 --> A4{需要修改?}
        A4 -->|是| A5[修改信息]
        A5 --> A3
        A4 -->|否| A6{需要禁用?}
        A6 -->|是| A9[禁用{实体名}]
        A9 --> A10[启用{实体名}]
        A10 --> A3
        A6 -->|否| A11[删除{实体名}]
    end
    
    subgraph 系统
        S1[校验数据] --> S2[创建记录]
        S2 --> S3[记录日志]
        S5[更新记录] --> S3
        S9[更新状态] --> S3
        S11[删除记录] --> S3
    end
    
    subgraph 数据库
        D1[({实体名}表)]
        D2[(审计日志表)]
    end
    
    A1 -.-> S1
    S2 -.-> D1
    S3 -.-> D2
    A5 -.-> S5
    A9 -.-> S9
    A10 -.-> S9
    A11 -.-> S11
```

---

## 8. 异常处理汇总

| 异常代码 | 异常描述 | 触发条件 | 处理方式 |
|----------|----------|----------|----------|
| <!-- {错误码} --> | <!-- 描述1 --> | <!-- 条件1 --> | <!-- 处理方式1 --> |
| <!-- {错误码} --> | <!-- 描述2 --> | <!-- 条件2 --> | <!-- 处理方式2 --> |
| <!-- {错误码} --> | <!-- 描述3 --> | <!-- 条件3 --> | <!-- 处理方式3 --> |

---

## 9. 流程验收标准

| 验收项 | 验收标准 | 验收方法 |
|--------|----------|----------|
| 创建流程 | 正常流程创建成功；异常分支返回正确错误码 | 流程测试 |
| 查询流程 | 支持各种查询条件，返回正确分页结果 | 流程测试 |
| 修改流程 | 正常修改成功；重复值返回错误 | 流程测试 |
| 删除流程 | 逻辑删除保留数据；物理删除清理关联 | 流程测试 |
| 状态切换 | 状态切换正确 | 流程测试 |

---

**文档结束**
