# {项目名称} ER 图

## 文档信息

**版本**: {版本号}  
**日期**: {日期}  
**作者**: 数据库架构师

---

> ## 模板使用说明
> 
> 本模板用于创建数据库ER图文档（Entity Relationship Diagram），请按以下步骤使用：
> 
> 1. 替换占位符：`{项目名称}`、`{版本号}`、`{日期}`、`{entity_name}` 等
> 2. 根据实际业务需求修改实体定义和关系
> 3. 使用 Mermaid erDiagram 语法绘制ER图
> 4. 确保实体关系说明与数据库设计一致

---

## 1. 实体关系总览

{项目名称} 采用 {架构模式，如 RBAC/领域驱动/经典关系} 模型，包含 {数量} 张核心表：

| 序号 | 实体 | 表名 | 说明 |
|------|------|------|------|
| 1 | {实体A} | {table_prefix}_{entity_a} | {说明} |
| 2 | {实体B} | {table_prefix}_{entity_b} | {说明} |
| 3 | {实体C} | {table_prefix}_{entity_c} | {说明} |
| 4 | {实体A}与{实体B}关联 | {table_prefix}_{entity_a}_{entity_b} | {实体A}与{实体B}的多对多关系 |
| 5 | {实体B}与{实体C}关联 | {table_prefix}_{entity_b}_{entity_c} | {实体B}与{实体C}的多对多关系 |

---

## 2. ER 图（Mermaid 格式）

```mermaid
erDiagram
    %% 实体定义
    {ENTITY_A} {
        bigint id PK "主键ID"
        varchar {code_field} UK "{编码说明}"
        varchar {name_field} "{名称说明}"
        tinyint status "状态:0-禁用,1-启用"
        varchar created_by "创建人"
        datetime created_at "创建时间"
        varchar updated_by "更新人"
        datetime updated_at "更新时间"
        tinyint deleted "逻辑删除:0-未删除,1-已删除"
    }
    
    {ENTITY_B} {
        bigint id PK "主键ID"
        varchar {code_field} UK "{编码说明}"
        varchar {name_field} "{名称说明}"
        varchar description "{描述说明}"
        tinyint status "状态:0-禁用,1-启用"
        varchar created_by "创建人"
        datetime created_at "创建时间"
        varchar updated_by "更新人"
        datetime updated_at "更新时间"
        tinyint deleted "逻辑删除:0-未删除,1-已删除"
    }
    
    {ENTITY_C} {
        bigint id PK "主键ID"
        bigint parent_id FK "父节点ID,0表示顶级"
        varchar {code_field} UK "{编码说明}"
        varchar {name_field} "{名称说明}"
        tinyint {type_field} "{类型说明}:1-{类型1},2-{类型2}"
        varchar path "路径/路由"
        varchar icon "图标"
        int sort_order "排序号"
        varchar description "{描述说明}"
        tinyint status "状态:0-禁用,1-启用"
        varchar created_by "创建人"
        datetime created_at "创建时间"
        varchar updated_by "更新人"
        datetime updated_at "更新时间"
        tinyint deleted "逻辑删除:0-未删除,1-已删除"
    }
    
    {ENTITY_A}_{ENTITY_B} {
        bigint id PK "主键ID"
        bigint {entity_a}_id FK "{实体A}ID"
        bigint {entity_b}_id FK "{实体B}ID"
        varchar created_by "创建人"
        datetime created_at "创建时间"
    }
    
    {ENTITY_B}_{ENTITY_C} {
        bigint id PK "主键ID"
        bigint {entity_b}_id FK "{实体B}ID"
        bigint {entity_c}_id FK "{实体C}ID"
        varchar created_by "创建人"
        datetime created_at "创建时间"
    }
    
    %% 关系定义
    {ENTITY_A} ||--o{ {ENTITY_A}_{ENTITY_B} : "拥有"
    {ENTITY_B} ||--o{ {ENTITY_A}_{ENTITY_B} : "分配给"
    {ENTITY_B} ||--o{ {ENTITY_B}_{ENTITY_C} : "拥有"
    {ENTITY_C} ||--o{ {ENTITY_B}_{ENTITY_C} : "分配给"
    {ENTITY_C} ||--o{ {ENTITY_C} : "父子关系"
```

---

## 3. 实体关系详细说明

### 3.1 {实体A}与{实体B}关系

```
┌─────────────────┐         ┌─────────────────────────┐         ┌─────────────────┐
│ {table_prefix}  │         │   {table_prefix}        │         │ {table_prefix}  │
│  _{entity_a}    │◄───────►│  _{entity_a}_{entity_b} │◄───────►│  _{entity_b}    │
│   ({实体A})      │   1:N   │       (关联表)           │   N:1   │   ({实体B})      │
└─────────────────┘         └─────────────────────────┘         └─────────────────┘
```

