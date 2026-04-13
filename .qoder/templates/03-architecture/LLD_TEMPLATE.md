# 详细设计说明书

## {项目名称}

**版本**: {版本号}  
**日期**: {日期}  
**作者**: {作者}  
**状态**: 草案

---

> ## 模板使用说明
> 
> 本模板用于创建系统详细设计说明书 (LLD - Low-Level Design)。
> 
> **使用步骤：**
> 1. 替换 `{项目名称}`、`{版本号}`、`{日期}`、`{作者}` 为实际信息
> 2. 根据项目实际情况填写各章节内容
> 3. 删除所有 `<!-- 说明: xxx -->` 注释
> 4. 保留示例条目作为格式参考
> 
> **交付标准：**
> - 核心算法和流程有时序图/活动图
> - 类设计符合设计模式
> - 异常处理策略明确

---

## 文档变更历史

| 版本 | 日期 | 作者 | 变更描述 |
|------|------|------|----------|
| {版本号} | {日期} | {作者} | 初始版本 |

---

## 目录

1. [类设计](#第1章-类设计)
2. [时序图设计](#第2章-时序图设计)
3. [核心算法设计](#第3章-核心算法设计)
4. [设计模式应用](#第4章-设计模式应用)
5. [异常设计](#第5章-异常设计)

---

## 第1章 类设计

### 1.1 核心类图

#### 1.1.1 整体类图

<!-- 在此填写: 使用 Mermaid classDiagram 绘制整体类图 -->

```mermaid
classDiagram
    direction TB
    
    class Entity1 {
        <!-- 在此填写: 实体类1的属性和方法 -->
        +Long id
        +String field1
        +String field2
        +Date createTime
        +Date updateTime
    }
    
    class Entity2 {
        <!-- 在此填写: 实体类2的属性和方法 -->
        +Long id
        +String code
        +String name
        +Integer status
    }
    
    class Entity1Controller {
        <!-- 在此填写: Controller 的方法 -->
        +create(request) Result
        +query(query) PageResult
        +get(id) Result
        +update(id, request) Result
        +delete(id) Result
    }
    
    class IEntity1Service {
        <!-- 在此填写: Service 接口的方法 -->
        +create(dto) Long
        +query(query) IPage
        +get(id) VO
        +update(id, dto) void
        +delete(id) void
    }
    
    class Entity1ServiceImpl {
        <!-- 在此填写: Service 实现的属性和方法 -->
        -Entity1Mapper entity1Mapper
        +create(dto) Long
        +query(query) IPage
        +get(id) VO
        +update(id, dto) void
        +delete(id) void
        -checkUnique(field) void
    }
    
    class Entity1Mapper {
        <!-- 在此填写: Mapper 的方法 -->
        +selectByField(field) Entity1
        +selectPage(page, query) IPage
    }
    
    <!-- 在此填写: 类之间的关系 -->
    Entity1Controller --> IEntity1Service : uses
    IEntity1Service <|.. Entity1ServiceImpl : implements
    Entity1ServiceImpl --> Entity1Mapper : uses
```

### 1.2 实体类设计

#### 1.2.1 实体类1 (Entity1)

<!-- 在此填写: 实体类的代码示例 -->

```java
@Data
@TableName("table_name")
public class Entity1 implements Serializable {
    
    private static final long serialVersionUID = 1L;
    
    @TableId(type = IdType.AUTO)
    private Long id;
    
    <!-- 在此填写: 其他字段 -->
    private String field1;
    
    private String field2;
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
    
    @TableField(fill = FieldFill.INSERT_UPDATE)
    private LocalDateTime updateTime;
}
```

#### 1.2.2 实体类2 (Entity2)

<!-- 在此填写: 另一个实体类的代码示例 -->

```java
@Data
@TableName("table_name2")
public class Entity2 implements Serializable {
    
    private static final long serialVersionUID = 1L;
    
    @TableId(type = IdType.AUTO)
    private Long id;
    
    private String code;
    
    private String name;
    
    private Integer status;
    
    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;
    
    @TableField(fill = FieldFill.INSERT_UPDATE)
    private LocalDateTime updateTime;
}
```

### 1.3 枚举类设计

#### 1.3.1 状态枚举

<!-- 在此填写: 枚举类的代码示例 -->

```java
@Getter
@AllArgsConstructor
public enum EntityStatus {
    
    DISABLED(0, "禁用"),
    ENABLED(1, "启用");
    
    private final int code;
    private final String desc;
    
    public static EntityStatus of(Integer code) {
        if (code == null) {
            return null;
        }
        for (EntityStatus status : values()) {
            if (status.code == code) {
                return status;
            }
        }
        return null;
    }
}
```

### 1.4 服务类核心方法

#### 1.4.1 服务实现核心方法

<!-- 在此填写: Service 实现的核心方法代码示例 -->

```java
@Service
@RequiredArgsConstructor
public class Entity1ServiceImpl implements IEntity1Service {
    
    private final Entity1Mapper entity1Mapper;
    
    @Override
    @Transactional(rollbackFor = Exception.class)
    public Long create(Entity1CreateDTO dto) {
        // 1. 校验唯一性
        checkUnique(dto.getField1());
        
        // 2. 构建实体
        Entity1 entity = new Entity1();
        BeanUtils.copyProperties(dto, entity);
        entity.setStatus(EntityStatus.ENABLED.getCode());
        
        // 3. 保存实体
        entity1Mapper.insert(entity);
        
        return entity.getId();
    }
    
    private void checkUnique(String field) {
        Entity1 exist = entity1Mapper.selectByField(field);
        if (exist != null) {
            throw new BusinessException(ErrorCode.FIELD_EXISTS);
        }
    }
}
```

---

## 第2章 时序图设计

### 2.1 创建流程

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制创建流程时序图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Ctrl as Entity1Controller
    participant Svc as Entity1ServiceImpl
    participant Val as Validator
    participant Mapper as Entity1Mapper
    participant DB as Database
    
    C->>Ctrl: POST /api/v1/{resource}<br/>CreateRequest
    activate Ctrl
    
    Ctrl->>Val: 参数校验
    activate Val
    Val-->>Ctrl: 校验通过
    deactivate Val
    
    Ctrl->>Svc: create(dto)
    activate Svc
    
    Svc->>Svc: checkUnique()
    Svc->>Mapper: selectByField(field)
    activate Mapper
    Mapper->>DB: SELECT
    DB-->>Mapper: null
    Mapper-->>Svc: null
    deactivate Mapper
    
    Svc->>Mapper: insert(entity)
    activate Mapper
    Mapper->>DB: INSERT
    DB-->>Mapper: success
    Mapper-->>Svc: affected=1
    deactivate Mapper
    
    Svc-->>Ctrl: id
    deactivate Svc
    
    Ctrl-->>C: Result.success(id)
    deactivate Ctrl
```

### 2.2 查询流程

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制查询流程时序图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Ctrl as Entity1Controller
    participant Svc as Entity1ServiceImpl
    participant Mapper as Entity1Mapper
    participant DB as Database
    
    C->>Ctrl: GET /api/v1/{resource}<br/>?page=1&size=20
    activate Ctrl
    
    Ctrl->>Svc: query(query)
    activate Svc
    
    Svc->>Svc: new Page<>(page, size)
    
    Svc->>Mapper: selectPage(page, query)
    activate Mapper
    Mapper->>DB: SELECT ... LIMIT ?, ?
    DB-->>Mapper: 列表 + 总数
    Mapper-->>Svc: IPage<Entity1>
    deactivate Mapper
    
    Svc->>Svc: 实体列表转 VO 列表
    
    Svc-->>Ctrl: PageResult<VO>
    deactivate Svc
    
    Ctrl-->>C: Result.success(pageResult)
    deactivate Ctrl
```

### 2.3 修改流程

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制修改流程时序图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Ctrl as Entity1Controller
    participant Svc as Entity1ServiceImpl
    participant Mapper as Entity1Mapper
    participant DB as Database
    
    C->>Ctrl: PUT /api/v1/{resource}/{id}<br/>UpdateRequest
    activate Ctrl
    
    Ctrl->>Svc: update(id, dto)
    activate Svc
    
    Svc->>Mapper: selectById(id)
    activate Mapper
    Mapper->>DB: SELECT
    DB-->>Mapper: Entity1
    Mapper-->>Svc: Entity1
    deactivate Mapper
    
    alt 资源不存在
        Svc-->>Ctrl: throw BusinessException
        Ctrl-->>C: 404 Not Found
    else 资源存在
        Svc->>Mapper: updateById(entity)
        activate Mapper
        Mapper->>DB: UPDATE
        DB-->>Mapper: affected=1
        Mapper-->>Svc: 返回结果
        deactivate Mapper
        
        Svc-->>Ctrl: void
    end
    
    deactivate Svc
    
    Ctrl-->>C: Result.success()
    deactivate Ctrl
```

### 2.4 删除流程

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制删除流程时序图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Ctrl as Entity1Controller
    participant Svc as Entity1ServiceImpl
    participant Mapper as Entity1Mapper
    participant DB as Database
    
    C->>Ctrl: DELETE /api/v1/{resource}/{id}
    activate Ctrl
    
    Ctrl->>Svc: delete(id)
    activate Svc
    
    Svc->>Mapper: selectById(id)
    activate Mapper
    Mapper->>DB: SELECT
    DB-->>Mapper: Entity1
    Mapper-->>Svc: Entity1
    deactivate Mapper
    
    alt 资源不存在
        Svc-->>Ctrl: throw BusinessException
        Ctrl-->>C: 404 Not Found
    else 资源存在
        Svc->>Mapper: deleteById(id)
        activate Mapper
        Mapper->>DB: DELETE
        DB-->>Mapper: affected=1
        Mapper-->>Svc: 返回结果
        deactivate Mapper
        
        Svc-->>Ctrl: void
    end
    
    deactivate Svc
    
    Ctrl-->>C: Result.success()
    deactivate Ctrl
```

---

## 第3章 核心算法设计

### 3.1 算法1名称

#### 3.1.1 算法描述

<!-- 在此填写: 描述算法的功能和用途 -->

#### 3.1.2 算法实现

<!-- 在此填写: 算法的代码实现 -->

```java
/**
 * 算法说明
 * @param param 参数说明
 * @return 返回值说明
 */
public ReturnType algorithmName(ParamType param) {
    // 1. 步骤1
    // 2. 步骤2
    // 3. 步骤3
    return result;
}
```

#### 3.1.3 复杂度分析

<!-- 在此填写: 分析算法的时间和空间复杂度 -->

| 指标 | 复杂度 | 说明 |
|------|--------|------|
| 时间复杂度 | O(n) | <!-- 说明 --> |
| 空间复杂度 | O(n) | <!-- 说明 --> |

### 3.2 算法2名称

#### 3.2.1 算法描述

<!-- 在此填写: 描述算法的功能和用途 -->

#### 3.2.2 算法实现

<!-- 在此填写: 算法的代码实现 -->

```java
/**
 * 算法说明
 */
public void algorithmName2() {
    // 算法实现
}
```

---

## 第4章 设计模式应用

### 4.1 设计模式清单

<!-- 在此填写: 列出系统中使用的设计模式 -->

| 设计模式 | 应用场景 | 实现位置 |
|----------|----------|----------|
| **策略模式** | <!-- 应用场景 --> | <!-- 实现位置 --> |
| **模板方法模式** | 通用 CRUD 操作 | BaseMapper |
| **建造者模式** | 复杂对象构建 | DTO/VO 构建 |
| **单例模式** | <!-- 应用场景 --> | <!-- 实现位置 --> |
| **工厂模式** | 异常创建 | BusinessException |

### 4.2 策略模式

<!-- 在此填写: 描述策略模式的应用 -->

```java
// 策略接口
public interface Strategy {
    void execute();
}

// 具体策略
@Component
public class ConcreteStrategy implements Strategy {
    @Override
    public void execute() {
        // 具体实现
    }
}
```

### 4.3 模板方法模式

<!-- 在此填写: 描述模板方法模式的应用 -->

```java
// 抽象模板
public abstract class BaseServiceImpl<M extends BaseMapper<T>, T> {
    
    @Autowired
    protected M baseMapper;
    
    public T getById(Long id) {
        return baseMapper.selectById(id);
    }
    
    public boolean save(T entity) {
        return baseMapper.insert(entity) > 0;
    }
    
    public boolean updateById(T entity) {
        return baseMapper.updateById(entity) > 0;
    }
    
    public boolean removeById(Long id) {
        return baseMapper.deleteById(id) > 0;
    }
}

// 具体实现
@Service
public class Entity1ServiceImpl extends BaseServiceImpl<Entity1Mapper, Entity1> 
    implements IEntity1Service {
    // 只需实现特定业务方法
}
```

### 4.4 建造者模式

<!-- 在此填写: 描述建造者模式的应用 -->

```java
@Data
@Builder
public class Entity1CreateRequest {
    private String field1;
    private String field2;
    // ...
}

// 使用
Entity1CreateRequest request = Entity1CreateRequest.builder()
    .field1("value1")
    .field2("value2")
    .build();
```

---

## 第5章 异常设计

### 5.1 异常体系

<!-- 在此填写: 描述系统的异常体系结构 -->

```
Throwable
├── Error (系统级错误，不处理)
└── Exception
    ├── RuntimeException
    │   └── BusinessException (业务异常)
    │       ├── Entity1Exception (模块1异常)
    │       └── Entity2Exception (模块2异常)
    └── ... (其他受检异常)
```

### 5.2 异常类设计

#### 5.2.1 基础业务异常

<!-- 在此填写: 基础业务异常的代码实现 -->

```java
@Getter
public class BusinessException extends RuntimeException {
    
    private final String code;
    private final String message;
    
    public BusinessException(ErrorCode errorCode) {
        super(errorCode.getMessage());
        this.code = errorCode.getCode();
        this.message = errorCode.getMessage();
    }
    
    public BusinessException(ErrorCode errorCode, String message) {
        super(message);
        this.code = errorCode.getCode();
        this.message = message;
    }
    
    public BusinessException(String code, String message) {
        super(message);
        this.code = code;
        this.message = message;
    }
}
```

#### 5.2.2 错误码枚举

<!-- 在此填写: 错误码枚举的代码实现 -->

```java
@Getter
@AllArgsConstructor
public enum ErrorCode {
    
    // 通用错误
    COMMON_PARAM_ERROR("COMMON_001", "参数校验失败"),
    COMMON_RESOURCE_NOT_FOUND("COMMON_002", "资源不存在"),
    COMMON_INTERNAL_ERROR("COMMON_003", "服务器内部错误"),
    
    // 模块1错误
    ENTITY1_FIELD_EXISTS("ENTITY1_001", "字段已存在"),
    ENTITY1_NOT_FOUND("ENTITY1_002", "资源不存在"),
    
    // 模块2错误
    ENTITY2_CODE_EXISTS("ENTITY2_001", "编码已存在"),
    ENTITY2_NOT_FOUND("ENTITY2_002", "资源不存在");
    
    private final String code;
    private final String message;
}
```

### 5.3 全局异常处理

<!-- 在此填写: 全局异常处理的代码实现 -->

```java
@RestControllerAdvice
@Slf4j
public class GlobalExceptionHandler {
    
    /**
     * 业务异常处理
     */
    @ExceptionHandler(BusinessException.class)
    public Result<Void> handleBusinessException(BusinessException e) {
        log.warn("业务异常: [{}] {}", e.getCode(), e.getMessage());
        return Result.fail(e.getCode(), e.getMessage());
    }
    
    /**
     * 参数校验异常
     */
    @ExceptionHandler(MethodArgumentNotValidException.class)
    public Result<Void> handleValidationException(MethodArgumentNotValidException e) {
        String message = e.getBindingResult().getFieldErrors().stream()
            .map(FieldError::getDefaultMessage)
            .collect(Collectors.joining(", "));
        log.warn("参数校验失败: {}", message);
        return Result.fail(ErrorCode.COMMON_PARAM_ERROR.getCode(), message);
    }
    
    /**
     * 其他异常
     */
    @ExceptionHandler(Exception.class)
    public Result<Void> handleException(Exception e) {
        log.error("系统异常", e);
        return Result.fail(ErrorCode.COMMON_INTERNAL_ERROR);
    }
}
```

### 5.4 异常处理流程

<!-- 在此填写: 使用 Mermaid 绘制异常处理流程图 -->

```mermaid
flowchart TD
    A[异常发生] --> B{异常类型}
    
    B -->|BusinessException| C[记录 WARN 日志]
    B -->|ValidationException| D[提取校验错误信息]
    B -->|其他 Exception| E[记录 ERROR 日志]
    
    C --> F[返回业务错误响应]
    D --> F
    E --> G[返回系统错误响应]
    
    F --> H[HTTP 200 + 业务错误码]
    G --> I[HTTP 500 + 通用错误码]
```

---

## 附录

### 附录A：类命名规范

<!-- 在此填写: 描述类命名规范 -->

| 类型 | 命名规范 | 示例 |
|------|----------|------|
| 实体类 | {Prefix}{Entity} | Entity1, Entity2 |
| 服务接口 | I{Entity}Service | IEntity1Service |
| 服务实现 | {Entity}ServiceImpl | Entity1ServiceImpl |
| Mapper 接口 | {Entity}Mapper | Entity1Mapper |
| 控制器 | {Entity}Controller | Entity1Controller |
| DTO | {Action}{Entity}Request/Response | Entity1CreateRequest |
| VO | {Entity}VO | Entity1VO |
| 枚举 | {Entity}Status/Type | Entity1Status |

### 附录B：方法命名规范

<!-- 在此填写: 描述方法命名规范 -->

| 操作 | 命名规范 | 示例 |
|------|----------|------|
| 创建 | create{Entity} | createEntity1 |
| 查询单个 | get{Entity} | getEntity1 |
| 查询列表 | query{Entity}s | queryEntity1s |
| 修改 | update{Entity} | updateEntity1 |
| 删除 | delete{Entity} | deleteEntity1 |
| 分配 | assign{Target} | assignRoles |
| 取消 | remove{Target} | removeRoles |

---

**文档结束**
