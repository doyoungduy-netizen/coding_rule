-- ========================================================
-- {项目名称} - 初始化数据脚本
-- 版本: {版本号}
-- 日期: {日期}
-- 说明: 包含基础数据、关联数据及配置数据
-- ========================================================

-- ========================================================
-- 模板使用说明
-- 
-- 本模板用于创建数据库初始化数据脚本，请按以下步骤使用：
-- 
-- 1. 替换占位符：{项目名称}、{版本号}、{日期}、{database_name} 等
-- 2. 根据实际业务需求修改初始化数据内容
-- 3. 按数据类型分块组织：基础数据 → 关联数据 → 配置数据
-- 4. 注意外键依赖顺序：先插入被引用表，再插入引用表
-- 5. 密码使用 BCrypt 加密，强度因子为 10
-- ========================================================

-- 设置字符集
SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

USE {database_name};

-- ========================================================
-- 1. 初始化{实体B}数据（基础数据）
-- ========================================================

-- 清空现有{实体B}数据（谨慎使用）
-- DELETE FROM {table_prefix}_{entity_b} WHERE id > 0;

-- 插入基础{实体B}
INSERT INTO {table_prefix}_{entity_b} (id, {code_field}, {name_field}, description, status, created_by, created_at, updated_by, updated_at, deleted) VALUES
(1, '{CODE_1}', '{名称1}', '{描述1}', 1, 'system', NOW(), 'system', NOW(), 0),
(2, '{CODE_2}', '{名称2}', '{描述2}', 1, 'system', NOW(), 'system', NOW(), 0),
(3, '{CODE_3}', '{名称3}', '{描述3}', 1, 'system', NOW(), 'system', NOW(), 0),
(4, '{CODE_4}', '{名称4}', '{描述4}', 1, 'system', NOW(), 'system', NOW(), 0),
(5, '{CODE_5}', '{名称5}', '{描述5}', 1, 'system', NOW(), 'system', NOW(), 0);

-- 重置自增起始值
ALTER TABLE {table_prefix}_{entity_b} AUTO_INCREMENT = 100;

-- ========================================================
-- 2. 初始化{实体C}数据（基础数据 - 树形结构）
-- ========================================================

-- 清空现有{实体C}数据（谨慎使用）
-- DELETE FROM {table_prefix}_{entity_c} WHERE id > 0;

-- 插入{模块1}相关{实体C}（菜单{实体C}）
INSERT INTO {table_prefix}_{entity_c} (id, parent_id, {code_field}, {name_field}, {type_field}, path, icon, sort_order, description, status, created_by, created_at, updated_by, updated_at, deleted) VALUES
-- {模块1}（顶级菜单）
(1, 0, '{module1}', '{模块1名称}', 1, '/{module1}', '{Icon1}', 1, '{模块1描述}', 1, 'system', NOW(), 'system', NOW(), 0),

-- {模块1-功能1}（二级菜单）
(2, 1, '{module1}:{feature1}', '{功能1名称}', 1, '/{module1}/{feature1}', '{Icon2}', 1, '{功能1描述}', 1, 'system', NOW(), 'system', NOW(), 0),
(3, 2, '{module1}:{feature1}:list', '查看列表', 2, NULL, NULL, 1, '查看{功能1}列表', 1, 'system', NOW(), 'system', NOW(), 0),
(4, 2, '{module1}:{feature1}:create', '创建', 2, NULL, NULL, 2, '创建{功能1}', 1, 'system', NOW(), 'system', NOW(), 0),
(5, 2, '{module1}:{feature1}:update', '修改', 2, NULL, NULL, 3, '修改{功能1}', 1, 'system', NOW(), 'system', NOW(), 0),
(6, 2, '{module1}:{feature1}:delete', '删除', 2, NULL, NULL, 4, '删除{功能1}', 1, 'system', NOW(), 'system', NOW(), 0),