**关系说明**:
- 一个{实体A}可以拥有多个{实体B}（1:N）
- 一个{实体B}可以分配给多个{实体A}（N:1）
- 通过 {table_prefix}_{entity_a}_{entity_b} 关联表实现多对多关系
- 关联表包含联合唯一索引 ({entity_a}_id, {entity_b}_id)，防止重复关联

### 3.2 {实体B}与{实体C}关系

```
┌─────────────────┐         ┌─────────────────────────┐         ┌─────────────────┐
│ {table_prefix}  │         │   {table_prefix}        │         │ {table_prefix}  │
│  _{entity_b}    │◄───────►│  _{entity_b}_{entity_c} │◄───────►│  _{entity_c}    │
│   ({实体B})      │   1:N   │       (关联表)           │   N:1   │   ({实体C})      │
└─────────────────┘         └─────────────────────────┘         └─────────────────┘
```

**关系说明**:
- 一个{实体B}可以拥有多个{实体C}（1:N）
- 一个{实体C}可以分配给多个{实体B}（N:1）
- 通过 {table_prefix}_{entity_b}_{entity_c} 关联表实现多对多关系
- 关联表包含联合唯一索引 ({entity_b}_id, {entity_c}_id)，防止重复关联

### 3.3 {实体C}自引用关系（树形结构）

```
                    ┌─────────────────┐
                    │ {table_prefix}  │
                    │  _{entity_c}    │
                    │   (顶级节点)     │
                    │  parent_id = 0  │
                    └────────┬────────┘
                             │
            ┌────────────────┼────────────────┐
            │                │                │
            ▼                ▼                ▼
    ┌───────────────┐ ┌───────────────┐ ┌───────────────┐
    │ {table_prefix}│ │ {table_prefix}│ │ {table_prefix}│
    │  _{entity_c}  │ │  _{entity_c}  │ │  _{entity_c}  │
    │   (子节点1)    │ │   (子节点2)    │ │   (子节点3)    │
    └───────────────┘ └───────────────┘ └───────────────┘
```

**关系说明**:
- {实体C}表支持自引用，实现树形结构
- parent_id 字段指向父节点的 id
- parent_id = 0 表示顶级节点
- 支持多级菜单和层级关系

---

## 4. 关系矩阵

| 实体A | 关系 | 实体B | 关系类型 | 基数 | 外键 |
|-------|------|-------|----------|------|------|
| {table_prefix}_{entity_a} | 拥有 | {table_prefix}_{entity_a}_{entity_b} | 一对多 | 1:N | - |
| {table_prefix}_{entity_b} | 分配给 | {table_prefix}_{entity_a}_{entity_b} | 一对多 | 1:N | - |
| {table_prefix}_{entity_a}_{entity_b} | 关联 | {table_prefix}_{entity_a} | 多对一 | N:1 | {entity_a}_id |
| {table_prefix}_{entity_a}_{entity_b} | 关联 | {table_prefix}_{entity_b} | 多对一 | N:1 | {entity_b}_id |
| {table_prefix}_{entity_b} | 拥有 | {table_prefix}_{entity_b}_{entity_c} | 一对多 | 1:N | - |
| {table_prefix}_{entity_c} | 分配给 | {table_prefix}_{entity_b}_{entity_c} | 一对多 | 1:N | - |
| {table_prefix}_{entity_b}_{entity_c} | 关联 | {table_prefix}_{entity_b} | 多对一 | N:1 | {entity_b}_id |
| {table_prefix}_{entity_b}_{entity_c} | 关联 | {table_prefix}_{entity_c} | 多对一 | N:1 | {entity_c}_id |
| {table_prefix}_{entity_c} | 父子 | {table_prefix}_{entity_c} | 自引用 | 1:N | parent_id |

---

## 5. 数据流示意图

### 5.1 {业务场景1}数据流

```
┌─────────┐     ┌─────────────┐     ┌─────────────────────────┐
│  {实体A} │────►│  {业务操作1} │────►│   获取{实体A}的{实体B}   │
│({Entity})│     │  ({Action})  │     │ ({table_prefix}_{entity_a}_{entity_b}) │
└─────────┘     └─────────────┘     └────────┬────────────────┘
                                             │
                                             ▼
┌─────────┐     ┌─────────────┐     ┌─────────────────────────┐
│  结果    │◄────│  {业务操作2} │◄────│   获取{实体B}的{实体C}   │
│(Result) │     │({Action2})  │     │({table_prefix}_{entity_b}_{entity_c})  │
└─────────┘     └─────────────┘     └─────────────────────────┘
                                             ▲
                                             │
                                    ┌────────┴────────┐
                                    │ {table_prefix}  │
                                    │  _{entity_c}    │
                                    │   ({实体C}定义)  │
                                    └─────────────────┘
```

### 5.2 {业务场景2}数据流

