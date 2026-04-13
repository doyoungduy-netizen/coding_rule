-- ========================================================
-- {项目名称} - 数据库初始化脚本
-- 版本: {版本号}
-- 日期: {日期}
-- 数据库: MySQL 8.0+
-- 字符集: utf8mb4
-- ========================================================

-- ========================================================
-- 模板使用说明
-- 
-- 本模板用于创建数据库DDL脚本，请按以下步骤使用：
-- 
-- 1. 替换占位符：{项目名称}、{版本号}、{日期}、{database_name} 等
-- 2. 根据实际业务需求修改表结构、字段定义
-- 3. 保留标准审计字段：id, created_at, updated_at, created_by, updated_by, deleted
-- 4. 遵循命名规范：表名使用小写下划线，前缀如 sys_/biz_/log_
-- 5. 索引命名：uk_唯一索引, idx_普通索引, fk_外键
-- ========================================================

-- 设置字符集
SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ========================================================
-- 1. 创建数据库
-- ========================================================
CREATE DATABASE IF NOT EXISTS {database_name}
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_unicode_ci;

USE {database_name};

-- ========================================================
-- 2. 创建{实体A}表 ({table_prefix}_{entity_a})
-- ========================================================
DROP TABLE IF EXISTS {table_prefix}_{entity_a};

