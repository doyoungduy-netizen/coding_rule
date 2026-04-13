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
  - 仅负责接收请求、参数校验、调用 Service 层、封装统一响应结果。
  - 禁止包含业务逻辑。
  - 路径定义需清晰，使用 `@RestController` 或 `@Controller`。
- **Service 层**: 
  - 包含核心业务逻辑。
  - 接口与实现分离 (`UserService` vs `UserServiceImpl`)。
  - 事务控制 (`@Transactional`) 应加在 Service 实现类的方法上。
- **Repository/Dao 层**: 
  - 仅负责数据持久化操作。
  - 使用 Spring Data JPA 或 MyBatis/MyBatis-Plus。
  - 禁止在 DAO 层进行复杂业务计算。
- **Entity/DO 层**: 
  - 对应数据库表结构，不包含业务逻辑。
  - 使用 Lombok (`@Data`, `@Builder` 等) 简化代码。
- **DTO/BEAN 层**: 
  - **DTO (Data Transfer Object)**: 用于服务间或前后端数据传输，严禁直接使用 Entity 作为接口返回值或参数。
  - **BEAN (POJO)**: 只有属性及属性GETTER SETTER 方法的值对象。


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
