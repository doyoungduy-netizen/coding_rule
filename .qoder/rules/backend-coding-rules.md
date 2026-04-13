---
trigger: always_on
---
# 后端编码规则 (Backend Coding Rules)
本规则基于当前工作空间中的代码实践提取，旨在指导 AI Agent 生成符合项目规范的后端代码。

## 1. 技术栈与基础规范
- **语言**: Java (主要版本参考项目中 `pom.xml` 或 `build.gradle`，通常为 Java 8/11/17+)。
- **构建工具**: Maven 或 Gradle (根据项目根目录配置文件确定)。
- **框架**: Spring Boot 为核心框架。
- **代码风格**: 遵循阿里巴巴 Java 开发手册或 Google Java Style Guide。
  - 类名使用 `UpperCamelCase`。
  - 方法名和变量名使用 `lowerCamelCase`。
  - 常量名使用 `UPPER_CASE` 并用下划线分隔。
  - 缩进使用 4 个空格，禁止使用 Tab。

## 2. 分层架构规范
代码必须严格遵循分层架构，禁止跨层调用（除特殊工具类外）：
- **Controller 层**: 
  - **职责**: 仅负责接收请求、参数校验、调用 Service 层、封装统一响应结果。
  - **禁止**: 禁止包含业务逻辑，禁止直接操作数据库。
  - **注解规范**:
    - 使用 `@RestController` 定义 RESTful 接口
    - 使用 `@RequestMapping`/`@PostMapping`/`@GetMapping` 等定义路径
    - 使用 `@Api(tags = "模块描述")` 添加 Swagger 文档说明
    - 使用 `@ApiOperation(value = "接口名称", notes = "接口说明")` 描述接口
    - **使用 `@Response` 注解**（公司框架特色）：标记在方法上，自动将返回值包装成统一响应格式 `Response<T>`
  - **参数接收**:
    - GET 请求使用 `@RequestParam` 接收参数
    - POST/PUT 请求使用 `@RequestBody` 接收 JSON 对象
    - 路径参数使用 `@PathVariable` 接收
    - **使用 `@Request` 注解**（公司框架特色）：标记在参数前，支持从 JSON 请求体中按 key 提取参数
    - 参数校验使用 `@Valid` 或 `@Validated` 注解
  - **统一响应格式**:
    - 使用公司框架的 `Response<T>` 作为统一返回类型
    - 成功响应：`Response.succeed(data)` 或 `Response.succeed(data, msg)`
    - 失败响应：`Response.failed(exception)` 或 `Response.failed(code, msg)`
    - 响应结构：`code`（状态码）, `msg`（信息说明）, `time`（返回时间）, `data`（数据）
  - **异常处理**:
    - 统一由 `CustomExceptionHandler` 处理
    - 业务异常抛出 `BaseException` 或其子类
    - 禁止在 Controller 中 try-catch 业务异常
- **Service 层**: 
  - **职责**: 包含核心业务逻辑，事务控制，数据校验。
  - **接口规范**: 
    - 接口与实现分离 (`UserService` vs `UserServiceImpl`)。
    - 事务控制 (`@Transactional`) 应加在 Service 实现类的方法上。
  - **技术选型**: 
    - 使用 MyBatis-Plus 的 `IService<T>`（推荐）
    - 或继承公司框架的 Service 接口:
      - `BaseService`: 基础 CRUD 服务
      - `EntityService`: 实体对象服务（组合 BaseService + EntityExtendService）
      - `BatchService`: 批量操作服务
      - `WrapperService`: Wrapper 条件查询服务
      - `TreeEntityService`: 树形结构查询服务
      - `LinkEntityComnService`: 关联关系服务
  - **实现类规范**:
    - 使用 `@Service` 注解
    - 使用 `@Primary` 注解（主实现）
    - 继承公司框架的实现类（推荐）:
      - `EntityServiceImpl`: 实体对象服务实现
      - `TreeServiceImpl`: 树形结构服务实现
      - `LinkEntityServiceImpl`: 关联关系服务实现
    - 或继承 `ServiceImpl<M, T>`（MyBatis-Plus）
  - **业务方法规范**:
    - CRUD 方法：`save`, `update`, `remove`, `getById`, `list`, `page`
    - 批量方法：`saveBatch`, `updateBatch`, `removeBatch`
    - 条件查询：`list`, `listOne`, `listCount`, `listPage`
    - 树形操作：`createNode`, `removeNode`, `updateNode`, `getChildren`, `buildTree`
    - 关联操作：`saveLink`, `saveLinks`, `removeLink`, `getLinks`, `getToIds`, `getFromIds`
