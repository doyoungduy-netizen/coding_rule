# 数据治理规范

## {项目名称}

**版本**: {版本号}  
**日期**: {日期}  
**作者**: 数据库架构师  
**状态**: 正式版本

---

> ## 模板使用说明
> 
> 本模板用于创建数据治理规范文档（Data Governance Specification），请按以下步骤使用：
> 
> 1. 替换占位符：`{项目名称}`、`{版本号}`、`{日期}`、`{database_name}` 等
> 2. 根据实际业务需求调整备份策略、归档策略、清理策略
> 3. 根据合规要求调整数据保留期限
> 4. 确保数据安全策略符合公司安全规范

---

## 文档变更历史

| 版本 | 日期 | 作者 | 变更描述 |
|------|------|------|----------|
| {版本号} | {日期} | 数据库架构师 | 初始版本，包含完整数据治理规范 |

---

## 目录

1. [数据备份策略](#第1章-数据备份策略)
2. [数据归档策略](#第2章-数据归档策略)
3. [数据清理策略](#第3章-数据清理策略)
4. [数据安全策略](#第4章-数据安全策略)
5. [数据质量监控](#第5章-数据质量监控)
6. [数据生命周期管理](#第6章-数据生命周期管理)

---

## 第1章 数据备份策略

### 1.1 备份目标

确保 {项目名称} 的数据安全，支持在数据丢失、损坏或灾难情况下快速恢复，保障业务连续性。

### 1.2 备份原则

| 原则 | 说明 |
|------|------|
| **完整性** | 备份数据必须完整，包含所有业务数据 |
| **一致性** | 备份数据必须保持业务一致性 |
| **可恢复性** | 备份必须可验证、可恢复 |
| **安全性** | 备份数据必须加密存储，防止泄露 |
| **异地存储** | 重要备份必须异地存储 |

### 1.3 备份类型与周期

| 备份类型 | 频率 | 保留时间 | 存储位置 | 说明 |
|----------|------|----------|----------|------|
| **全量备份** | 每日 02:00 | 30天 | 本地 + 异地 | 完整数据库备份 |
| **增量备份** | 每小时 | 7天 | 本地 | 基于binlog的增量 |
| **事务日志** | 实时 | 24小时 | 本地 | binlog实时归档 |
| **逻辑备份** | 每周日 03:00 | 90天 | 异地 | SQL格式备份 |

### 1.4 备份方式

#### 1.4.1 物理备份（主方案）

使用 Percona XtraBackup 进行热备份，不影响业务运行。

```bash
#!/bin/bash
# 全量备份脚本 - full_backup.sh

BACKUP_DIR="/backup/mysql/full"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_PATH="$BACKUP_DIR/$DATE"
LOG_FILE="$BACKUP_DIR/backup_$DATE.log"

# 创建备份目录
mkdir -p $BACKUP_PATH

# 执行全量备份
xtrabackup --backup \
    --target-dir=$BACKUP_PATH \
    --user=backup \
    --password='backup_password' \
    --socket=/var/lib/mysql/mysql.sock \
    --parallel=4 \
    --compress \
    2>> $LOG_FILE

# 检查备份结果
if [ $? -eq 0 ]; then
    echo "[$(date)] 备份成功: $BACKUP_PATH" >> $LOG_FILE
    # 计算备份大小
    du -sh $BACKUP_PATH >> $LOG_FILE
else
    echo "[$(date)] 备份失败" >> $LOG_FILE
    # 发送告警
    curl -X POST "https://alert.company.com/webhook" \
        -H "Content-Type: application/json" \
        -d '{"level":"error","message":"MySQL备份失败"}'
fi

# 清理过期备份（保留30天）
find $BACKUP_DIR -type d -mtime +30 -exec rm -rf {} \; 2>/dev/null
```

#### 1.4.2 增量备份

```bash
#!/bin/bash
# 增量备份脚本 - inc_backup.sh

BACKUP_DIR="/backup/mysql/inc"
FULL_BACKUP_DIR="/backup/mysql/full"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_PATH="$BACKUP_DIR/$DATE"

# 获取最新的全量备份
LATEST_FULL=$(ls -td $FULL_BACKUP_DIR/*/ | head -1)

# 执行增量备份
xtrabackup --backup \
    --target-dir=$BACKUP_PATH \
    --incremental-basedir=$LATEST_FULL \
    --user=backup \
    --password='backup_password' \
    --socket=/var/lib/mysql/mysql.sock

# 清理过期增量备份
find $BACKUP_DIR -type d -mtime +7 -exec rm -rf {} \; 2>/dev/null
```

#### 1.4.3 逻辑备份

```bash
#!/bin/bash
# 逻辑备份脚本 - logical_backup.sh

BACKUP_DIR="/backup/mysql/logical"
DATE=$(date +%Y%m%d)
DB_NAME="{database_name}"

# 执行逻辑备份
mysqldump -u root -p'password' \
    --single-transaction \
    --routines \
    --triggers \
    --events \
    --master-data=2 \
    --databases $DB_NAME \
    | gzip > $BACKUP_DIR/${DB_NAME}_${DATE}.sql.gz

# 上传到异地存储
aws s3 cp $BACKUP_DIR/${DB_NAME}_${DATE}.sql.gz s3://backup-bucket/mysql/

# 清理本地过期备份
find $BACKUP_DIR -name "*.sql.gz" -mtime +7 -delete
```

### 1.5 备份验证

#### 1.5.1 自动验证

```bash
#!/bin/bash
# 备份验证脚本 - verify_backup.sh

BACKUP_PATH=$1

# 1. 验证备份完整性
xtrabackup --prepare --target-dir=$BACKUP_PATH --export 2>&1 | grep -q "completed OK"
if [ $? -ne 0 ]; then
    echo "备份完整性验证失败"
    exit 1
fi

# 2. 验证可恢复性（启动临时实例）
docker run -d --name mysql-verify \
    -v $BACKUP_PATH:/var/lib/mysql \
    mysql:8.0 \
    --skip-grant-tables

# 等待MySQL启动
sleep 10

# 检查数据
TABLE_COUNT=$(docker exec mysql-verify mysql -e "USE {database_name}; SHOW TABLES;" | wc -l)
if [ $TABLE_COUNT -lt {最小表数} ]; then
    echo "数据表数量异常: $TABLE_COUNT"
    docker rm -f mysql-verify
    exit 1
fi

# 清理临时实例
docker rm -f mysql-verify

echo "备份验证通过"
```

#### 1.5.2 定期恢复演练

| 演练类型 | 频率 | 负责人 | 目标 |
|----------|------|--------|------|
| 备份恢复测试 | 每月 | DBA | 验证备份可用性 |
| 灾难恢复演练 | 每季度 | 运维团队 | 验证RTO/RPO |
| 全链路演练 | 每半年 | 全团队 | 验证业务连续性 |

### 1.6 恢复方案

#### 1.6.1 恢复时间目标（RTO）

| 场景 | RTO | 恢复方式 |
|------|-----|----------|
| 单表误删除 | 15分钟 | 从备份恢复单表 |
| 数据库损坏 | 30分钟 | 全量恢复 + binlog回放 |
| 服务器故障 | 1小时 | 切换到从库 |
| 数据中心故障 | 4小时 | 异地灾备恢复 |

#### 1.6.2 恢复点目标（RPO）

| 数据类型 | RPO | 说明 |
|----------|-----|------|
| {核心业务数据} | ≤ 5分钟 | 基于binlog实时同步 |
| {配置数据} | ≤ 5分钟 | 基于binlog实时同步 |
| {审计日志} | ≤ 1小时 | 可容忍部分丢失 |

#### 1.6.3 恢复操作手册

```bash
# 场景1: 全量恢复
# 1. 停止应用
# 2. 清理数据目录
rm -rf /var/lib/mysql/*

# 3. 恢复备份
xtrabackup --copy-back --target-dir=/backup/mysql/full/{日期}

# 4. 修改权限
chown -R mysql:mysql /var/lib/mysql

# 5. 启动MySQL
systemctl start mysqld

# 6. 应用binlog（恢复到指定时间点）
mysqlbinlog --start-datetime="{开始时间}" \
    --stop-datetime="{结束时间}" \
    /var/lib/mysql/binlog.000001 | mysql -u root -p
```

---

## 第2章 数据归档策略

### 2.1 归档目标

- 降低在线数据库的存储压力
- 提高查询性能
- 满足合规性要求（数据保留期限）
- 降低备份时间和成本

### 2.2 归档范围

| 数据类型 | 归档策略 | 保留期限 |
|----------|----------|----------|
| {日志类型A} | 按时间归档 | 在线{月数}个月，归档{年数}年 |
| {日志类型B} | 按时间归档 | 在线{月数}个月，归档{年数}年 |
| {已删除数据} | 逻辑删除后归档 | 在线{月数}个月，归档{年数}年 |
| {历史变更} | 按时间归档 | 在线{月数}个月，归档{年数}年 |

### 2.3 归档方案

#### 2.3.1 归档表设计

```sql
-- 创建归档数据库
CREATE DATABASE IF NOT EXISTS {database_name}_archive 
    DEFAULT CHARACTER SET utf8mb4;

-- {数据类型}归档表
CREATE TABLE {database_name}_archive.{table_prefix}_{entity_name}_archive (
    id BIGINT PRIMARY KEY,
    {field1} {type},
    {field2} {type},
    created_at DATETIME,
    archived_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_created_at (created_at),
    INDEX idx_{field1} ({field1})
) ENGINE=InnoDB COMMENT='{中文名}归档表';
```

#### 2.3.2 归档脚本

```bash
#!/bin/bash
# 数据归档脚本 - archive_data.sh

ARCHIVE_DATE=$(date -d '{归档月数} months ago' +%Y-%m-%d)

# 归档{数据类型}
mysql -u root -p'password' <<EOF
START TRANSACTION;

-- 将数据插入归档表
INSERT INTO {database_name}_archive.{table_prefix}_{entity_name}_archive
SELECT *, NOW() as archived_at
FROM {database_name}.{table_prefix}_{entity_name}
WHERE created_at < '$ARCHIVE_DATE';

-- 删除已归档的在线数据
DELETE FROM {database_name}.{table_prefix}_{entity_name}
WHERE created_at < '$ARCHIVE_DATE';

COMMIT;
EOF

# 压缩归档数据
mysqldump -u root -p'password' {database_name}_archive {table_prefix}_{entity_name}_archive \
    | gzip > /archive/{entity_name}_$(date +%Y%m).sql.gz
```

#### 2.3.3 归档数据查询

```sql
-- 创建联合视图，透明查询归档数据
CREATE OR REPLACE VIEW v_{entity_name}_all AS
SELECT * FROM {database_name}.{table_prefix}_{entity_name}
UNION ALL
SELECT * FROM {database_name}_archive.{table_prefix}_{entity_name}_archive;

-- 查询历史数据（包含归档）
SELECT * FROM v_{entity_name}_all 
WHERE created_at BETWEEN '{开始日期}' AND '{结束日期}';
```

### 2.4 归档存储

| 存储层级 | 数据年龄 | 存储介质 | 访问方式 |
|----------|----------|----------|----------|
| 热数据 | 0-{月数}个月 | SSD | 实时查询 |
| 温数据 | {月数}-12个月 | SATA | 延迟加载 |
| 冷数据 | 1-{年数}年 | 对象存储 | 申请恢复 |
| 冻结数据 | >{年数}年 | 磁带/ Glacier | 审批恢复 |

---

## 第3章 数据清理策略

### 3.1 清理目标

- 释放存储空间
- 提高数据库性能
- 满足数据保护法规（如 GDPR）
- 降低数据泄露风险

### 3.2 清理原则

| 原则 | 说明 |
|------|------|
| **合规优先** | 清理操作必须符合法律法规要求 |
| **审计留痕** | 所有清理操作必须记录审计日志 |
| **可恢复性** | 重要数据清理前必须备份 |
| **渐进执行** | 大批量清理分批次执行，避免锁表 |

### 3.3 清理策略

#### 3.3.1 逻辑删除数据清理

```sql
-- 清理已逻辑删除超过{月数}个月的数据
-- 步骤1: 备份待清理数据
CREATE TABLE {database_name}_backup.{table_prefix}_{entity_name}_deleted_{日期} AS
SELECT * FROM {database_name}.{table_prefix}_{entity_name}
WHERE deleted = 1 AND updated_at < DATE_SUB(NOW(), INTERVAL {月数} MONTH);

-- 步骤2: 清理关联数据（使用外键级联删除）
DELETE FROM {database_name}.{table_prefix}_{entity_name}
WHERE deleted = 1 AND updated_at < DATE_SUB(NOW(), INTERVAL {月数} MONTH);

-- 步骤3: 记录清理日志
INSERT INTO {database_name}.{table_prefix}_data_cleanup_log (table_name, cleanup_type, 
    record_count, cleanup_date, operator)
VALUES ('{table_prefix}_{entity_name}', 'PHYSICAL_DELETE', ROW_COUNT(), NOW(), 'system');
```

#### 3.3.2 日志数据清理

```sql
-- 清理过期审计日志（已归档的数据）
-- 步骤1: 确认数据已归档
SELECT COUNT(*) FROM {database_name}_archive.{table_prefix}_{entity_name}_archive
WHERE created_at < DATE_SUB(NOW(), INTERVAL {归档月数} MONTH);

-- 步骤2: 清理在线表（分批执行）
DELETE FROM {database_name}.{table_prefix}_{entity_name}
WHERE created_at < DATE_SUB(NOW(), INTERVAL {归档月数} MONTH)
LIMIT 10000;
```

#### 3.3.3 临时数据清理

```sql
-- 清理临时数据（如过期Token、会话等）
-- 注：此操作在Redis中执行
-- Redis命令：
-- SCAN 0 MATCH {prefix}:* COUNT 1000
-- 检查TTL，删除已过期的key
```

### 3.4 清理计划

| 清理任务 | 频率 | 执行时间 | 影响评估 |
|----------|------|----------|----------|
| 清理过期Token | 每日 | 03:00 | 低 |
| 清理临时文件 | 每日 | 04:00 | 低 |
| 归档审计日志 | 每月1日 | 02:00 | 中 |
| 清理逻辑删除数据 | 每季度 | 周末 | 高 |
| 优化表空间 | 每月 | 维护窗口 | 中 |

### 3.5 清理脚本

```bash
#!/bin/bash
# 数据清理脚本 - cleanup.sh

LOG_FILE="/var/log/{project_name}/cleanup_$(date +%Y%m%d).log"

echo "[$(date)] 开始数据清理任务" >> $LOG_FILE

# 1. 清理过期Token（Redis）
redis-cli --eval /scripts/cleanup_expired_tokens.lua >> $LOG_FILE 2>&1

# 2. 归档审计日志
mysql -u cleanup -p'password' -e "
    CALL sp_archive_{entity_name}(DATE_SUB(NOW(), INTERVAL {归档月数} MONTH));
" >> $LOG_FILE 2>&1

# 3. 优化表
mysql -u cleanup -p'password' -e "
    OPTIMIZE TABLE {database_name}.{table_prefix}_{entity_name};
" >> $LOG_FILE 2>&1

echo "[$(date)] 数据清理任务完成" >> $LOG_FILE
```

---

## 第4章 数据安全策略

### 4.1 数据安全目标

- 保护敏感数据不被未授权访问
- 防止数据泄露和篡改
- 满足合规性要求（等保、GDPR等）
- 确保数据可用性

### 4.2 数据分类

| 数据级别 | 数据类型 | 保护措施 |
|----------|----------|----------|
| **核心机密** | 管理员密码、系统密钥 | 加密存储，严格访问控制 |
| **敏感数据** | 用户密码、手机号、邮箱 | 加密存储，脱敏展示 |
| **内部数据** | 角色权限配置、操作日志 | 访问控制，审计记录 |
| **公开数据** | 菜单结构、权限编码 | 基本保护 |

### 4.3 数据加密

#### 4.3.1 存储加密

```sql
-- 密码加密（应用层BCrypt）
-- 示例密码存储格式
-- $2a$10$N.zmdr9k7uOCQb376NoUnuTJ8iAt6Z5EHsM8lE9lBOsl7iAt6Z5EO

-- 敏感字段加密（MySQL内置加密函数）
-- {敏感字段}加密存储示例
ALTER TABLE {table_prefix}_{entity_name} ADD COLUMN {field}_encrypted VARBINARY(255);

UPDATE {table_prefix}_{entity_name} 
SET {field}_encrypted = AES_ENCRYPT({field}, 'encryption_key')
WHERE {field} IS NOT NULL;

-- 查询时解密
SELECT 
    id,
    {code_field},
    AES_DECRYPT({field}_encrypted, 'encryption_key') as {field}
FROM {table_prefix}_{entity_name};
```

#### 4.3.2 传输加密

```yaml
# application.yml 数据库连接加密配置
spring:
  datasource:
    url: jdbc:mysql://localhost:3306/{database_name}?useSSL=true&requireSSL=true
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}
    ssl:
      enabled: true
      trust-certificate-key-store-url: file:/path/to/truststore.jks
      trust-certificate-key-store-password: ${KEYSTORE_PASSWORD}
```

#### 4.3.3 备份加密

```bash
#!/bin/bash
# 加密备份脚本

BACKUP_FILE="/backup/mysql/full_$(date +%Y%m%d).tar.gz"
ENCRYPTED_FILE="$BACKUP_FILE.enc"

# 使用GPG加密
gpg --symmetric --cipher-algo AES256 \
    --output $ENCRYPTED_FILE \
    --passphrase-file /secure/backup_passphrase \
    --batch --yes \
    $BACKUP_FILE

# 删除明文备份
rm -f $BACKUP_FILE

# 上传到云存储
aws s3 cp $ENCRYPTED_FILE s3://secure-backup-bucket/mysql/
```

### 4.4 数据脱敏

#### 4.4.1 脱敏规则

| 字段 | 脱敏规则 | 示例 |
|------|----------|------|
| 手机号 | 中间4位隐藏 | 138****8000 |
| 邮箱 | 用户名部分隐藏 | zhan****@example.com |
| 姓名 | 只显示姓 | 张** |
| 密码 | 不显示 | ******** |

#### 4.4.2 脱敏实现

```java
// Java脱敏工具类
public class DataMaskingUtil {
    
    /**
     * 手机号脱敏
     */
    public static String maskPhone(String phone) {
        if (StringUtils.isBlank(phone) || phone.length() != 11) {
            return phone;
        }
        return phone.substring(0, 3) + "****" + phone.substring(7);
    }
    
    /**
     * 邮箱脱敏
     */
    public static String maskEmail(String email) {
        if (StringUtils.isBlank(email) || !email.contains("@")) {
            return email;
        }
        String[] parts = email.split("@");
        String username = parts[0];
        String domain = parts[1];
        
        if (username.length() <= 2) {
            return "**@" + domain;
        }
        return username.substring(0, 2) + "****@" + domain;
    }
    
    /**
     * 姓名脱敏
     */
    public static String maskName(String name) {
        if (StringUtils.isBlank(name)) {
            return name;
        }
        return name.substring(0, 1) + "**";
    }
}
```

#### 4.4.3 脱敏场景

| 场景 | 脱敏要求 | 实现方式 |
|------|----------|----------|
| API响应 | 敏感字段脱敏 | Jackson序列化时处理 |
| 日志记录 | 敏感字段脱敏 | Logback过滤器 |
| 数据导出 | 敏感字段脱敏 | 导出前数据处理 |
| 测试环境 | 全量脱敏 | 数据脱敏脚本 |

### 4.5 访问控制

#### 4.5.1 数据库账号权限

| 账号 | 用途 | 权限 |
|------|------|------|
| {project_name}_app | 应用连接 | SELECT, INSERT, UPDATE, DELETE |
| {project_name}_read | 只读查询 | SELECT |
| {project_name}_backup | 备份 | SELECT, LOCK TABLES, RELOAD |
| {project_name}_admin | 管理 | ALL PRIVILEGES |

```sql
-- 创建应用账号
CREATE USER '{project_name}_app'@'%' IDENTIFIED BY 'strong_password';
GRANT SELECT, INSERT, UPDATE, DELETE ON {database_name}.* TO '{project_name}_app'@'%';

-- 创建只读账号
CREATE USER '{project_name}_read'@'%' IDENTIFIED BY 'strong_password';
GRANT SELECT ON {database_name}.* TO '{project_name}_read'@'%';

-- 创建备份账号
CREATE USER '{project_name}_backup'@'localhost' IDENTIFIED BY 'strong_password';
GRANT SELECT, LOCK TABLES, RELOAD, REPLICATION CLIENT ON *.* TO '{project_name}_backup'@'localhost';

FLUSH PRIVILEGES;
```

### 4.6 数据安全审计

#### 4.6.1 审计范围

| 操作类型 | 审计内容 | 存储期限 |
|----------|----------|----------|
| 登录/登出 | 时间、IP、结果 | 1年 |
| 敏感操作 | 增删改操作详情 | 2年 |
| 权限变更 | 角色权限变更记录 | 3年 |
| 数据导出 | 导出时间、操作人、数据范围 | 3年 |

#### 4.6.2 审计表设计

```sql
-- 操作审计日志表
CREATE TABLE {table_prefix}_audit_log (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT COMMENT '操作用户ID',
    username VARCHAR(50) COMMENT '操作用户名',
    operation VARCHAR(100) COMMENT '操作类型',
    method VARCHAR(10) COMMENT '请求方法',
    url VARCHAR(500) COMMENT '请求URL',
    params TEXT COMMENT '请求参数（脱敏）',
    ip VARCHAR(50) COMMENT 'IP地址',
    user_agent VARCHAR(500) COMMENT '浏览器信息',
    duration INT COMMENT '执行时长(ms)',
    status INT COMMENT '状态:0-失败,1-成功',
    error_msg TEXT COMMENT '错误信息',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_user_id (user_id),
    INDEX idx_created_at (created_at),
    INDEX idx_operation (operation)
) ENGINE=InnoDB COMMENT='操作审计日志表';
```

---

## 第5章 数据质量监控

### 5.1 监控目标

- 及时发现数据异常
- 保证数据准确性和完整性
- 监控数据增长趋势
- 预警潜在问题

### 5.2 监控指标

#### 5.2.1 完整性指标

| 指标 | 计算方法 | 目标值 | 告警阈值 |
|------|----------|--------|----------|
| 必填字段完整率 | 非空记录数/总记录数 | 100% | < 99% |
| 外键关联完整率 | 有效关联数/总关联数 | 100% | < 100% |
| 唯一约束遵守率 | 无重复记录 | 100% | < 100% |

#### 5.2.2 准确性指标

| 指标 | 计算方法 | 目标值 | 告警阈值 |
|------|----------|--------|----------|
| 邮箱格式正确率 | 格式正确数/总邮箱数 | 100% | < 99% |
| 手机号格式正确率 | 格式正确数/总手机号数 | 100% | < 99% |
| 状态值合法性 | 状态值在枚举范围内 | 100% | < 100% |

#### 5.2.3 一致性指标

| 指标 | 计算方法 | 目标值 | 告警阈值 |
|------|----------|--------|----------|
| {关联A}关联一致性 | 无孤立关联 | 100% | < 100% |
| {关联B}关联一致性 | 无孤立关联 | 100% | < 100% |
| 时间逻辑一致性 | 创建时间≤更新时间 | 100% | < 100% |

### 5.3 监控脚本

```sql
-- 数据质量检查脚本
-- 检查1: 孤立的{关联A}
SELECT '孤立的{关联A}关联' as check_item, COUNT(*) as count
FROM {table_prefix}_{entity_a}_{entity_b} ab
LEFT JOIN {table_prefix}_{entity_a} a ON ab.{entity_a}_id = a.id
WHERE a.id IS NULL OR a.deleted = 1

UNION ALL

-- 检查2: 孤立的{关联B}
SELECT '孤立的{关联B}关联', COUNT(*)
FROM {table_prefix}_{entity_b}_{entity_c} bc
LEFT JOIN {table_prefix}_{entity_b} b ON bc.{entity_b}_id = b.id
WHERE b.id IS NULL OR b.deleted = 1

UNION ALL

-- 检查3: 邮箱格式异常
SELECT '邮箱格式异常', COUNT(*)
FROM {table_prefix}_{entity_name}
WHERE email IS NOT NULL 
  AND email NOT REGEXP '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

UNION ALL

-- 检查4: 手机号格式异常
SELECT '手机号格式异常', COUNT(*)
FROM {table_prefix}_{entity_name}
WHERE phone IS NOT NULL 
  AND phone NOT REGEXP '^1[3-9][0-9]{9}$'

UNION ALL

-- 检查5: 时间逻辑异常
SELECT '时间逻辑异常(创建时间>更新时间)', COUNT(*)
FROM {table_prefix}_{entity_name}
WHERE created_at > updated_at;
```

### 5.4 监控告警

```yaml
# 数据质量告警配置
alerts:
  - name: 数据完整性异常
    condition: integrity_rate < 99%
    severity: critical
    channels: [email, sms, dingtalk]
    
  - name: 孤立数据发现
    condition: orphan_count > 0
    severity: warning
    channels: [email, dingtalk]
    
  - name: 数据量异常增长
    condition: daily_growth > 50%
    severity: warning
    channels: [email]
    
  - name: 表空间不足
    condition: table_size > 10GB
    severity: warning
    channels: [email, dingtalk]
```

### 5.5 数据质量报告

| 报告类型 | 频率 | 内容 | 接收人 |
|----------|------|------|--------|
| 日报 | 每日 | 数据量变化、异常记录 | DBA |
| 周报 | 每周 | 质量指标趋势、问题汇总 | 技术负责人 |
| 月报 | 每月 | 完整质量评估、改进建议 | 管理层 |

---

## 第6章 数据生命周期管理

### 6.1 生命周期阶段

```
┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
│  创建   │───►│  活跃   │───►│  归档   │───►│  销毁   │───►│  终结   │
│ Create  │    │ Active  │    │ Archive │    │ Destroy │    │  End    │
└─────────┘    └─────────┘    └─────────┘    └─────────┘    └─────────┘
    │              │              │              │              │
    ▼              ▼              ▼              ▼              ▼
  数据入库      频繁访问       偶尔访问       合规销毁       彻底删除
  实时备份      定期备份       归档存储       审计留存       不可恢复
```

### 6.2 各阶段管理策略

| 阶段 | 存储位置 | 访问方式 | 备份策略 | 保留期限 |
|------|----------|----------|----------|----------|
| 创建 | 主库 | 实时 | 实时备份 | 永久 |
| 活跃 | 主库 | 实时 | 每日全量 | 永久 |
| 归档 | 归档库 | 延迟 | 每周备份 | 按合规要求 |
| 销毁 | 销毁区 | 审批 | 最终备份 | 审计期后删除 |

### 6.3 数据保留政策

| 数据类型 | 在线保留 | 归档保留 | 销毁条件 |
|----------|----------|----------|----------|
| {核心业务数据} | 永久 | - | 用户申请删除 |
| {配置数据} | 永久 | - | 系统下线 |
| 操作审计日志 | {月数}个月 | {年数}年 | 超期归档 |
| 登录日志 | {月数}个月 | {年数}年 | 超期归档 |
| 已删除数据 | {月数}个月 | {年数}年 | 超期销毁 |

### 6.4 数据销毁流程

```
┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│ 销毁申请  │───►│ 合规审查  │───►│ 数据备份  │───►│ 执行销毁  │───►│ 销毁确认  │
│ Request  │    │ Review   │    │ Backup   │    │ Execute  │    │ Confirm  │
└──────────┘    └──────────┘    └──────────┘    └──────────┘    └──────────┘
    │               │               │               │               │
    ▼               ▼               ▼               ▼               ▼
  用户/管理员     法务/安全      最终备份存档    物理删除数据    出具销毁证明
  提交申请       合规性审查       保留审计期      不可恢复        归档留存
```

---

## 附录

### 附录A：数据治理检查清单

#### A.1 日常检查项

- [ ] 备份任务执行状态检查
- [ ] 备份文件完整性验证
- [ ] 磁盘空间使用率检查
- [ ] 慢查询日志分析
- [ ] 数据质量指标检查

#### A.2 周检查项

- [ ] 备份恢复演练
- [ ] 归档任务执行情况
- [ ] 数据增长趋势分析
- [ ] 安全审计日志审查
- [ ] 权限使用情况审查

#### A.3 月检查项

- [ ] 数据治理报告编制
- [ ] 备份策略优化评估
- [ ] 数据保留政策审查
- [ ] 安全策略合规检查
- [ ] 灾难恢复演练

### 附录B：相关法规要求

| 法规 | 适用范围 | 主要要求 |
|------|----------|----------|
| 网络安全法 | 中国 | 数据分类保护、安全审计 |
| 数据安全法 | 中国 | 数据分级管理、风险评估 |
| 个人信息保护法 | 中国 | 最小必要原则、用户同意 |
| GDPR | 欧盟 | 数据主体权利、隐私保护 |
| 等保2.0 | 中国 | 安全等级保护、审计要求 |

### 附录C：应急联系方式

| 角色 | 职责 | 联系方式 |
|------|------|----------|
| DBA | 数据库故障处理 | dba@company.com |
| 安全工程师 | 数据安全事件 | security@company.com |
| 运维负责人 | 基础设施故障 | ops@company.com |
| 法务 | 合规问题 | legal@company.com |

---

**文档结束**
