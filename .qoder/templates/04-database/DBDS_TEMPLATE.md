# 数据库设计说明书

## {项目名称}

**版本**: {版本号}  
**日期**: {日期}  
**作者**: 数据库架构师  
**状态**: 正式版本

---

> ## 模板使用说明
> 
> 本模板用于创建数据库设计说明书（Database Design Specification），请按以下步骤使用：
> 
> 1. 替换占位符：`{项目名称}`、`{版本号}`、`{日期}`、`{模块名}`、`{entity_name}` 等
> 2. 根据实际业务需求填写数据库选型、表结构设计等内容
> 3. 保留标准审计字段：id, created_at, updated_at, created_by, updated_by, deleted
> 4. 遵循公司命名规范：表名使用小写下划线，前缀如 `sys_`/`biz_`/`log_`

---

## 文档变更历史

| 版本 | 日期 | 作者 | 变更描述 |
|------|------|------|----------|
| {版本号} | {日期} | 数据库架构师 | 初始版本，包含完整数据库设计 |

---

## 目录

1. [数据库选型](#第1章-数据库选型)
2. [ER 图设计](#第2章-er-图设计)
3. [表结构设计](#第3章-表结构设计)
4. [数据字典](#第4章-数据字典)
5. [索引策略](#第5章-索引策略)
6. [性能优化策略](#第6章-性能优化策略)
7. [数据迁移方案](#第7章-数据迁移方案)
8. [数据备份策略](#第8章-数据备份策略)

---

## 第1章 数据库选型

### 1.1 数据库类型选择

**选择数据库**: {数据库类型，如 MySQL 8.0 / PostgreSQL 14 / Oracle 19c}

### 1.2 版本选择

**版本**: {具体版本号，如 MySQL 8.0.36+ (LTS版本)}

### 1.3 选型理由

| 评估维度 | {数据库类型} | 评估结果 |
|----------|--------------|----------|
| 性能 | {性能特点} | ✅ 优秀/良好/一般 |
| 功能 | {功能特点} | ✅ 丰富/基本 |
| 安全性 | {安全特性} | ✅ 高/中 |
| 社区支持 | {社区活跃度} | ✅ 好/一般 |
| 团队熟悉度 | {团队经验} | ✅ 高/中/低 |
| 生态集成 | {框架支持} | ✅ 好/一般 |

### 1.4 数据库配置建议

```ini
# my.cnf 配置建议（以MySQL为例）
[mysqld]
# 基础配置
character-set-server=utf8mb4
collaction-server=utf8mb4_unicode_ci
default-storage-engine=InnoDB

# InnoDB 配置
innodb_buffer_pool_size=1G
innodb_log_file_size=256M
innodb_flush_log_at_trx_commit=2
innodb_flush_method=O_DIRECT

# 连接配置
max_connections=500
wait_timeout=600
interactive_timeout=600

# 日志配置
slow_query_log=ON
slow_query_log_file=/var/log/mysql/slow.log
long_query_time=1

# 时区配置
default-time-zone='+08:00'
```

---

## 第2章 ER 图设计

### 2.1 概念 ER 图

```
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│    {实体A}       │       │   {关联表AB}     │       │    {实体B}       │
│  ({table_a})    │◄─────►│  ({rel_table})  │◄─────►│  ({table_b})    │
└─────────────────┘       └─────────────────┘       └─────────────────┘
                                                              │
                                                              │
                                                              ▼
                                                    ┌─────────────────┐
                                                    │    {实体C}       │
                                                    │  ({table_c})    │
                                                    └─────────────────┘
```

### 2.2 逻辑 ER 图

```mermaid
erDiagram
    {ENTITY_A} ||--o{ {ENTITY_REL} : has
    {ENTITY_B} ||--o{ {ENTITY_REL} : has
    {ENTITY_C} ||--o{ {ENTITY_C} : parent
    
    {ENTITY_A} {
        bigint id PK
        varchar code UK
        varchar name
        tinyint status
        datetime created_at
        datetime updated_at
        varchar created_by
        varchar updated_by
        tinyint deleted
    }
    
    {ENTITY_B} {
        bigint id PK
        varchar code UK
        varchar name
        tinyint status
        datetime created_at
        datetime updated_at
        varchar created_by
        varchar updated_by
        tinyint deleted
    }
    
    {ENTITY_C} {
        bigint id PK
        bigint parent_id FK
        varchar code UK
        varchar name
        tinyint type
        datetime created_at
        datetime updated_at
        tinyint deleted
    }
    
    {ENTITY_REL} {
        bigint id PK
        bigint entity_a_id FK
        bigint entity_b_id FK
        datetime created_at
    }
```

### 2.3 实体关系说明

| 实体A | 关系 | 实体B | 关系类型 | 说明 |
|-------|------|-------|----------|------|
| {table_a} | 1:N | {rel_table} | 一对多 | {关系说明} |
| {table_b} | 1:N | {rel_table} | 一对多 | {关系说明} |
| {table_c} | 1:N | {table_c} | 自引用 | {树形结构说明} |

---

## 第3章 表结构设计

### 3.1 表清单

| 序号 | 表名 | 中文名 | 说明 | 预估数据量 |
|------|------|--------|------|------------|
| 1 | {table_prefix}_{entity_name} | {中文名} | {说明} | 初始: {数量}, 年增长: {数量} |
| 2 | {table_prefix}_{entity_name} | {中文名} | {说明} | 初始: {数量}, 年增长: {数量} |
| 3 | {table_prefix}_{entity_name} | {中文名} | {说明} | 初始: {数量}, 年增长: {数量} |

### 3.2 表结构详细设计

#### 3.2.1 {table_prefix}_{entity_name}（{中文名}）

| 字段名 | 数据类型 | 长度 | 必填 | 默认值 | 说明 |
|--------|----------|------|------|--------|------|
| id | BIGINT | 20 | 是 | AUTO_INCREMENT | 主键，唯一标识 |
| {code_field} | VARCHAR | 50 | 是 | - | {编码说明}，全局唯一 |
| {name_field} | VARCHAR | 100 | 是 | - | {名称说明} |
| {status_field} | TINYINT | 1 | 是 | 1 | 状态：0-禁用，1-启用 |
| created_by | VARCHAR | 50 | 否 | NULL | 创建人 |
| created_at | DATETIME | - | 是 | CURRENT_TIMESTAMP | 创建时间 |
| updated_by | VARCHAR | 50 | 否 | NULL | 更新人 |
| updated_at | DATETIME | - | 是 | CURRENT_TIMESTAMP ON UPDATE | 更新时间 |
| deleted | TINYINT | 1 | 是 | 0 | 逻辑删除标记：0-未删除，1-已删除 |

**约束说明**:
- 主键: PRIMARY KEY (id)
- 唯一索引: UK_{code_field} ({code_field})
- 普通索引: IDX_{status_field} ({status_field})
- 普通索引: IDX_deleted (deleted)

#### 3.2.2 {table_prefix}_{entity_name}（{中文名}）

| 字段名 | 数据类型 | 长度 | 必填 | 默认值 | 说明 |
|--------|----------|------|------|--------|------|
| id | BIGINT | 20 | 是 | AUTO_INCREMENT | 主键 |
| parent_id | BIGINT | 20 | 否 | 0 | 父节点ID，0表示顶级 |
| {code_field} | VARCHAR | 100 | 是 | - | {编码说明} |
| {name_field} | VARCHAR | 100 | 是 | - | {名称说明} |
| {type_field} | TINYINT | 1 | 是 | - | {类型说明} |
| sort_order | INT | 11 | 是 | 0 | 排序号 |
| created_by | VARCHAR | 50 | 否 | NULL | 创建人 |
| created_at | DATETIME | - | 是 | CURRENT_TIMESTAMP | 创建时间 |
| updated_by | VARCHAR | 50 | 否 | NULL | 更新人 |
| updated_at | DATETIME | - | 是 | CURRENT_TIMESTAMP ON UPDATE | 更新时间 |
| deleted | TINYINT | 1 | 是 | 0 | 逻辑删除标记 |

**约束说明**:
- 主键: PRIMARY KEY (id)
- 唯一索引: UK_{code_field} ({code_field})
- 普通索引: IDX_parent_id (parent_id)
- 普通索引: IDX_{type_field} ({type_field})
- 普通索引: IDX_deleted (deleted)

#### 3.2.3 {table_prefix}_{entity_a}_{entity_b}（{关联表中文名}）

| 字段名 | 数据类型 | 长度 | 必填 | 默认值 | 说明 |
|--------|----------|------|------|--------|------|
| id | BIGINT | 20 | 是 | AUTO_INCREMENT | 主键 |
| {entity_a}_id | BIGINT | 20 | 是 | - | {实体A}ID，外键 |
| {entity_b}_id | BIGINT | 20 | 是 | - | {实体B}ID，外键 |
| created_by | VARCHAR | 50 | 否 | NULL | 创建人 |
| created_at | DATETIME | - | 是 | CURRENT_TIMESTAMP | 创建时间 |

**约束说明**:
- 主键: PRIMARY KEY (id)
- 唯一索引: UK_{entity_a}_{entity_b} ({entity_a}_id, {entity_b}_id)
- 外键: FK_{entity_a}_id -> {table_prefix}_{entity_a}(id)
- 外键: FK_{entity_b}_id -> {table_prefix}_{entity_b}(id)
- 普通索引: IDX_{entity_a}_id ({entity_a}_id)
- 普通索引: IDX_{entity_b}_id ({entity_b}_id)

### 3.3 范式符合度分析

| 表名 | 第一范式 | 第二范式 | 第三范式 | 说明 |
|------|----------|----------|----------|------|
| {table_prefix}_{entity_name} | ✅ | ✅ | ✅ | {说明} |
| {table_prefix}_{entity_name} | ✅ | ✅ | ✅ | {说明} |
| {table_prefix}_{entity_a}_{entity_b} | ✅ | ✅ | ✅ | 仅包含关联字段和创建信息 |

**设计说明**:
- 所有表均符合第三范式，消除数据冗余
- 关联表仅存储关联关系，不包含业务数据
- 使用逻辑删除（deleted字段）代替物理删除，保留数据历史

---

## 第4章 数据字典

### 4.1 枚举值定义

#### 4.1.1 {状态字段}（{status_field}）

| 值 | 含义 | 说明 |
|----|------|------|
| 0 | 禁用 | {禁用说明} |
| 1 | 启用 | {启用说明} |

#### 4.1.2 {类型字段}（{type_field}）

| 值 | 含义 | 说明 |
|----|------|------|
| 1 | {类型1} | {说明} |
| 2 | {类型2} | {说明} |

#### 4.1.3 逻辑删除标记（deleted）

| 值 | 含义 | 说明 |
|----|------|------|
| 0 | 未删除 | 正常数据 |
| 1 | 已删除 | 逻辑删除，数据保留但不可见 |

### 4.2 字段长度设计依据

| 字段 | 长度 | 设计依据 |
|------|------|----------|
| {code_field} | 50 | {设计依据} |
| {name_field} | 100 | {设计依据} |
| password | 100 | BCrypt加密后密码长度约60字符，预留余量 |
| email | 100 | 标准邮箱地址长度 |
| phone | 20 | 支持国际手机号格式 |
| description | 255 | 描述信息 |

---

## 第5章 索引策略

### 5.1 索引设计原则

1. **主键索引**: 所有表使用 BIGINT 自增主键
2. **唯一索引**: 业务唯一字段（编码、邮箱等）
3. **外键索引**: 关联字段建立索引，加速 JOIN 查询
4. **查询索引**: 常用查询条件字段建立索引
5. **组合索引**: 多条件查询使用组合索引

### 5.2 索引清单

#### 5.2.1 {table_prefix}_{entity_name} 索引

| 索引名 | 类型 | 字段 | 说明 |
|--------|------|------|------|
| PRIMARY | 主键 | id | 主键索引 |
| uk_{code_field} | 唯一 | {code_field} | {编码}唯一 |
| idx_{status_field} | 普通 | {status_field} | 状态查询 |
| idx_deleted | 普通 | deleted | 逻辑删除过滤 |

#### 5.2.2 {table_prefix}_{entity_name} 索引

| 索引名 | 类型 | 字段 | 说明 |
|--------|------|------|------|
| PRIMARY | 主键 | id | 主键索引 |
| uk_{code_field} | 唯一 | {code_field} | {编码}唯一 |
| idx_parent_id | 普通 | parent_id | 父节点查询（树形结构） |
| idx_{type_field} | 普通 | {type_field} | {类型}查询 |
| idx_deleted | 普通 | deleted | 逻辑删除过滤 |

#### 5.2.3 {table_prefix}_{entity_a}_{entity_b} 索引

| 索引名 | 类型 | 字段 | 说明 |
|--------|------|------|------|
| PRIMARY | 主键 | id | 主键索引 |
| uk_{entity_a}_{entity_b} | 唯一 | ({entity_a}_id, {entity_b}_id) | 联合唯一 |
| idx_{entity_a}_id | 普通 | {entity_a}_id | {实体A}ID查询 |
| idx_{entity_b}_id | 普通 | {entity_b}_id | {实体B}ID查询 |

### 5.3 索引优化建议

#### 5.3.1 查询优化

```sql
-- {查询场景说明}（使用 {索引名}）
SELECT * FROM {table_prefix}_{entity_name} 
WHERE {condition} AND deleted = 0;

-- {关联查询场景}
SELECT b.* FROM {table_prefix}_{entity_b} b
INNER JOIN {table_prefix}_{entity_a}_{entity_b} ab ON b.id = ab.{entity_b}_id
WHERE ab.{entity_a}_id = ? AND b.deleted = 0;
```

#### 5.3.2 索引使用监控

```sql
-- 查看索引使用情况
SELECT 
    table_name,
    index_name,
    rows_selected,
    rows_inserted,
    rows_deleted
FROM performance_schema.table_io_waits_summary_by_index_usage
WHERE index_name IS NOT NULL
ORDER BY rows_selected DESC;

-- 查看未使用的索引
SELECT 
    object_schema,
    object_name,
    index_name
FROM performance_schema.table_io_waits_summary_by_index_usage
WHERE index_name IS NOT NULL
  AND count_star = 0
  AND object_schema NOT IN ('mysql', 'performance_schema');
```

---

## 第6章 性能优化策略

### 6.1 索引优化

#### 6.1.1 索引覆盖策略

```sql
-- {查询场景}优化（覆盖索引）
-- 原查询
SELECT id, {code_field}, {name_field}, {status_field} 
FROM {table_prefix}_{entity_name} 
WHERE {status_field} = 1 AND deleted = 0 
ORDER BY created_at DESC LIMIT 20;

-- 优化：创建覆盖索引
CREATE INDEX idx_{status_field}_deleted_created 
ON {table_prefix}_{entity_name}({status_field}, deleted, created_at);
```

#### 6.1.2 避免索引失效

```sql
-- 避免在索引字段上使用函数
-- 不推荐
SELECT * FROM {table_prefix}_{entity_name} WHERE DATE(created_at) = '{日期}';

-- 推荐
SELECT * FROM {table_prefix}_{entity_name} 
WHERE created_at >= '{日期} 00:00:00' 
  AND created_at < '{次日日期} 00:00:00';

-- 避免隐式类型转换
-- 不推荐（字段是字符串类型）
SELECT * FROM {table_prefix}_{entity_name} WHERE {string_field} = 123;

-- 推荐
SELECT * FROM {table_prefix}_{entity_name} WHERE {string_field} = '123';
```

### 6.2 查询优化

#### 6.2.1 分页查询优化

```sql
-- 深分页优化
-- 传统分页（大数据量时性能差）
SELECT * FROM {table_prefix}_{entity_name} 
WHERE deleted = 0 ORDER BY id LIMIT 100000, 20;

-- 优化方案：使用覆盖索引 + 子查询
SELECT t.* FROM {table_prefix}_{entity_name} t
INNER JOIN (
    SELECT id FROM {table_prefix}_{entity_name} 
    WHERE deleted = 0 
    ORDER BY id 
    LIMIT 100000, 20
) tmp ON t.id = tmp.id;
```

#### 6.2.2 关联查询优化

```sql
-- {关联查询场景}（优化版）
SELECT DISTINCT c.{code_field}, c.{name_field}, c.{type_field}
FROM {table_prefix}_{entity_c} c
INNER JOIN {table_prefix}_{entity_b}_{entity_c} bc ON c.id = bc.{entity_c}_id
INNER JOIN {table_prefix}_{entity_a}_{entity_b} ab ON bc.{entity_b}_id = ab.{entity_b}_id
WHERE ab.{entity_a}_id = ?
  AND c.{status_field} = 1
  AND c.deleted = 0;
```

### 6.3 分区策略

#### 6.3.1 分区适用场景

当前数据量较小（预计 < 10万），暂不需要分区。当数据量增长时考虑以下分区策略：

```sql
-- 按时间范围分区（适用于日志表、审计表）
CREATE TABLE {table_prefix}_audit_log (
    id BIGINT AUTO_INCREMENT,
    {entity_a}_id BIGINT,
    operation VARCHAR(100),
    created_at DATETIME,
    PRIMARY KEY (id, created_at)
) PARTITION BY RANGE (YEAR(created_at)) (
    PARTITION p{年} VALUES LESS THAN ({次年}),
    PARTITION p_future VALUES LESS THAN MAXVALUE
);
```

### 6.4 读写分离策略

#### 6.4.1 读写分离架构

```
┌─────────────────────────────────────────┐
│         {项目名称} Application          │
│         (动态数据源路由)                  │
└──────────────────┬──────────────────────┘
                   │
       ┌───────────┴───────────┐
       ▼                       ▼
┌───────────────┐       ┌───────────────┐
│  MySQL Master │       │  MySQL Slave  │
│   (写操作)     │◄──────│   (读操作)     │
│               │  复制  │               │
└───────────────┘       └───────────────┘
```

#### 6.4.2 读写分离规则

| 操作类型 | 数据源 | 说明 |
|----------|--------|------|
| SELECT | Slave | 读操作走从库 |
| INSERT | Master | 写操作走主库 |
| UPDATE | Master | 更新操作走主库 |
| DELETE | Master | 删除操作走主库 |

### 6.5 缓存策略

#### 6.5.1 缓存架构

```
┌─────────────────────────────────────────┐
│         {项目名称} Application          │
└──────────────────┬──────────────────────┘
                   │
       ┌───────────┴───────────┐
       ▼                       ▼
┌───────────────┐       ┌───────────────┐
│  Caffeine     │       │    Redis      │
│  (本地缓存)    │       │  (分布式缓存)  │
│  - 热数据      │       │  - 会话缓存    │
│  - 配置缓存    │       │  - 权限缓存    │
└───────────────┘       └───────────────┘
```

#### 6.5.2 缓存数据设计

```
# {缓存场景}缓存
Key: {prefix}:{identifier}
Value: {value_format}
TTL: {过期时间}
更新时机：{更新触发条件}
```

---

## 第7章 数据迁移方案

### 7.1 迁移策略

#### 7.1.1 迁移方式

| 迁移类型 | 适用场景 | 方案 |
|----------|----------|------|
| 全量迁移 | 系统初始化 | 执行完整DDL脚本 |
| 增量迁移 | 版本升级 | 执行Flyway/Liquibase脚本 |
| 数据导入 | 历史数据 | 使用LOAD DATA或程序导入 |

#### 7.1.2 版本管理

使用 Flyway 进行数据库版本管理：

```
db/migration/
├── V1.0__create_{module}_tables.sql    # 初始建表
├── V1.1__add_{entity}_index.sql        # 新增索引
├── V1.2__add_{feature}_table.sql       # 新增表
└── R__refresh_views.sql                # 可重复执行的视图脚本
```

### 7.2 迁移脚本

#### 7.2.1 初始化脚本

详见：`V1.0__create_{module}_tables.sql`

#### 7.2.2 数据导入脚本

```sql
-- 批量导入数据（从CSV文件）
LOAD DATA INFILE '/path/to/data.csv'
INTO TABLE {table_prefix}_{entity_name}
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
({field1}, {field2}, {field3});
```

### 7.3 回滚方案

#### 7.3.1 回滚条件

- 迁移脚本执行失败
- 数据验证不通过
- 业务测试发现严重问题

#### 7.3.2 回滚步骤

```sql
-- 1. 备份当前数据（迁移前已自动备份）
-- 2. 恢复备份数据
-- 3. 清理迁移记录
DELETE FROM flyway_schema_history WHERE version = '1.1';

-- 4. 验证数据一致性
SELECT COUNT(*) FROM {table_prefix}_{entity_name};
```

### 7.4 迁移验证

#### 7.4.1 数据完整性验证

```sql
-- 验证表结构
SELECT table_name, column_name, data_type, is_nullable
FROM information_schema.columns
WHERE table_schema = '{database_name}'
ORDER BY table_name, ordinal_position;

-- 验证索引
SELECT table_name, index_name, column_name
FROM information_schema.statistics
WHERE table_schema = '{database_name}'
ORDER BY table_name, index_name;
```

#### 7.4.2 数据准确性验证

```sql
-- 验证关联关系
SELECT 
    '孤立的{关联A}关联' as check_item,
    COUNT(*) as count
FROM {table_prefix}_{entity_a}_{entity_b} ab
LEFT JOIN {table_prefix}_{entity_a} a ON ab.{entity_a}_id = a.id
WHERE a.id IS NULL;
```

---

## 第8章 数据备份策略

### 8.1 备份周期

| 备份类型 | 频率 | 保留时间 | 存储位置 |
|----------|------|----------|----------|
| 全量备份 | 每日 02:00 | 30天 | 本地 + 异地 |
| 增量备份 | 每小时 | 7天 | 本地 |
| 事务日志 | 实时 | 24小时 | 本地 |

### 8.2 备份方式

#### 8.2.1 物理备份（推荐）

```bash
# 使用 Percona XtraBackup 进行热备份
# 全量备份
xtrabackup --backup --target-dir=/backup/full/$(date +%Y%m%d)

# 增量备份
xtrabackup --backup --target-dir=/backup/inc/$(date +%Y%m%d_%H) \
  --incremental-basedir=/backup/full/$(date +%Y%m%d)
```

#### 8.2.2 逻辑备份

```bash
# 使用 mysqldump 进行逻辑备份
mysqldump -u root -p --single-transaction \
  --routines --triggers \
  {database_name} > /backup/{database_name}_$(date +%Y%m%d).sql
```

### 8.3 恢复方案

#### 8.3.1 全量恢复

```bash
# 1. 停止应用
# 2. 恢复数据
xtrabackup --prepare --target-dir=/backup/full/{日期}
xtrabackup --copy-back --target-dir=/backup/full/{日期}

# 3. 修改权限
chown -R mysql:mysql /var/lib/mysql

# 4. 启动 MySQL
systemctl start mysqld
```

#### 8.3.2 时间点恢复

```bash
# 恢复到指定时间点
mysqlbinlog --start-datetime="{开始时间}" \
  --stop-datetime="{结束时间}" \
  /var/lib/mysql/binlog.000001 | mysql -u root -p
```

### 8.4 备份监控

#### 8.4.1 监控指标

| 指标 | 告警阈值 | 说明 |
|------|----------|------|
| 备份成功率 | < 100% | 备份失败告警 |
| 备份耗时 | > 30分钟 | 备份时间过长 |
| 备份大小 | 增长 > 50%/天 | 异常增长告警 |
| 备份存储使用率 | > 80% | 存储空间不足 |

---

## 附录

### 附录A：数据库设计规范

#### A.1 命名规范

| 对象类型 | 命名规则 | 示例 |
|----------|----------|------|
| 数据库 | 小写字母，下划线分隔 | {database_name} |
| 表 | 小写字母，下划线分隔，{前缀}_前缀 | {table_prefix}_{entity_name} |
| 字段 | 小写字母，下划线分隔 | {field_name} |
| 索引 | 前缀_字段名 | uk_{field}, idx_{field} |
| 外键 | fk_表名_字段名 | fk_{entity}_{field} |

#### A.2 字段类型规范

| 数据类型 | 使用场景 | 说明 |
|----------|----------|------|
| BIGINT | 主键、外键、大整数 | 自增主键 |
| INT | 普通整数、状态码 | 排序号、计数 |
| TINYINT | 布尔值、小范围枚举 | 状态、类型 |
| VARCHAR | 可变长度字符串 | 编码、名称 |
| DATETIME | 时间戳 | 创建时间、更新时间 |
| TEXT | 大文本 | 描述、备注 |
| DECIMAL | 金额 | 精确计算 |

#### A.3 必备字段

所有业务表必须包含以下字段：

| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | BIGINT | 主键 |
| created_at | DATETIME | 创建时间 |
| updated_at | DATETIME | 更新时间 |
| created_by | VARCHAR(50) | 创建人 |
| updated_by | VARCHAR(50) | 更新人 |
| deleted | TINYINT | 逻辑删除标记 |

---

**文档结束**