- **Repository/Dao 层**: 
  - **职责**: 仅负责数据持久化操作。
  - **技术选型**: 
    - 使用 MyBatis-Plus 作为主要 ORM 框架
    - 使用 Spring Data JPA（如项目需要）
  - **接口规范**: 
    - 继承公司框架的 Repository 接口（推荐）:
      - `BaseRepository`: 基础 CRUD 操作
      - `WrapperRepository`: Wrapper 条件查询
      - `BatchRepository`: 批量操作
      - `TreeEntityRepository`: 树形结构操作
    - 或使用 MyBatis-Plus 的 `BaseMapper<T>`
  - **禁止**: 禁止在 DAO 层进行复杂业务计算
  - **批量操作**: 实现批量插入、更新、删除方法
  - **Service 层封装**: 
    - 继承公司框架的 Service 接口（推荐）:
      - `BaseService`: 基础 CRUD 服务
      - `BatchService`: 批量操作服务
      - `WrapperService`: Wrapper 条件查询服务
      - `TreeEntityService`: 树形结构查询服务
    - 或使用 MyBatis-Plus 的 `IService<T>`
- **Entity/DO 层**: 
  - **职责**: 对应数据库表结构，不包含业务逻辑。
  - **基类选择**（公司框架特色）:
    - **Entity**: 最基础的实体类，仅包含 `id` 字段（雪花算法生成）
    - **BaseEntity**: 继承 Entity，增加 `createTime`, `updateTime`（自动填充）
    - **CommonEntity**: 继承 BaseEntity，增加 `creator`, `updator`（审计字段）
    - **CommonDetailEntity**: 继承 CommonEntity，增加 `creatorName`, `updatorName`
    - **TreeEntity**: 树形结构实体，增加 `parentId`, `name`, `sequences`, `children`
  - **注解规范**:
    - `@TableName("table_name")`: 指定表名
    - `@TableId(type = IdType.ASSIGN_ID)`: 主键策略（雪花算法）
    - `@TableField(fill = FieldFill.INSERT)`: 自动填充字段
    - `@TableField(exist = false)`: 非数据库字段
    - `@Redundance(entity = XxxEntity.class, prop = "fieldName")`: 标注冗余字段
  - **Lombok 使用**: 
    - 使用 `@Data` 或 `@Setter`/`@Getter`
    - 使用 `@Builder` 构建复杂对象
    - 使用 `@NoArgsConstructor` 和 `@AllArgsConstructor`
  - **字段规范**:
    - 主键：统一使用 `String id`（雪花算法生成）
    - 时间字段：使用 `Date` 或 `LocalDateTime`
    - 删除标志：使用 `Integer deleted`（0-未删除，1-已删除）
    - 版本号：使用 `Integer version`（乐观锁）
- **DTO/BEAN 层**: 
  - **职责**: 用于服务间或前后端数据传输，严禁直接使用 Entity 作为接口返回值或参数。
  - **基类选择**（公司框架特色）:
    - **IBean**: 基础 Bean 接口，继承 `Serializable`
    - **Bean**: 基础 Bean 实现类，实现 `IBean` 接口
    - **IDto**: DTO 接口，继承 `IBean`
    - **Dto**: DTO 实现类，实现 `IDto` 接口，包含 `id` 字段
  - **分页对象**（公司框架标准）:
    - **PageReq**: 分页请求对象，继承 `PageResp`，实现 `IPage<T>`
      - 包含字段：`pageNum`（当前页）, `pageSize`（每页记录数）, `orders`（排序数组）
    - **PageResp**: 分页响应对象，实现 `IPage<T>` 和 `IBean`
      - 包含字段：`pageNum`, `pageSize`, `total`（总记录数）, `list`（记录列表）, `orders`（排序数组）
      - 自动适配 MyBatis-Plus 的 `IPage` 接口
  - **请求 DTO**:
    - 命名规范：`{ClassName}Req.java`
    - 继承 `Dto` 或 `Bean`（可选）
    - 包含参数校验注解：`@NotBlank`, `@Size`, `@Pattern`, `@NotNull` 等
    - 实现 `Serializable` 接口
    - 使用 Lombok 简化：`@Data`, `@EqualsAndHashCode(callSuper = false)`
    - 添加 Swagger 注解：`@ApiModel`, `@ApiModelProperty`
  - **响应 DTO**:
    - 命名规范：`{ClassName}Rsp.java`
    - 继承 `Dto` 或 `Bean`（可选）
    - 实现 `Serializable` 接口
    - 使用 Lombok 简化
    - 添加 Swagger 注解
    - 敏感字段使用 `@JsonIgnore` 忽略
  - **业务对象 Bean**:
    - 命名规范：`{ClassName}Bean.java`
    - 继承 `Bean` 或实现 `IBean`
    - 仅包含业务属性，无业务逻辑
  - **排序枚举**:
    - 使用公司框架的 `OrderBy` 枚举：`des`, `asc`