CREATE TABLE {table_prefix}_{entity_a} (
    id BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键ID',
    {code_field} VARCHAR(50) NOT NULL COMMENT '{编码说明}',
    {name_field} VARCHAR(100) NOT NULL COMMENT '{名称说明}',
    -- 业务字段区域（根据实际需求添加）
    -- {business_field1} VARCHAR(255) DEFAULT NULL COMMENT '{字段说明}',
    -- {business_field2} INT DEFAULT 0 COMMENT '{字段说明}',
    -- {business_field3} TEXT COMMENT '{字段说明}',
    status TINYINT NOT NULL DEFAULT 1 COMMENT '状态:0-禁用,1-启用',
    created_by VARCHAR(50) DEFAULT NULL COMMENT '创建人',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_by VARCHAR(50) DEFAULT NULL COMMENT '更新人',
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted TINYINT NOT NULL DEFAULT 0 COMMENT '逻辑删除:0-未删除,1-已删除',
    PRIMARY KEY (id),
    UNIQUE KEY uk_{code_field} ({code_field}),
    KEY idx_status (status),
    KEY idx_deleted (deleted),
    KEY idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='{实体A中文名}';

-- ========================================================
-- 3. 创建{实体B}表 ({table_prefix}_{entity_b})
-- ========================================================
DROP TABLE IF EXISTS {table_prefix}_{entity_b};

CREATE TABLE {table_prefix}_{entity_b} (
    id BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键ID',
    {code_field} VARCHAR(50) NOT NULL COMMENT '{编码说明}',
    {name_field} VARCHAR(100) NOT NULL COMMENT '{名称说明}',
    description VARCHAR(255) DEFAULT NULL COMMENT '{描述说明}',
    status TINYINT NOT NULL DEFAULT 1 COMMENT '状态:0-禁用,1-启用',
    created_by VARCHAR(50) DEFAULT NULL COMMENT '创建人',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_by VARCHAR(50) DEFAULT NULL COMMENT '更新人',
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted TINYINT NOT NULL DEFAULT 0 COMMENT '逻辑删除:0-未删除,1-已删除',
    PRIMARY KEY (id),
    UNIQUE KEY uk_{code_field} ({code_field}),
    KEY idx_status (status),
    KEY idx_deleted (deleted),
    KEY idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='{实体B中文名}';

-- ========================================================
-- 4. 创建{实体C}表（树形结构）({table_prefix}_{entity_c})
-- ========================================================
DROP TABLE IF EXISTS {table_prefix}_{entity_c};

CREATE TABLE {table_prefix}_{entity_c} (
    id BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键ID',
    parent_id BIGINT NOT NULL DEFAULT 0 COMMENT '父节点ID,0表示顶级',
    {code_field} VARCHAR(100) NOT NULL COMMENT '{编码说明}',
    {name_field} VARCHAR(100) NOT NULL COMMENT '{名称说明}',
    {type_field} TINYINT NOT NULL COMMENT '{类型说明}:1-{类型1},2-{类型2}',
    path VARCHAR(255) DEFAULT NULL COMMENT '路径/路由',
    icon VARCHAR(100) DEFAULT NULL COMMENT '图标',
    sort_order INT NOT NULL DEFAULT 0 COMMENT '排序号',
    description VARCHAR(255) DEFAULT NULL COMMENT '{描述说明}',
    status TINYINT NOT NULL DEFAULT 1 COMMENT '状态:0-禁用,1-启用',
    created_by VARCHAR(50) DEFAULT NULL COMMENT '创建人',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_by VARCHAR(50) DEFAULT NULL COMMENT '更新人',
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted TINYINT NOT NULL DEFAULT 0 COMMENT '逻辑删除:0-未删除,1-已删除',
    PRIMARY KEY (id),
    UNIQUE KEY uk_{code_field} ({code_field}),
    KEY idx_parent_id (parent_id),
    KEY idx_{type_field} ({type_field}),
    KEY idx_status (status),
    KEY idx_deleted (deleted),
    KEY idx_sort_order (sort_order)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='{实体C中文名}';

-- ========================================================
-- 5. 创建{实体A}与{实体B}关联表 ({table_prefix}_{entity_a}_{entity_b})
-- ========================================================
DROP TABLE IF EXISTS {table_prefix}_{entity_a}_{entity_b};

CREATE TABLE {table_prefix}_{entity_a}_{entity_b} (
    id BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键ID',
    {entity_a}_id BIGINT NOT NULL COMMENT '{实体A}ID',
    {entity_b}_id BIGINT NOT NULL COMMENT '{实体B}ID',
    created_by VARCHAR(50) DEFAULT NULL COMMENT '创建人',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    PRIMARY KEY (id),
    UNIQUE KEY uk_{entity_a}_{entity_b} ({entity_a}_id, {entity_b}_id),
    KEY idx_{entity_a}_id ({entity_a}_id),
    KEY idx_{entity_b}_id ({entity_b}_id),
    CONSTRAINT fk_{entity_a}_{entity_b}_{entity_a} FOREIGN KEY ({entity_a}_id) 
        REFERENCES {table_prefix}_{entity_a}(id) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_{entity_a}_{entity_b}_{entity_b} FOREIGN KEY ({entity_b}_id) 
        REFERENCES {table_prefix}_{entity_b}(id) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='{实体A}与{实体B}关联表';

-- ========================================================
-- 6. 创建{实体B}与{实体C}关联表 ({table_prefix}_{entity_b}_{entity_c})
-- ========================================================
DROP TABLE IF EXISTS {table_prefix}_{entity_b}_{entity_c};

CREATE TABLE {table_prefix}_{entity_b}_{entity_c} (
    id BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键ID',
    {entity_b}_id BIGINT NOT NULL COMMENT '{实体B}ID',
    {entity_c}_id BIGINT NOT NULL COMMENT '{实体C}ID',
    created_by VARCHAR(50) DEFAULT NULL COMMENT '创建人',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    PRIMARY KEY (id),
    UNIQUE KEY uk_{entity_b}_{entity_c} ({entity_b}_id, {entity_c}_id),
    KEY idx_{entity_b}_id ({entity_b}_id),
    KEY idx_{entity_c}_id ({entity_c}_id),
    CONSTRAINT fk_{entity_b}_{entity_c}_{entity_b} FOREIGN KEY ({entity_b}_id) 
        REFERENCES {table_prefix}_{entity_b}(id) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_{entity_b}_{entity_c}_{entity_c} FOREIGN KEY ({entity_c}_id) 
        REFERENCES {table_prefix}_{entity_c}(id) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='{实体B}与{实体C}关联表';

-- ========================================================
-- 7. 创建数据库视图（可选）
-- ========================================================

-- 7.1 {实体A}与{实体B}关联视图
CREATE OR REPLACE VIEW v_{entity_a}_{entity_b} AS
SELECT 
    a.id AS {entity_a}_id,
    a.{code_field} AS {entity_a}_{code_field},
    a.{name_field} AS {entity_a}_{name_field},
    b.id AS {entity_b}_id,
    b.{code_field} AS {entity_b}_{code_field},
    b.{name_field} AS {entity_b}_{name_field},
    ab.created_at AS assign_time
FROM {table_prefix}_{entity_a} a
INNER JOIN {table_prefix}_{entity_a}_{entity_b} ab ON a.id = ab.{entity_a}_id
INNER JOIN {table_prefix}_{entity_b} b ON ab.{entity_b}_id = b.id
WHERE a.deleted = 0 AND b.deleted = 0 AND b.status = 1;

-- 7.2 {实体B}与{实体C}关联视图
CREATE OR REPLACE VIEW v_{entity_b}_{entity_c} AS
SELECT 
    b.id AS {entity_b}_id,
    b.{code_field} AS {entity_b}_{code_field},
    b.{name_field} AS {entity_b}_{name_field},
    c.id AS {entity_c}_id,
    c.{code_field} AS {entity_c}_{code_field},
    c.{name_field} AS {entity_c}_{name_field},
    c.{type_field},
    c.parent_id,
    c.path,
    c.sort_order,
    bc.created_at AS assign_time
FROM {table_prefix}_{entity_b} b
INNER JOIN {table_prefix}_{entity_b}_{entity_c} bc ON b.id = bc.{entity_b}_id
INNER JOIN {table_prefix}_{entity_c} c ON bc.{entity_c}_id = c.id
WHERE b.deleted = 0 AND c.deleted = 0 AND c.status = 1;

-- 7.3 {实体A}完整权限视图（扁平化）
CREATE OR REPLACE VIEW v_{entity_a}_full_{entity_c} AS
SELECT DISTINCT
    a.id AS {entity_a}_id,
    a.{code_field} AS {entity_a}_{code_field},
    c.id AS {entity_c}_id,
    c.{code_field} AS {entity_c}_{code_field},
    c.{name_field} AS {entity_c}_{name_field},
    c.{type_field},
    c.parent_id,
    c.path
FROM {table_prefix}_{entity_a} a
INNER JOIN {table_prefix}_{entity_a}_{entity_b} ab ON a.id = ab.{entity_a}_id
INNER JOIN {table_prefix}_{entity_b} b ON ab.{entity_b}_id = b.id AND b.status = 1 AND b.deleted = 0
INNER JOIN {table_prefix}_{entity_b}_{entity_c} bc ON b.id = bc.{entity_b}_id
INNER JOIN {table_prefix}_{entity_c} c ON bc.{entity_c}_id = c.id AND c.status = 1 AND c.deleted = 0
WHERE a.deleted = 0 AND a.status = 1;

-- ========================================================
-- 8. 创建存储过程（可选）
-- ========================================================

DELIMITER //

-- 8.1 获取{实体A}的{实体C}列表的存储过程
CREATE PROCEDURE IF NOT EXISTS sp_get_{entity_a}_{entity_c}(
    IN p_{entity_a}_id BIGINT
)
BEGIN
    SELECT DISTINCT
        c.id,
        c.{code_field},
        c.{name_field},
        c.{type_field},
        c.parent_id,
        c.path,
        c.icon,
        c.sort_order
    FROM {table_prefix}_{entity_c} c
    INNER JOIN {table_prefix}_{entity_b}_{entity_c} bc ON c.id = bc.{entity_c}_id
    INNER JOIN {table_prefix}_{entity_a}_{entity_b} ab ON bc.{entity_b}_id = ab.{entity_b}_id
    WHERE ab.{entity_a}_id = p_{entity_a}_id
      AND c.status = 1
      AND c.deleted = 0
    ORDER BY c.sort_order, c.id;
END //

-- 8.2 检查{实体A}是否拥有指定{实体C}的存储过程
CREATE PROCEDURE IF NOT EXISTS sp_check_{entity_a}_{entity_c}(
    IN p_{entity_a}_id BIGINT,
    IN p_{entity_c}_{code_field} VARCHAR(100),
    OUT p_has_{entity_c} BOOLEAN
)
BEGIN
    DECLARE v_count INT DEFAULT 0;
    
    SELECT COUNT(*) INTO v_count
    FROM {table_prefix}_{entity_b}_{entity_c} bc
    INNER JOIN {table_prefix}_{entity_a}_{entity_b} ab ON bc.{entity_b}_id = ab.{entity_b}_id
    INNER JOIN {table_prefix}_{entity_c} c ON bc.{entity_c}_id = c.id
    WHERE ab.{entity_a}_id = p_{entity_a}_id
      AND c.{code_field} = p_{entity_c}_{code_field}
      AND c.status = 1
      AND c.deleted = 0;
    
    SET p_has_{entity_c} = (v_count > 0);
END //

DELIMITER ;

-- ========================================================
-- 9. 创建触发器（可选）
-- ========================================================

-- 9.1 {实体A}删除时级联删除关联（配合外键使用）
-- 注：已通过外键 ON DELETE CASCADE 实现

-- 9.2 {实体B}删除时级联删除关联（配合外键使用）
-- 注：已通过外键 ON DELETE CASCADE 实现

-- ========================================================
-- 10. 初始化序列（如果需要）
-- ========================================================

-- 设置自增起始值（可选）
-- ALTER TABLE {table_prefix}_{entity_a} AUTO_INCREMENT = 1000;
-- ALTER TABLE {table_prefix}_{entity_b} AUTO_INCREMENT = 100;
-- ALTER TABLE {table_prefix}_{entity_c} AUTO_INCREMENT = 1000;

-- ========================================================
-- 11. 验证表结构
-- ========================================================

-- 查看创建的表
SELECT 
    table_name,
    engine,
    table_collation,
    table_comment
FROM information_schema.tables
WHERE table_schema = '{database_name}'
ORDER BY table_name;

-- 恢复外键检查
SET FOREIGN_KEY_CHECKS = 1;

-- ========================================================
-- 脚本执行完成
-- ========================================================
SELECT '{项目名称} 数据库初始化完成' AS message;

