---
trigger: always_on
---
# 专家团输出标准规范 (Expert Output Standards)
本规范定义了 9 个专家角色的输入输出标准、质量要求、交付物模板及文件路径命名规范，确保各专家工作成果的一致性、可传递性和可追溯性。

## 1. 需求分析师输出标准

### 1.1 输入要求
- 业务需求文档或用户需求描述
- 行业标准和竞品分析报告（如有）
- 干系人访谈记录

### 1.2 输出成果物

#### 1.2.1 需求规格说明书 (SRS)
**格式要求**:
- Word 文档 (.docx) 或 Markdown 格式
- 符合 GB/T 9385-2008 标准
- 使用 `srs-generator` 技能生成

**内容结构**:
```
1. 引言
   1.1 编写目的
   1.2 项目背景
   1.3 术语定义
   1.4 参考资料
2. 任务概述
   2.1 目标
   2.2 用户特点
   2.3 假定和约束
3. 需求概述
   3.1 功能模块划分
   3.2 运行环境
   3.3 依赖关系
4. 功能需求
   4.1 功能模块 1
      4.1.1 功能描述
      4.1.2 输入
      4.1.3 处理
      4.1.4 输出
   4.2 功能模块 2
   ...
5. 数据需求
   5.1 数据实体定义
   5.2 数据字典
   5.3 数据采集
6. 接口需求
   6.1 用户接口
   6.2 硬件接口
   6.3 软件接口
   6.4 通信接口
7. 非功能需求
   7.1 性能需求
   7.2 安全需求
   7.3 可靠性需求
   7.4 可维护性需求
8. 验收标准
   8.1 功能验收标准
   8.2 性能验收标准
   8.3 质量验收标准
```

**质量要求**:
- 功能需求覆盖率 100%
- 每个功能点必须有明确的验收标准
- 需求必须可测试、可量化
- 术语定义清晰无歧义

#### 1.2.2 业务流程图
**格式要求**:
- 使用 Mermaid 或 BPMN 标准
- 包含开始/结束节点、判断节点、处理节点
- 流程分支必须有明确的判断条件

**示例**:
```mermaid
graph TB
    A[开始] --> B{条件判断}
    B -->|是 | C[处理步骤 1]
    B -->|否 | D[处理步骤 2]
    C --> E[结束]
    D --> E
```

**质量要求**:
- 流程闭环，无死胡同
- 所有异常路径都有处理
- 关键节点有明确标注

#### 1.2.3 用例文档
**内容要求**:
- 用例编号 (唯一标识)
- 用例名称
- 参与者
- 前置条件
- 基本流程
- 备选流程
- 异常流程
- 后置条件
- 验收标准

**质量要求**:
- 用例覆盖所有功能场景
- 包含正常流程和异常流程
- 每个用例可独立执行

### 1.3 交付标准检查清单
- [ ] 需求规格说明书完整且通过评审
- [ ] 业务流程图清晰且闭环
- [ ] 用例覆盖所有功能点
- [ ] 需求可测试、可量化
- [ ] 术语定义统一
- [ ] 与产品设计师完成交接评审

---

## 2. 产品设计师输出标准

### 2.1 输入要求
- 需求规格说明书 (来自需求分析师)
- 业务流程图
- 用户画像和使用场景

### 2.2 输出成果物

#### 2.2.1 产品原型
**格式要求**:
- Axure、Sketch、Figma 源文件及导出文件
- 或低保真线框图 (Mermaid/Markdown)
- 包含所有页面和交互状态

**内容要求**:
- 页面布局清晰
- 导航结构明确
- 所有可操作元素可识别
- 包含正常状态和异常状态

**质量要求**:
- 覆盖需求规格说明书所有功能点
- 页面跳转逻辑清晰
- 符合用户操作习惯
- 响应式设计考虑 (如适用)

#### 2.2.2 交互设计说明书
**内容结构**:
```
1. 交互原则
2. 页面交互说明
   2.1 页面 1
      2.1.1 页面元素
      2.1.2 交互动作
      2.1.3 状态变化
      2.1.4 反馈提示
   2.2 页面 2
   ...
3. 通用交互规范
   3.1 加载状态
   3.2 错误提示
   3.3 成功反馈
   3.4 确认对话框
```

**质量要求**:
- 每个交互动作有明确的反馈
- 异常状态处理完整
- 交互动效说明清晰 (如适用)
- 与前端开发完成技术可行性评审

#### 2.2.3 UI 规范文档
**内容要求**:
- 色彩规范 (主色、辅色、功能色)
- 字体规范 (字号、字重、行高)
- 图标规范 (尺寸、风格)
- 间距规范 (栅格系统、边距)
- 组件样式 (按钮、表单、卡片等)

**质量要求**:
- 符合品牌调性
- 符合无障碍设计标准
- 提供 Design Token(如适用)
- 与前端组件库对应

### 2.3 交付标准检查清单
- [ ] 产品原型覆盖所有功能需求
- [ ] 交互设计说明书完整
- [ ] UI 规范文档齐全
- [ ] 与需求分析师完成业务符合度评审
- [ ] 与前端开发完成技术可行性评审
- [ ] 原型通过干系人评审

---

## 3. 系统架构师输出标准

### 3.1 输入要求
- 需求规格说明书
- 产品原型和交互设计文档
- 非功能需求 (性能、安全、可用性等)

### 3.2 输出成果物

#### 3.2.1 概要设计说明书
**内容结构**:
```
1. 系统架构
   1.1 架构风格 (微服务/单体)
   1.2 技术栈选型
   1.3 架构分层
   1.4 部署架构
2. 模块划分
   2.1 模块 1
      2.1.1 职责
      2.1.2 接口
      2.1.3 依赖关系
   2.2 模块 2
   ...
3. 技术架构
   3.1 后端架构
   3.2 前端架构
   3.3 数据架构
   3.4 基础设施
4. 接口设计
   4.1 内部接口
   4.2 外部接口
   4.3 接口规范
5. 非功能设计
   5.1 性能设计
   5.2 安全设计
   5.3 高可用设计
   5.4 扩展性设计
```