-- {模块1-功能2}（二级菜单）
(10, 1, '{module1}:{feature2}', '{功能2名称}', 1, '/{module1}/{feature2}', '{Icon3}', 2, '{功能2描述}', 1, 'system', NOW(), 'system', NOW(), 0),
(11, 10, '{module1}:{feature2}:list', '查看列表', 2, NULL, NULL, 1, '查看{功能2}列表', 1, 'system', NOW(), 'system', NOW(), 0),
(12, 10, '{module1}:{feature2}:create', '创建', 2, NULL, NULL, 2, '创建{功能2}', 1, 'system', NOW(), 'system', NOW(), 0),
(13, 10, '{module1}:{feature2}:update', '修改', 2, NULL, NULL, 3, '修改{功能2}', 1, 'system', NOW(), 'system', NOW(), 0),
(14, 10, '{module1}:{feature2}:delete', '删除', 2, NULL, NULL, 4, '删除{功能2}', 1, 'system', NOW(), 'system', NOW(), 0);

-- 插入{模块2}相关{实体C}（菜单{实体C}）
INSERT INTO {table_prefix}_{entity_c} (id, parent_id, {code_field}, {name_field}, {type_field}, path, icon, sort_order, description, status, created_by, created_at, updated_by, updated_at, deleted) VALUES
-- {模块2}（顶级菜单）
(20, 0, '{module2}', '{模块2名称}', 1, '/{module2}', '{Icon4}', 2, '{模块2描述}', 1, 'system', NOW(), 'system', NOW(), 0),

-- {模块2-功能1}（二级菜单）
(21, 20, '{module2}:{feature1}', '{功能1名称}', 1, '/{module2}/{feature1}', '{Icon5}', 1, '{功能1描述}', 1, 'system', NOW(), 'system', NOW(), 0),
(22, 21, '{module2}:{feature1}:list', '查看列表', 2, NULL, NULL, 1, '查看{功能1}列表', 1, 'system', NOW(), 'system', NOW(), 0),
(23, 21, '{module2}:{feature1}:create', '创建', 2, NULL, NULL, 2, '创建{功能1}', 1, 'system', NOW(), 'system', NOW(), 0),
(24, 21, '{module2}:{feature1}:update', '修改', 2, NULL, NULL, 3, '修改{功能1}', 1, 'system', NOW(), 'system', NOW(), 0),
(25, 21, '{module2}:{feature1}:delete', '删除', 2, NULL, NULL, 4, '删除{功能1}', 1, 'system', NOW(), 'system', NOW(), 0);

-- 重置自增起始值
ALTER TABLE {table_prefix}_{entity_c} AUTO_INCREMENT = 100;

-- ========================================================
-- 3. 初始化{实体A}数据（基础数据）
-- ========================================================

-- 清空现有{实体A}数据（谨慎使用）
-- DELETE FROM {table_prefix}_{entity_a} WHERE id > 0;

-- 插入超级管理员账号
-- 密码: {admin_password} (BCrypt加密: {encrypted_password})
INSERT INTO {table_prefix}_{entity_a} (id, {code_field}, password, {name_field}, email, phone, status, created_by, created_at, updated_by, updated_at, deleted) VALUES
(1, 'admin', '$2a$10$N.zmdr9k7uOCQb376NoUnuTJ8iAt6Z5EHsM8lE9lBOsl7iAt6Z5EO', '系统管理员', 'admin@{domain}.com', '13800138000', 1, 'system', NOW(), 'system', NOW(), 0);

-- 插入测试{实体A}
-- 密码: {user_password} (BCrypt加密: {encrypted_password})
INSERT INTO {table_prefix}_{entity_a} (id, {code_field}, password, {name_field}, email, phone, status, created_by, created_at, updated_by, updated_at, deleted) VALUES
(2, '{user1_code}', '$2a$10$N.zmdr9k7uOCQb376NoUnuTJ8iAt6Z5EHsM8lE9lBOsl7iAt6Z5EO', '{用户1名称}', '{user1}@{domain}.com', '13800138001', 1, 'admin', NOW(), 'admin', NOW(), 0),
(3, '{user2_code}', '$2a$10$N.zmdr9k7uOCQb376NoUnuTJ8iAt6Z5EHsM8lE9lBOsl7iAt6Z5EO', '{用户2名称}', '{user2}@{domain}.com', '13800138002', 1, 'admin', NOW(), 'admin', NOW(), 0),
(4, '{user3_code}', '$2a$10$N.zmdr9k7uOCQb376NoUnuTJ8iAt6Z5EHsM8lE9lBOsl7iAt6Z5EO', '{用户3名称}', '{user3}@{domain}.com', '13800138003', 1, 'admin', NOW(), 'admin', NOW(), 0);