```
┌─────────────┐     ┌─────────────────┐     ┌─────────────┐
│   管理员     │────►│   创建{实体B}    │────►│ {table_prefix}│
│  (Admin)    │     │ (Create {Entity})│     │  _{entity_b}  │
└─────────────┘     └─────────────────┘     └──────┬──────┘
                                                   │
┌─────────────┐     ┌─────────────────┐            │
│   管理员     │────►│   分配{实体C}    │◄───────────┘
│  (Admin)    │     │ (Assign {Entity})│
└─────────────┘     └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────────────┐
                    │ {table_prefix}          │
                    │  _{entity_b}_{entity_c} │
                    │   ({实体B}与{实体C}关联)  │
                    └─────────────────────────┘
```

---

## 6. 设计说明

### 6.1 {架构模式}模型特点

1. **{实体A}-{实体B}分离**: {实体A}不直接与{实体C}关联，通过{实体B}间接获得{实体C}
2. **{实体B}继承**: 预留扩展点，后续可支持{实体B}继承关系
3. **{实体C}粒度**: 支持不同类型{实体C}，如菜单{实体C}和操作{实体C}
4. **树形{实体C}**: {实体C}支持层级结构，便于菜单展示

### 6.2 关联表设计

1. **无业务字段**: 关联表仅存储关联关系，不包含业务数据
2. **联合唯一**: 使用联合唯一索引防止重复关联
3. **创建审计**: 保留 created_by 和 created_at 字段，便于审计追溯

### 6.3 扩展性考虑

1. **{实体B}组**: 可新增 {table_prefix}_{entity_b}_group 表支持{实体B}分组
2. **数据{实体C}**: 可扩展支持行级、列级数据{实体C}
3. **组织架构**: 可关联部门表实现数据范围控制

---

## 7. 实体属性详细说明

### 7.1 {实体A} ({table_prefix}_{entity_a})

| 属性名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK | 主键，自增 |
| {code_field} | VARCHAR(50) | UK, NOT NULL | {编码说明}，全局唯一 |
| {name_field} | VARCHAR(100) | NOT NULL | {名称说明} |
| status | TINYINT | DEFAULT 1 | 状态：0-禁用，1-启用 |
| created_by | VARCHAR(50) | NULL | 创建人 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_by | VARCHAR(50) | NULL | 更新人 |
| updated_at | DATETIME | ON UPDATE CURRENT_TIMESTAMP | 更新时间 |
| deleted | TINYINT | DEFAULT 0 | 逻辑删除标记 |

### 7.2 {实体B} ({table_prefix}_{entity_b})

| 属性名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK | 主键，自增 |
| {code_field} | VARCHAR(50) | UK, NOT NULL | {编码说明}，全局唯一 |
| {name_field} | VARCHAR(100) | NOT NULL | {名称说明} |
| description | VARCHAR(255) | NULL | {描述说明} |
| status | TINYINT | DEFAULT 1 | 状态：0-禁用，1-启用 |
| created_by | VARCHAR(50) | NULL | 创建人 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_by | VARCHAR(50) | NULL | 更新人 |
| updated_at | DATETIME | ON UPDATE CURRENT_TIMESTAMP | 更新时间 |
| deleted | TINYINT | DEFAULT 0 | 逻辑删除标记 |

### 7.3 {实体C} ({table_prefix}_{entity_c})

| 属性名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK | 主键，自增 |
| parent_id | BIGINT | FK, DEFAULT 0 | 父节点ID，0表示顶级 |
| {code_field} | VARCHAR(100) | UK, NOT NULL | {编码说明}，全局唯一 |
| {name_field} | VARCHAR(100) | NOT NULL | {名称说明} |
| {type_field} | TINYINT | NOT NULL | {类型说明} |
| path | VARCHAR(255) | NULL | 路径/路由 |
| icon | VARCHAR(100) | NULL | 图标 |
| sort_order | INT | DEFAULT 0 | 排序号 |
| description | VARCHAR(255) | NULL | {描述说明} |
| status | TINYINT | DEFAULT 1 | 状态：0-禁用，1-启用 |
| created_by | VARCHAR(50) | NULL | 创建人 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_by | VARCHAR(50) | NULL | 更新人 |
| updated_at | DATETIME | ON UPDATE CURRENT_TIMESTAMP | 更新时间 |
| deleted | TINYINT | DEFAULT 0 | 逻辑删除标记 |

### 7.4 {实体A}与{实体B}关联 ({table_prefix}_{entity_a}_{entity_b})

| 属性名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK | 主键，自增 |
| {entity_a}_id | BIGINT | FK, NOT NULL | {实体A}ID |
| {entity_b}_id | BIGINT | FK, NOT NULL | {实体B}ID |
| created_by | VARCHAR(50) | NULL | 创建人 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

### 7.5 {实体B}与{实体C}关联 ({table_prefix}_{entity_b}_{entity_c})

| 属性名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK | 主键，自增 |
| {entity_b}_id | BIGINT | FK, NOT NULL | {实体B}ID |
| {entity_c}_id | BIGINT | FK, NOT NULL | {实体C}ID |
| created_by | VARCHAR(50) | NULL | 创建人 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

---

**文档结束**