## 3. 异常处理规范
- **统一异常处理**: 必须使用 `@ControllerAdvice` + `@ExceptionHandler` 全局捕获异常。
- **自定义异常**: 业务逻辑错误应抛出继承自 `RuntimeException` 的自定义异常（如 `BusinessException`），包含错误码和错误信息。
- **禁止吞掉异常**: 禁止空的 `catch` 块，必须记录日志或重新抛出。
- **日志记录**: 
  - 使用 SLF4J (`log.info`, `log.error` 等)。
  - 异常堆栈必须在 `error` 日志中完整记录。
  - 生产环境禁止打印敏感信息（如密码、完整身份证号）。

## 4. 数据库与持久化规范
- **命名规范**: 表名、字段名使用小写字母和下划线分隔 (`user_info`)。
- **索引优化**: 查询频繁的字段必须建立索引，避免全表扫描。
- **SQL 安全**: 
  - 禁止使用字符串拼接方式构造 SQL，必须使用预编译语句 (PreparedStatement) 或 ORM 框架的参数绑定。
  - 避免 `SELECT *`，只查询需要的字段。
- **事务管理**: 
  - 事务粒度要适中，避免大事务（如在大事务中进行 RPC 调用或耗时操作）。
  - 注意事务失效场景（如自调用、非 public 方法、异常被捕获未抛出等）。

## 5. API 设计规范
- **RESTful 风格**: 
  - 使用标准的 HTTP 动词 (`GET`, `POST`, `PUT`, `DELETE`)。
  - 资源路径使用复数名词 (e.g., `/api/users`)。
- **统一响应格式**: 
  - 所有接口返回统一的包装类，例如 `Result<T>`，包含 `code`, `message`, `data` 字段。
  - 成功状态码通常为 200 或业务定义的 0，失败返回具体错误码。
- **参数校验**: 
  - 使用 `javax.validation` 或 `hibernate-validator` (`@NotNull`, `@Size`, `@Pattern` 等)。
  - Controller 层参数前需加 `@Valid` 或 `@Validated`。

## 6. 安全规范
- **认证授权**: 集成 Spring Security 或 Shiro，关键接口必须鉴权。
- **输入过滤**: 对所有用户输入进行校验和过滤，防止 XSS 和 SQL 注入。
- **敏感数据**: 密码必须加密存储 (BCrypt)，日志中脱敏显示。
- **配置安全**: 数据库密码、密钥等敏感配置禁止硬编码在代码中，必须通过环境变量或配置中心读取。

## 7. 测试规范
- **单元测试**: 
  - 核心业务逻辑必须编写单元测试 (JUnit 5 + Mockito)。
  - 测试覆盖率要求：核心模块行覆盖率 > 80%。
  - 测试类命名规范：`{被测类名}Test.java`。
- **集成测试**: 涉及数据库交互的接口应编写集成测试。

## 8. AI Agent 编码特别指令
- **代码生成**: 
  - 生成代码时，优先复用项目中已有的工具类 (Util)、常量类 (Constants) 和基类 (BaseEntity, BaseController)。
- **模板对齐**: 严格遵循 `project-generator` 和 `module-code-generator` 技能中定义的公司级工程模板。生成的目录结构、配置文件（如 `pom.xml`, `application.yml`）、启动类命名及包路径必须与模板保持一致。
- **脚手架规范**: 新建模块时，自动包含公司标准的依赖管理、父工程引用及统一的版本控制属性。
- **依赖检查**: 
  - 引入新依赖前，先检查 `pom.xml` 或 `build.gradle` 是否已存在类似功能的库，避免重复造轮子。
  - 优先使用公司内部封装的 Starter 或 Common 包，而非直接引入第三方开源库（除非内部包未覆盖）。
- **注释要求**: 
  - 公共方法和复杂逻辑必须编写 JavaDoc。
  - 关键算法步骤需添加行内注释解释“为什么”这样做，而不仅仅是“做什么”。
  - 类头注释需包含作者信息（若模板要求）及创建日期。
- **重构意识**: 
  - 如果发现现有代码有明显异味 (Code Smell) 或违反上述规则，应在生成新代码时顺便提出优化建议或进行小范围重构。
  - 确保新生成的代码符合公司代码扫描工具（如 SonarQube 定制规则集）的标准。