-- 重置自增起始值
ALTER TABLE {table_prefix}_{entity_a} AUTO_INCREMENT = 100;

-- ========================================================
-- 4. 初始化{实体A}与{实体B}关联数据（关联数据）
-- ========================================================

-- 清空现有{实体A}与{实体B}关联（谨慎使用）
-- DELETE FROM {table_prefix}_{entity_a}_{entity_b} WHERE id > 0;

-- 超级管理员拥有所有{实体B}（实际业务中通常只分配超级管理员{实体B}）
INSERT INTO {table_prefix}_{entity_a}_{entity_b} (id, {entity_a}_id, {entity_b}_id, created_by, created_at) VALUES
(1, 1, 1, 'system', NOW()),  -- admin -> {CODE_1}
(2, 2, 5, 'admin', NOW()),   -- {user1} -> {CODE_5}
(3, 3, 3, 'admin', NOW()),   -- {user2} -> {CODE_3}
(4, 4, 2, 'admin', NOW());   -- {user3} -> {CODE_2}

-- 重置自增起始值
ALTER TABLE {table_prefix}_{entity_a}_{entity_b} AUTO_INCREMENT = 100;

-- ========================================================
-- 5. 初始化{实体B}与{实体C}关联数据（关联数据）
-- ========================================================

-- 清空现有{实体B}与{实体C}关联（谨慎使用）
-- DELETE FROM {table_prefix}_{entity_b}_{entity_c} WHERE id > 0;

-- 超级管理员{实体B}拥有所有{实体C}
INSERT INTO {table_prefix}_{entity_b}_{entity_c} (id, {entity_b}_id, {entity_c}_id, created_by, created_at) VALUES
(1, 1, 1, 'system', NOW()),
(2, 1, 2, 'system', NOW()),
(3, 1, 3, 'system', NOW()),
(4, 1, 4, 'system', NOW()),
(5, 1, 5, 'system', NOW()),
(6, 1, 6, 'system', NOW()),
(7, 1, 10, 'system', NOW()),
(8, 1, 11, 'system', NOW()),
(9, 1, 12, 'system', NOW()),
(10, 1, 13, 'system', NOW()),
(11, 1, 14, 'system', NOW()),
(12, 1, 20, 'system', NOW()),
(13, 1, 21, 'system', NOW()),
(14, 1, 22, 'system', NOW()),
(15, 1, 23, 'system', NOW()),
(16, 1, 24, 'system', NOW()),
(17, 1, 25, 'system', NOW());

-- 系统管理员{实体B}权限（{模块1}管理、{模块2}查看）
INSERT INTO {table_prefix}_{entity_b}_{entity_c} (id, {entity_b}_id, {entity_c}_id, created_by, created_at) VALUES
(18, 2, 1, 'system', NOW()),
(19, 2, 2, 'system', NOW()),
(20, 2, 3, 'system', NOW()),
(21, 2, 4, 'system', NOW()),
(22, 2, 5, 'system', NOW()),
(23, 2, 10, 'system', NOW()),
(24, 2, 11, 'system', NOW()),
(25, 2, 20, 'system', NOW()),
(26, 2, 21, 'system', NOW()),
(27, 2, 22, 'system', NOW());

-- 安全管理员{实体B}权限（{模块2}管理）
INSERT INTO {table_prefix}_{entity_b}_{entity_c} (id, {entity_b}_id, {entity_c}_id, created_by, created_at) VALUES
(28, 3, 1, 'system', NOW()),
(29, 3, 20, 'system', NOW()),
(30, 3, 21, 'system', NOW()),
(31, 3, 22, 'system', NOW()),
(32, 3, 23, 'system', NOW()),
(33, 3, 24, 'system', NOW()),
(34, 3, 25, 'system', NOW());