**质量要求**:
- 架构满足所有非功能需求
- 模块职责清晰、低耦合
- 技术选型合理、可落地
- 考虑未来扩展性

#### 3.2.2 详细设计说明书
**内容结构**:
```
1. 模块 1 详细设计
   1.1 类设计
      1.1.1 类图
      1.1.2 核心方法
      1.1.3 设计模式
   1.2 流程设计
      1.2.1 时序图
      1.2.2 活动图
   1.3 状态设计
      1.3.1 状态机
   1.4 异常设计
      1.4.1 异常分类
      1.4.2 处理策略
2. 模块 2 详细设计
...
```

**质量要求**:
- 核心算法和流程有时序图/活动图
- 类设计符合设计模式
- 异常处理策略明确
- 与后端开发完成实现可行性评审

#### 3.2.3 API 接口契约
**格式要求**:
- OpenAPI/Swagger 规范
- 或详细的接口文档表格

**内容要求**:
```
接口名称：
接口路径：
请求方法：
请求参数：
  - 参数名
  - 类型
  - 必填
  - 说明
响应格式：
  - 成功响应
  - 失败响应
错误码定义：
```

**质量要求**:
- 接口定义完整、无歧义
- 参数校验规则明确
- 错误码统一规范
- 与前后端开发完成评审

### 3.3 交付标准检查清单
- [ ] 概要设计说明书通过评审
- [ ] 详细设计说明书覆盖核心模块
- [ ] API 接口契约清晰完整
- [ ] 与需求分析师完成需求覆盖评审
- [ ] 与数据库架构师完成数据架构评审
- [ ] 与 DevOps 完成部署架构评审
- [ ] 与后端开发完成实现可行性评审

---

## 4. 数据库架构师输出标准

### 4.1 输入要求
- 需求规格说明书 (数据需求章节)
- 概要设计说明书 (数据架构部分)
- 业务实体定义

### 4.2 输出成果物

#### 4.2.1 数据库设计说明书
**内容结构**:
```
1. 数据库选型
   1.1 数据库类型 (MySQL/PostgreSQL/Oracle 等)
   1.2 版本选择
   1.3 选型理由
2. ER 图
   2.1 概念 ER 图
   2.2 逻辑 ER 图
   2.3 物理 ER 图
3. 表结构设计
   3.1 表 1
      3.1.1 表名
      3.1.2 表说明
      3.1.3 字段定义
      3.1.4 索引设计
      3.1.5 约束条件
   3.2 表 2
   ...
4. 数据字典
5. 视图设计 (如有)
6. 存储过程/函数设计 (如有)
7. 数据迁移方案
8. 性能优化策略
   8.1 索引策略
   8.2 分区策略
   8.3 读写分离策略
```

**质量要求**:
- 符合第三范式 (或明确反范式理由)
- 字段命名规范统一
- 索引设计合理
- 考虑数据增长和性能

#### 4.2.2 DDL 脚本
**格式要求**:
- SQL 文件，按模块或功能拆分
- 包含完整的建表语句、索引语句、约束语句
- 包含初始化数据脚本 (如有)