-- 审计员{实体B}权限（仅查看）
INSERT INTO {table_prefix}_{entity_b}_{entity_c} (id, {entity_b}_id, {entity_c}_id, created_by, created_at) VALUES
(35, 4, 1, 'system', NOW()),
(36, 4, 2, 'system', NOW()),
(37, 4, 3, 'system', NOW()),
(38, 4, 10, 'system', NOW()),
(39, 4, 11, 'system', NOW()),
(40, 4, 20, 'system', NOW()),
(41, 4, 21, 'system', NOW()),
(42, 4, 22, 'system', NOW());

-- 普通{实体A}{实体B}权限（仅查看{模块1}列表）
INSERT INTO {table_prefix}_{entity_b}_{entity_c} (id, {entity_b}_id, {entity_c}_id, created_by, created_at) VALUES
(43, 5, 2, 'system', NOW()),
(44, 5, 3, 'system', NOW());

-- 重置自增起始值
ALTER TABLE {table_prefix}_{entity_b}_{entity_c} AUTO_INCREMENT = 200;

-- ========================================================
-- 6. 初始化配置数据（配置数据）
-- ========================================================

-- 6.1 系统配置表（如果存在）
-- INSERT INTO {table_prefix}_config (config_key, config_value, description) VALUES
-- ('{config_key_1}', '{config_value_1}', '{配置说明1}'),
-- ('{config_key_2}', '{config_value_2}', '{配置说明2}');

-- 6.2 字典数据表（如果存在）
-- INSERT INTO {table_prefix}_dict (dict_type, dict_code, dict_value, sort_order) VALUES
-- ('{dict_type_1}', '{code_1}', '{value_1}', 1),
-- ('{dict_type_1}', '{code_2}', '{value_2}', 2),
-- ('{dict_type_2}', '{code_1}', '{value_1}', 1);

-- ========================================================
-- 7. 验证初始化数据
-- ========================================================

-- 验证{实体A}数据
SELECT '{实体A}数据' as check_item, COUNT(*) as count FROM {table_prefix}_{entity_a}
UNION ALL
SELECT '{实体B}数据', COUNT(*) FROM {table_prefix}_{entity_b}
UNION ALL
SELECT '{实体C}数据', COUNT(*) FROM {table_prefix}_{entity_c}
UNION ALL
SELECT '{实体A}与{实体B}关联', COUNT(*) FROM {table_prefix}_{entity_a}_{entity_b}
UNION ALL
SELECT '{实体B}与{实体C}关联', COUNT(*) FROM {table_prefix}_{entity_b}_{entity_c};

-- 验证超级管理员{实体C}
SELECT 
    a.{code_field} AS {entity_a}_{code_field},
    b.{name_field} AS {entity_b}_{name_field},
    COUNT(DISTINCT bc.{entity_c}_id) as {entity_c}_count
FROM {table_prefix}_{entity_a} a
INNER JOIN {table_prefix}_{entity_a}_{entity_b} ab ON a.id = ab.{entity_a}_id
INNER JOIN {table_prefix}_{entity_b} b ON ab.{entity_b}_id = b.id
INNER JOIN {table_prefix}_{entity_b}_{entity_c} bc ON b.id = bc.{entity_b}_id
WHERE a.{code_field} = 'admin'
GROUP BY a.{code_field}, b.{name_field};

-- ========================================================
-- 恢复外键检查
-- ========================================================
SET FOREIGN_KEY_CHECKS = 1;

-- ========================================================
-- 脚本执行完成
-- ========================================================
SELECT '{项目名称} 初始化数据完成' AS message;

-- ========================================================
-- 附录：密码生成说明
-- ========================================================
-- 
-- 密码使用 BCrypt 算法加密，强度因子为 10
-- 
-- 示例密码及加密结果：
-- 明文: {password}
-- 密文: $2a$10$N.zmdr9k7uOCQb376NoUnuTJ8iAt6Z5EHsM8lE9lBOsl7iAt6Z5EO
--
-- Java 代码生成示例：
-- BCryptPasswordEncoder encoder = new BCryptPasswordEncoder(10);
-- String encodedPassword = encoder.encode("{password}");
--
-- 在线生成工具（仅用于测试）：
-- https://www.bcrypt.fr/
--
-- ========================================================