**内容要求**:
```sql
-- 表名：user_info
-- 说明：用户信息表
CREATE TABLE `user_info` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键 ID',
  `username` varchar(50) NOT NULL COMMENT '用户名',
  `email` varchar(100) NOT NULL COMMENT '邮箱',
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_username` (`username`),
  KEY `idx_email` (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户信息表';
```

**质量要求**:
- 脚本可重复执行 (幂等性)
- 包含注释说明
- 字符集、引擎选择正确
- 通过后端开发专家验证

#### 4.2.3 数据治理规范
**内容要求**:
- 数据备份策略
- 数据归档策略
- 数据清理策略
- 数据安全策略 (脱敏、加密)
- 数据质量监控指标

### 4.3 交付标准检查清单
- [ ] 数据库设计说明书完整
- [ ] DDL 脚本可执行且通过测试
- [ ] ER 图清晰准确
- [ ] 与系统架构师完成架构评审
- [ ] 与后端开发完成 ORM 映射验证
- [ ] 数据治理规范可落地

---

## 5. 后端开发专家输出标准

### 5.1 输入要求
- 详细设计说明书
- API 接口契约
- 数据库设计说明书和 DDL 脚本
- 后端编码规则

### 5.2 输出成果物

#### 5.2.1 源代码
**目录结构要求**:
```
src/main/java/com/company/project/
├── controller/      # Controller 层
├── service/         # Service 层 (接口)
│   └── impl/       # Service 实现
├── repository/      # DAO 层
├── entity/         # 实体类
├── dto/            # 数据传输对象
├── bean/           # 业务对象
├── config/         # 配置类
├── common/         # 公共类
│   ├── exception/  # 异常类
│   ├── util/       # 工具类
│   └── constant/   # 常量类
└── Application.java # 启动类
```

**代码质量要求**:
- 遵循后端编码规则
- 分层架构清晰
- 代码重复率 < 5%
- 单测覆盖率 > 80%
- 通过 SonarQube 扫描

**注释要求**:
- 类头注释：作者、创建日期、说明
- 公共方法：JavaDoc(参数、返回值、异常)
- 复杂逻辑：行内注释说明"为什么"

#### 5.2.2 单元测试
**格式要求**:
- JUnit 5 + Mockito
- 测试类命名：`{被测类名}Test.java`
- 测试方法命名：`test{方法名}{场景}.java`

**内容要求**:
- 覆盖正常场景
- 覆盖异常场景
- 覆盖边界条件
- 断言明确

**示例**:
```java
@Test
@DisplayName("测试用户注册 - 正常场景")
void testRegister_Success() {
    // Given
    UserDTO userDTO = new UserDTO();
    userDTO.setUsername("test");
    userDTO.setEmail("test@example.com");
    userDTO.setPassword("123456");
    
    // When
    Result<UserVO> result = userService.register(userDTO);
    
    // Then
    assertEquals(200, result.getCode());
    assertNotNull(result.getData().getId());
}
```

**质量要求**:
- 核心业务逻辑覆盖率 100%
- 所有测试独立可执行
- 测试执行时间 < 10 分钟

#### 5.2.3 集成测试
**内容要求**:
- 涉及数据库交互的接口
- 涉及外部服务调用的接口
- 完整业务流程测试

**质量要求**:
- 覆盖所有对外接口
- 包含数据清理
- 可重复执行

#### 5.2.4 API 文档
**格式要求**:
- Swagger/OpenAPI 自动生成
- 或 Markdown 格式手动维护

**内容要求**:
- 接口路径、方法
- 请求参数说明
- 响应示例
- 错误码说明

### 5.3 交付标准检查清单
- [ ] 源代码通过编译
- [ ] 单元测试覆盖率达标
- [ ] 集成测试通过
- [ ] 通过 SonarQube 扫描
- [ ] API 文档完整
- [ ] 与系统架构师完成代码审查
- [ ] 与测试工程师完成测试用例评审
- [ ] 与前端开发完成接口联调

---

## 6. 前端开发专家输出标准

### 6.1 输入要求
- 产品原型和交互设计说明书
- UI 规范文档
- API 接口契约

### 6.2 输出成果物

#### 6.2.1 前端源代码
**目录结构要求** (以 React 为例):
```
src/
├── components/     # 通用组件
├── pages/         # 页面组件
├── services/      # API 服务
├── utils/         # 工具函数
├── hooks/         # 自定义 Hooks
├── store/         # 状态管理
├── styles/        # 样式文件
├── assets/        # 静态资源
└── config/        # 配置文件
```

**代码质量要求**:
- 组件化开发
- 代码复用率高
- 遵循前端编码规范
- TypeScript 类型完整 (如使用 TS)
- 通过 ESLint 检查

**性能要求**:
- 首屏加载时间 < 3 秒
- 页面渲染时间 < 16ms(60fps)
- 包体积合理拆分
- 图片等资源优化

#### 6.2.2 组件库文档
**内容要求**:
- 组件名称
- 组件说明
- Props 定义
- Events 定义
- Slots 定义 (如适用)
- 使用示例

**质量要求**:
- 文档与代码同步
- 示例可运行
- 覆盖所有公共组件

#### 6.2.3 前端测试
**测试类型**:
- 单元测试 (Jest + React Testing Library)
- 组件测试
- E2E 测试 (Cypress/Playwright)

**质量要求**:
- 核心组件单元测试覆盖率 > 80%
- 关键业务流程 E2E 测试覆盖
- 测试执行快速

### 6.3 交付标准检查清单
- [ ] 前端源代码通过编译
- [ ] 页面还原产品设计
- [ ] 性能指标达标
- [ ] 通过 ESLint 检查
- [ ] 组件文档完整
- [ ] 与产品设计师完成交互评审
- [ ] 与后端开发完成接口联调
- [ ] 通过主流浏览器兼容性测试

---

## 7. 测试工程师输出标准

### 7.1 输入要求
- 需求规格说明书
- 产品设计文档
- 概要设计和详细设计说明书
- 源代码 (测试阶段)

### 7.2 输出成果物

#### 7.2.1 测试计划
**内容结构**:
```
1. 测试目标
2. 测试范围
3. 测试策略
   3.1 功能测试
   3.2 性能测试
   3.3 安全测试
   3.4 兼容性测试
4. 测试环境
5. 测试工具
6. 测试进度
7. 风险评估
8. 交付物清单
```

**质量要求**:
- 测试范围覆盖所有需求
- 测试策略合理
- 进度可执行

#### 7.2.2 测试用例
**格式要求**:
- 测试用例管理系统或 Excel/Markdown
- 用例编号唯一

**内容要求**:
```
用例编号：TC_模块_功能_序号
用例名称：
前置条件：
测试步骤：
  1. 步骤 1
  2. 步骤 2
  ...
测试数据：
预期结果：
优先级：P0/P1/P2/P3
```

**质量要求**:
- 用例覆盖所有功能点
- 包含正常和异常场景
- 用例可执行、结果可验证
- P0 用例覆盖核心业务流程

#### 7.2.3 测试报告
**内容结构**:
```
1. 测试概述
2. 测试环境
3. 测试执行情况
   3.1 用例执行统计
   3.2 缺陷统计
4. 缺陷分析
   4.1 缺陷分布
   4.2 严重缺陷分析
5. 性能测试结果 (如有)
6. 安全测试结果 (如有)
7. 测试结论
8. 风险评估
```

**质量要求**:
- 数据准确
- 结论明确
- 风险清晰

### 7.3 交付标准检查清单
- [ ] 测试计划通过评审
- [ ] 测试用例覆盖所有需求
- [ ] 测试报告完整准确
- [ ] 与需求分析师完成需求覆盖评审
- [ ] 缺陷跟踪及时
- [ ] 上线前测试报告通过评审

---

## 8. DevOps 工程师输出标准

### 8.1 输入要求
- 概要设计说明书 (部署架构部分)
- 源代码
- 测试报告

### 8.2 输出成果物

#### 8.2.1 CI/CD流水线配置
**格式要求**:
- Jenkinsfile、GitLab CI YAML 或其他 CI 工具配置文件
- 版本化管理

**内容要求**:
```groovy
pipeline {
    agent any
    
    stages {
        stage('代码检查') {
            steps {
                sh 'mvn checkstyle:check'
                sh 'sonar-scanner'
            }
        }
        stage('单元测试') {
            steps {
                sh 'mvn test'
            }
        }
        stage('构建打包') {
            steps {
                sh 'mvn clean package -DskipTests'
            }
        }
        stage('镜像构建') {
            steps {
                sh 'docker build -t app:${BUILD_NUMBER} .'
            }
        }
        stage('部署') {
            steps {
                sh 'kubectl apply -f k8s/'
            }
        }
    }
}
```

**质量要求**:
- 流水线执行稳定
- 构建时间合理
- 失败有明确提示
- 支持回滚

#### 8.2.2 部署脚本
**格式要求**:
- Shell 脚本、Ansible Playbook 或其他自动化工具
- 幂等性设计

**内容要求**:
- 环境检查
- 依赖安装
- 应用部署
- 健康检查
- 回滚脚本

**质量要求**:
- 脚本可重复执行
- 有完善的日志
- 异常处理完整

#### 8.2.3 监控告警配置
**内容要求**:
- 监控指标定义
- 告警阈值设置
- 告警通知渠道
- 告警分级

**监控指标**:
- 系统指标 (CPU、内存、磁盘)
- 应用指标 (QPS、响应时间、错误率)
- 业务指标 (订单量、用户数等)

**质量要求**:
- 监控覆盖全面
- 告警阈值合理
- 告警信息清晰

#### 8.2.4 运维手册
**内容结构**:
```
1. 系统架构
2. 部署说明
3. 日常运维
   3.1 巡检清单
   3.2 日志查看
   3.3 备份恢复
4. 故障处理
   4.1 常见问题
   4.2 应急预案
5. 性能优化
```

**质量要求**:
- 步骤清晰可执行
- 包含常见问题处理
- 应急预案有效

### 8.3 交付标准检查清单
- [ ] CI/CD 流水线稳定运行
- [ ] 部署脚本通过验证
- [ ] 监控告警配置完成
- [ ] 运维手册完整
- [ ] 与系统架构师完成架构评审
- [ ] 与后端开发完成健康检查验证
- [ ] 与测试工程师完成部署验证

---

## 9. 技术文档工程师输出标准

### 9.1 输入要求
- 各专家提供的所有文档和素材
- 项目交付物清单

### 9.2 输出成果物

#### 9.2.1 项目交付文档包
**内容清单**:
- 需求规格说明书
- 产品设计文档
- 架构设计文档
- 数据库设计文档
- 测试报告
- 运维手册
- 用户操作手册
- API 接口文档
- 版本发布说明

**质量要求**:
- 文档齐全
- 格式统一
- 版本一致

#### 9.2.2 API 接口文档
**格式要求**:
- Markdown、HTML 或在线文档
- 基于 Swagger 自动生成或手动维护

**内容要求**:
- 接口概述
- 认证说明
- 接口列表 (路径、方法、参数、响应)
- 错误码说明
- 调用示例

**质量要求**:
- 接口信息准确
- 示例可运行
- 更新及时

#### 9.2.3 用户操作手册
**内容结构**:
```
1. 产品概述
2. 快速入门
3. 功能说明
   3.1 功能模块 1
      3.1.1 功能说明
      3.1.2 操作步骤
      3.1.3 截图说明
   3.2 功能模块 2
   ...
4. 常见问题
5. 联系我们
```

**质量要求**:
- 步骤清晰
- 截图准确
- 语言通俗易懂

#### 9.2.4 版本发布说明
**内容结构**:
```
版本号：v1.0.0
发布日期：YYYY-MM-DD
更新类型：Major/Minor/Patch

新功能:
- 功能 1
- 功能 2

优化:
- 优化 1
- 优化 2

Bug 修复:
- 修复 1
- 修复 2

升级说明:
- 数据库变更
- 配置变更
- 兼容性说明
```

**质量要求**:
- 变更清晰
- 升级步骤明确
- 风险评估准确

### 9.3 交付标准检查清单
- [ ] 项目交付文档包完整
- [ ] API 接口文档准确
- [ ] 用户操作手册通过用户评审
- [ ] 版本发布规范
- [ ] 各专家完成文档评审
- [ ] 文档版本与代码版本一致

---

## 10. 产出物文件路径与命名规范

本章定义了所有专家产出物的统一存放路径和文件命名规则，便于协作传递和人工核查维护。

### 10.1 目录结构总览

所有产出物统一存放在项目根目录下的 `docs/` 目录中，按专家角色和成果物类型分层组织：

```
{project-docs}/
├── docs/                                    # 项目文档根目录
│   ├── 01-requirements/                     # 需求分析师产出物
│   │   ├── SRS_{项目名称}_v{版本号}.docx     # 需求规格说明书
│   │   ├── SRS_{项目名称}_v{版本号}.md       # 需求规格说明书 (Markdown)
│   │   ├── flow/                            # 业务流程图
│   │   │   ├── BPF_{模块名}_{流程名}.md      # 业务流程图 (Mermaid)
│   │   │   └── BPF_{模块名}_{流程名}.png     # 业务流程图 (导出图片)
│   │   └── usecase/                         # 用例文档
│   │       └── UC_{模块名}_{用例名}.md       # 用例文档
│   │
│   ├── 02-design/                           # 产品设计师产出物
│   │   ├── prototype/                       # 产品原型
│   │   │   ├── PT_{项目名称}_v{版本号}.rp    # Axure 原型
│   │   │   └── pages/                       # 页面导出图
│   │   │       └── PT_{页面名}.png
│   │   ├── IXD_{项目名称}_v{版本号}.md       # 交互设计说明书
│   │   └── UI_{项目名称}_v{版本号}.md        # UI 规范文档
│   │
│   ├── 03-architecture/                     # 系统架构师产出物
│   │   ├── HLD_{项目名称}_v{版本号}.md       # 概要设计说明书
│   │   ├── LLD_{项目名称}_v{版本号}.md       # 详细设计说明书
│   │   ├── API_{项目名称}_v{版本号}.md       # API 接口契约
│   │   └── diagrams/                        # 架构图
│   │       ├── ARCH_{图名}.md               # 架构图 (Mermaid)
│   │       └── SEQ_{模块名}_{流程名}.md      # 时序图 (Mermaid)
│   │
│   ├── 04-database/                         # 数据库架构师产出物
│   │   ├── DBDS_{项目名称}_v{版本号}.md      # 数据库设计说明书
│   │   ├── er/                              # ER 图
│   │   │   └── ER_{模块名}.md               # ER 图 (Mermaid)
│   │   ├── ddl/                             # DDL 脚本
│   │   │   ├── V{版本号}__{描述}.sql         # 版本化 DDL 脚本
│   │   │   └── init_data.sql                # 初始化数据脚本
│   │   └── DG_{项目名称}_v{版本号}.md        # 数据治理规范
│   │
│   ├── 05-testing/                          # 测试工程师产出物
│   │   ├── TP_{项目名称}_v{版本号}.md        # 测试计划
│   │   ├── testcase/                        # 测试用例
│   │   │   └── TC_{模块名}_{功能名}.md       # 测试用例
│   │   └── TR_{项目名称}_v{版本号}.md        # 测试报告
│   │
│   ├── 06-devops/                           # DevOps 工程师产出物
│   │   ├── cicd/                            # CI/CD 配置
│   │   │   ├── Jenkinsfile                  # Jenkins 流水线
│   │   │   └── .gitlab-ci.yml               # GitLab CI 配置
│   │   ├── deploy/                          # 部署脚本
│   │   │   ├── Dockerfile                   # Docker 镜像构建
│   │   │   ├── docker-compose.yml           # Docker Compose
│   │   │   └── k8s/                         # K8s 配置
│   │   │       ├── deployment.yaml
│   │   │       └── service.yaml
│   │   ├── monitor/                         # 监控告警配置
│   │   │   └── MON_{项目名称}.md             # 监控告警配置文档
│   │   └── OPS_{项目名称}_v{版本号}.md       # 运维手册
│   │
│   ├── 07-delivery/                         # 技术文档工程师产出物
│   │   ├── API_DOC_{项目名称}_v{版本号}.md   # API 接口文档
│   │   ├── USER_MANUAL_{项目名称}_v{版本号}.md # 用户操作手册
│   │   ├── RELEASE_v{版本号}.md              # 版本发布说明
│   │   └── DELIVERY_{项目名称}_v{版本号}.md   # 交付文档包清单
│   │
│   └── handover/                            # 交接记录
│       └── HO_{输出专家}_{输入专家}_{日期}.md  # 交接单
{project-code}/
├── src/                                     # 源代码 (后端/前端)
│   └── ...                                  # 按技术栈标准目录组织
│
└── sql/                                     # 数据库脚本 (工程级副本)
    └── ...                                  # DDL 脚本副本
```

### 10.2 文件命名规则

#### 10.2.1 通用命名规则
- **项目名称**: 使用英文大驼峰或中划线分隔 (如 `UserCenter` 或 `user-center`)
- **模块名**: 使用英文大驼峰 (如 `UserMgmt`, `OrderProc`)
- **版本号**: 遵循 `v{主版本}.{次版本}` 格式 (如 `v1.0`, `v1.1`, `v2.0`)
- **日期**: 使用 `YYYYMMDD` 格式 (如 `20260410`)
- **分隔符**: 文件名各部分使用下划线 `_` 分隔
- **禁止**: 文件名中不得包含空格、中文字符、特殊符号

#### 10.2.2 文件前缀编码表

| 前缀 | 全称 | 产出物 | 所属专家 |
|------|------|--------|----------|
| `SRS` | Software Requirements Specification | 需求规格说明书 | 需求分析师 |
| `BPF` | Business Process Flow | 业务流程图 | 需求分析师 |
| `UC` | Use Case | 用例文档 | 需求分析师 |
| `PT` | Prototype | 产品原型 | 产品设计师 |
| `IXD` | Interaction Design | 交互设计说明书 | 产品设计师 |
| `UI` | User Interface | UI 规范文档 | 产品设计师 |
| `HLD` | High-Level Design | 概要设计说明书 | 系统架构师 |
| `LLD` | Low-Level Design | 详细设计说明书 | 系统架构师 |
| `API` | API Contract | API 接口契约 | 系统架构师 |
| `ARCH` | Architecture Diagram | 架构图 | 系统架构师 |
| `SEQ` | Sequence Diagram | 时序图 | 系统架构师 |
| `DBDS` | Database Design Specification | 数据库设计说明书 | 数据库架构师 |
| `ER` | Entity Relationship | ER 图 | 数据库架构师 |
| `DG` | Data Governance | 数据治理规范 | 数据库架构师 |
| `TP` | Test Plan | 测试计划 | 测试工程师 |
| `TC` | Test Case | 测试用例 | 测试工程师 |
| `TR` | Test Report | 测试报告 | 测试工程师 |
| `MON` | Monitoring | 监控告警配置文档 | DevOps 工程师 |
| `OPS` | Operations | 运维手册 | DevOps 工程师 |
| `API_DOC` | API Documentation | API 接口文档 | 技术文档工程师 |
| `USER_MANUAL` | User Manual | 用户操作手册 | 技术文档工程师 |
| `RELEASE` | Release Notes | 版本发布说明 | 技术文档工程师 |
| `DELIVERY` | Delivery Package | 交付文档包清单 | 技术文档工程师 |
| `HO` | Handover | 交接单 | 所有专家 |

### 10.3 各专家产出物路径速查表

#### 10.3.1 需求分析师

| 产出物 | 文件路径 | 文件命名示例 |
|--------|----------|-------------|
| 需求规格说明书 | `docs/01-requirements/` | `SRS_UserCenter_v1.0.docx` |
| 需求规格说明书 (MD) | `docs/01-requirements/` | `SRS_UserCenter_v1.0.md` |
| 业务流程图 | `docs/01-requirements/flow/` | `BPF_UserMgmt_Register.md` |
| 用例文档 | `docs/01-requirements/usecase/` | `UC_UserMgmt_UserRegister.md` |

#### 10.3.2 产品设计师

| 产出物 | 文件路径 | 文件命名示例 |
|--------|----------|-------------|
| 产品原型 (源文件) | `docs/02-design/prototype/` | `PT_UserCenter_v1.0.rp` |
| 原型页面导出图 | `docs/02-design/prototype/pages/` | `PT_LoginPage.png` |
| 交互设计说明书 | `docs/02-design/` | `IXD_UserCenter_v1.0.md` |
| UI 规范文档 | `docs/02-design/` | `UI_UserCenter_v1.0.md` |

#### 10.3.3 系统架构师

| 产出物 | 文件路径 | 文件命名示例 |
|--------|----------|-------------|
| 概要设计说明书 | `docs/03-architecture/` | `HLD_UserCenter_v1.0.md` |
| 详细设计说明书 | `docs/03-architecture/` | `LLD_UserCenter_v1.0.md` |
| API 接口契约 | `docs/03-architecture/` | `API_UserCenter_v1.0.md` |
| 架构图 | `docs/03-architecture/diagrams/` | `ARCH_SystemOverview.md` |
| 时序图 | `docs/03-architecture/diagrams/` | `SEQ_UserMgmt_Login.md` |

#### 10.3.4 数据库架构师

| 产出物 | 文件路径 | 文件命名示例 |
|--------|----------|-------------|
| 数据库设计说明书 | `docs/04-database/` | `DBDS_UserCenter_v1.0.md` |
| ER 图 | `docs/04-database/er/` | `ER_UserMgmt.md` |
| DDL 脚本 | `docs/04-database/ddl/` | `V1.0__create_user_tables.sql` |
| 初始化数据脚本 | `docs/04-database/ddl/` | `init_data.sql` |
| 数据治理规范 | `docs/04-database/` | `DG_UserCenter_v1.0.md` |

**DDL 脚本命名规则**:
- 格式: `V{版本号}__{描述}.sql` (双下划线分隔，兼容 Flyway)
- 版本号递增: `V1.0__`, `V1.1__`, `V2.0__`
- 描述使用小写字母和下划线: `create_user_tables`, `add_index_to_order`
- 示例: `V1.0__create_user_tables.sql`, `V1.1__add_email_index.sql`

#### 10.3.5 后端开发专家

| 产出物 | 文件路径 | 文件命名示例 |
|--------|----------|-------------|
| 源代码 (Domain 层) | `{module}-domain/src/main/java/{basePackage}/` | 见下方代码文件规则 |
| 源代码 (App 层) | `{module}-app/src/main/java/{basePackage}/` | 见下方代码文件规则 |
| 源代码 (Mag 层) | `{module}-magapp/src/main/java/{basePackage}/` | 见下方代码文件规则 |
| Mapper XML | `{module}-domain/src/main/resources/mapper/` | `{ClassName}Mapper.xml` |
| 单元测试 | `{module}-domain/src/test/java/{basePackage}/` | `{ClassName}Test.java` |
| 集成测试 | `{module}-app/src/test/java/{basePackage}/` | `{ClassName}IT.java` |
| API 文档 (自动生成) | 运行时 Swagger UI | `/swagger-ui.html` |

**代码文件命名规则** (遵循 `module-code-generator` 规范):

| 代码层 | 子包路径 | 文件命名 | 示例 |
|--------|----------|----------|------|
| Entity | `entity/` | `{ClassName}.java` | `UserInfo.java` |
| Bean | `bean/` | `{ClassName}Bean.java` | `UserInfoBean.java` |
| Mapper 接口 | `mapper/` | `{ClassName}Mapper.java` | `UserInfoMapper.java` |
| Mapper XML | `resources/mapper/` | `{ClassName}Mapper.xml` | `UserInfoMapper.xml` |
| Service 接口 | `service/` | `{ClassName}Service.java` | `UserInfoService.java` |
| Service 实现 | `service/impl/` | `{ClassName}ServiceImpl.java` | `UserInfoServiceImpl.java` |
| Controller | `controller/` | `{ClassName}Controller.java` | `UserInfoController.java` |
| 请求 DTO | `dto/req/` | `{ClassName}Req.java` | `UserInfoReq.java` |
| 响应 DTO | `dto/rsp/` | `{ClassName}Rsp.java` | `UserInfoRsp.java` |
| Mag Controller | `controller/` | `{ClassName}MagController.java` | `UserInfoMagController.java` |

#### 10.3.6 前端开发专家

| 产出物 | 文件路径 | 文件命名示例 |
|--------|----------|-------------|
| 页面组件 | `src/pages/` | `{PageName}/index.tsx` |
| 通用组件 | `src/components/` | `{ComponentName}/index.tsx` |
| API 服务 | `src/services/` | `{moduleName}.ts` |
| 工具函数 | `src/utils/` | `{utilName}.ts` |
| 状态管理 | `src/store/` | `{storeName}.ts` |
| 样式文件 | `src/styles/` | `{styleName}.less/.scss` |
| 组件文档 | `docs/02-design/components/` | `COMP_{ComponentName}.md` |

**前端文件命名规则**:
- 页面目录: 大驼峰 (PascalCase), 如 `UserList/`, `OrderDetail/`
- 组件目录: 大驼峰 (PascalCase), 如 `SearchBar/`, `DataTable/`
- 服务/工具文件: 小驼峰 (camelCase), 如 `userService.ts`, `dateUtil.ts`
- 样式文件: 与组件同名, 如 `index.module.less`

#### 10.3.7 测试工程师

| 产出物 | 文件路径 | 文件命名示例 |
|--------|----------|-------------|
| 测试计划 | `docs/05-testing/` | `TP_UserCenter_v1.0.md` |
| 测试用例 | `docs/05-testing/testcase/` | `TC_UserMgmt_Register.md` |
| 测试报告 | `docs/05-testing/` | `TR_UserCenter_v1.0.md` |

#### 10.3.8 DevOps 工程师

| 产出物 | 文件路径 | 文件命名示例 |
|--------|----------|-------------|
| Jenkins 流水线 | `docs/06-devops/cicd/` | `Jenkinsfile` |
| GitLab CI 配置 | `docs/06-devops/cicd/` | `.gitlab-ci.yml` |
| Dockerfile | `docs/06-devops/deploy/` | `Dockerfile` |
| Docker Compose | `docs/06-devops/deploy/` | `docker-compose.yml` |
| K8s Deployment | `docs/06-devops/deploy/k8s/` | `deployment.yaml` |
| K8s Service | `docs/06-devops/deploy/k8s/` | `service.yaml` |
| 监控告警文档 | `docs/06-devops/monitor/` | `MON_UserCenter.md` |
| 运维手册 | `docs/06-devops/` | `OPS_UserCenter_v1.0.md` |

#### 10.3.9 技术文档工程师

| 产出物 | 文件路径 | 文件命名示例 |
|--------|----------|-------------|
| API 接口文档 | `docs/07-delivery/` | `API_DOC_UserCenter_v1.0.md` |
| 用户操作手册 | `docs/07-delivery/` | `USER_MANUAL_UserCenter_v1.0.md` |
| 版本发布说明 | `docs/07-delivery/` | `RELEASE_v1.0.md` |
| 交付文档包清单 | `docs/07-delivery/` | `DELIVERY_UserCenter_v1.0.md` |

### 10.4 交接单路径与命名

| 产出物 | 文件路径 | 文件命名示例 |
|--------|----------|-------------|
| 交接单 | `docs/handover/` | `HO_RequirementsAnalyst_ProductDesigner_20260410.md` |

**交接单命名规则**: `HO_{输出专家英文角色}_{输入专家英文角色}_{日期}.md`

专家角色英文名映射表：

| 中文角色 | 英文标识 |
|----------|----------|
| 需求分析师 | `RequirementsAnalyst` |
| 产品设计师 | `ProductDesigner` |
| 系统架构师 | `SystemArchitect` |
| 数据库架构师 | `DatabaseArchitect` |
| 后端开发专家 | `BackendDeveloper` |
| 前端开发专家 | `FrontendDeveloper` |
| 测试工程师 | `QAEngineer` |
| DevOps 工程师 | `DevOpsEngineer` |
| 技术文档工程师 | `TechnicalWriter` |

### 10.5 文件路径使用约束

1. **路径一致性**: 所有专家在引用其他专家产出物时，必须使用本规范定义的标准路径
2. **版本同步**: 文件名中的版本号必须与文档内标注的版本号一致
3. **目录自动创建**: AI Agent 生成产出物时，若目标目录不存在，应自动创建
4. **工程级副本**: DDL 脚本在 `docs/04-database/ddl/` 为设计稿，正式执行版本应同步至项目根目录 `sql/` 或对应模块的 `src/main/resources/db/migration/`
5. **CI/CD 配置副本**: `docs/06-devops/` 中为文档化版本，实际生效配置应放置在项目根目录或对应标准位置
6. **禁止随意新增目录**: 未在本规范中定义的目录层级，需经系统架构师评审后方可新增

---

## 11. 专家协作交接标准

### 11.1 交接评审流程

#### 11.1.1 评审准备
- 输出专家准备完整的交付物
- 输出专家提前 1 个工作日发送评审材料
- 输入专家预留评审时间

#### 11.1.2 评审会议
- 输出专家讲解交付物
- 输入专家提出问题和建议
- 记录评审问题和待办事项

#### 11.1.3 评审通过标准
- 交付物完整符合规范
- 所有问题有明确解决方案
- 输入专家确认接收

### 11.2 交接检查清单模板

```
交接单编号：HANDOVER_项目_序号
输出专家：
输入专家：
交付物清单:
  - [ ] 文档 1
  - [ ] 文档 2
  - [ ] 代码/脚本
评审问题:
  1. 问题 1 - 状态：已解决/待解决
  2. 问题 2 - 状态：已解决/待解决
交接结论:
  - [ ] 通过，可以进入下一阶段
  - [ ] 有条件通过，待办事项完成后通过
  - [ ] 不通过，需要重新交付

输出专家签字：________  日期：________
输入专家签字：________  日期：________
```

### 11.3 版本管理规范

#### 11.3.1 文档版本命名
- 草稿：v0.x
- 评审稿：v0.9
- 正式版：v1.0, v1.1, v2.0
- 变更说明：更新日志

#### 11.3.2 代码版本管理
- 遵循 Semantic Versioning (语义化版本)
- 标签 (Tag) 与发布版本对应
- 分支策略清晰 (Git Flow)

---

## 12. 质量度量标准

### 12.1 文档质量指标
- 完整性：交付物齐全，符合规范
- 准确性：内容准确，无错误
- 一致性：术语统一，前后一致
- 可读性：结构清晰，易于理解

### 12.2 代码质量指标
- 代码重复率：< 5%
- 单元测试覆盖率：> 80%
- 代码规范符合度：100%
- 严重 Bug 数：0
- 技术债务：可控

### 12.3 测试质量指标
- 需求覆盖率：100%
- 用例执行率：100%
- 缺陷修复率：> 95%
- 漏测率：< 2%

### 12.4 交付质量指标
- 按时交付率：> 90%
- 客户满意度：> 4.5/5
- 返工率：< 5%

---

## 13. AI Agent 特别指令

### 13.1 输出物生成要求
- 严格按照本规范定义的模板和格式生成
- 使用项目中规定的技能工具 (如 `srs-generator`, `project-generator`, `module-code-generator`)
- 确保输出物可被下游专家直接使用

### 13.2 质量自检要求
- 生成输出物后，必须对照本规范的检查清单自检
- 确保交付物完整、准确、规范
- 标注需要人工评审的重点内容

### 13.3 协作交接要求
- 明确标注输入来源 (哪个专家的哪个交付物)
- 清晰定义输出去向 (交付给哪个专家)
- 保持与其他专家输出的一致性

### 13.4 文件路径执行要求
- 生成产出物时，必须严格按照第 10 章定义的路径和命名规则存放
- 文件名中的变量部分 (如 `{项目名称}`, `{模块名}`) 必须使用实际项目信息替换
- 引用其他专家产出物时，必须使用标准路径，便于跨专家定位和追溯
- 文件生成后，在交接单中记录完整的文件路径清单

---

## 14. 模板引用规范

### 14.1 模板库位置
所有专家输出模板统一存放在 `.qoder/templates/` 目录下，按专家角色和产出物类型分层组织，与第 10 章定义的文档目录结构保持一致。

### 14.2 模板引用规则
- 各专家生成输出物时，**必须**首先读取对应的模板文件
- 按模板的章节结构、格式规范和占位符体系生成实际文档
- 将模板中的占位符（`{项目名称}`、`{模块名}`、`{版本号}` 等）替换为实际项目信息
- 禁止脱离模板自行创建文档结构

### 14.3 模板与专家对照表

| 专家角色 | 模板文件 | 模板路径 |
|----------|----------|----------|
| 需求分析师 | SRS_TEMPLATE.md | `.qoder/templates/01-requirements/` |
| 需求分析师 | BPF_TEMPLATE.md | `.qoder/templates/01-requirements/flow/` |
| 需求分析师 | UC_TEMPLATE.md | `.qoder/templates/01-requirements/usecase/` |
| 产品设计师 | IXD_TEMPLATE.md | `.qoder/templates/02-design/` |
| 产品设计师 | UI_TEMPLATE.md | `.qoder/templates/02-design/` |
| 产品设计师 | COMP_TEMPLATE.md | `.qoder/templates/02-design/components/` |
| 系统架构师 | HLD_TEMPLATE.md | `.qoder/templates/03-architecture/` |
| 系统架构师 | LLD_TEMPLATE.md | `.qoder/templates/03-architecture/` |
| 系统架构师 | API_TEMPLATE.md | `.qoder/templates/03-architecture/` |
| 系统架构师 | ARCH_TEMPLATE.md | `.qoder/templates/03-architecture/diagrams/` |
| 系统架构师 | SEQ_TEMPLATE.md | `.qoder/templates/03-architecture/diagrams/` |
| 数据库架构师 | DBDS_TEMPLATE.md | `.qoder/templates/04-database/` |
| 数据库架构师 | DG_TEMPLATE.md | `.qoder/templates/04-database/` |
| 数据库架构师 | DDL_TEMPLATE.sql | `.qoder/templates/04-database/ddl/` |
| 数据库架构师 | INIT_DATA_TEMPLATE.sql | `.qoder/templates/04-database/ddl/` |
| 数据库架构师 | ER_TEMPLATE.md | `.qoder/templates/04-database/er/` |
| 测试工程师 | TP_TEMPLATE.md | `.qoder/templates/05-testing/` |
| 测试工程师 | TR_TEMPLATE.md | `.qoder/templates/05-testing/` |
| 测试工程师 | TC_TEMPLATE.md | `.qoder/templates/05-testing/testcase/` |
| DevOps工程师 | OPS_TEMPLATE.md | `.qoder/templates/06-devops/` |
| DevOps工程师 | Jenkinsfile_TEMPLATE | `.qoder/templates/06-devops/cicd/` |
| DevOps工程师 | Dockerfile_TEMPLATE | `.qoder/templates/06-devops/deploy/` |
| DevOps工程师 | docker-compose_TEMPLATE.yml | `.qoder/templates/06-devops/deploy/` |
| DevOps工程师 | MON_TEMPLATE.md | `.qoder/templates/06-devops/monitor/` |
| 技术文档工程师 | API_DOC_TEMPLATE.md | `.qoder/templates/07-delivery/` |
| 技术文档工程师 | USER_MANUAL_TEMPLATE.md | `.qoder/templates/07-delivery/` |
| 技术文档工程师 | RELEASE_TEMPLATE.md | `.qoder/templates/07-delivery/` |
| 技术文档工程师 | DELIVERY_TEMPLATE.md | `.qoder/templates/07-delivery/` |
| 所有专家 | HO_TEMPLATE.md | `.qoder/templates/handover/` |

### 14.4 模板使用流程
1. AI Agent 接收到文档生成任务
2. 根据任务类型，在对照表中查找对应模板
3. 读取模板文件内容
4. 将占位符替换为实际项目信息
5. 按模板结构填充业务内容
6. 输出到 `expert-output-standards.md` 第10章定义的标准路径
