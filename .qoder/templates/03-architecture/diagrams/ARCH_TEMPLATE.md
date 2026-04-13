# 系统架构总览图

## {项目名称}

---

> ## 模板使用说明
> 
> 本模板用于创建系统架构总览图。
> 
> **使用步骤：**
> 1. 替换 `{项目名称}` 为实际项目名称
> 2. 根据项目实际情况修改 Mermaid 图表内容
> 3. 删除所有 `<!-- 说明: xxx -->` 注释
> 
> **交付标准：**
> - 架构图清晰展示系统各层组件
> - 组件间依赖关系明确

---

### 整体架构图

<!-- 在此填写: 使用 Mermaid graph 绘制整体架构图，包含客户端层/接入层/应用层/数据层/基础设施 -->

```mermaid
graph TB
    subgraph "客户端层 Client Layer"
        WEB[Web 前端<br/>Vue.js/React]
        CLI[API 客户端<br/>Mobile/Third-party]
    end
    
    subgraph "接入层 Access Layer"
        LB[负载均衡<br/>Nginx]
        GW[API Gateway<br/>可选]
    end
    
    subgraph "应用层 Application Layer"
        APP[{项目名称} 应用服务<br/>Spring Boot 3.x]
        
        subgraph "功能模块 Functional Modules"
            direction TB
            <!-- 在此填写: 列出系统的主要功能模块 -->
            M1[模块1<br/>Module 1]
            M2[模块2<br/>Module 2]
            M3[模块3<br/>Module 3]
        end
        
        subgraph "通用组件 Common Components"
            CONFIG[配置管理<br/>Configuration]
            LOG[日志组件<br/>Logging]
            CACHE[缓存组件<br/>Caching]
            SECURITY[安全组件<br/>Security]
        end
    end
    
    subgraph "数据层 Data Layer"
        DB[(MySQL 8.0<br/>主从架构)]
        REDIS[(Redis 7.x<br/>缓存/会话)]
    end
    
    subgraph "基础设施 Infrastructure"
        MON[监控告警<br/>Prometheus + Grafana]
        LOG_ELK[日志收集<br/>ELK Stack]
    end
    
    WEB --> LB
    CLI --> LB
    LB --> APP
    
    APP --> M1 & M2 & M3
    APP --> CONFIG & LOG & CACHE & SECURITY
    
    M1 & M2 & M3 --> DB
    M1 & M2 & M3 --> REDIS
    
    APP --> MON
    APP --> LOG_ELK
```

---

### 分层架构图

<!-- 在此填写: 使用 Mermaid graph 绘制分层架构图 -->

```mermaid
graph TB
    subgraph "分层架构 Layered Architecture"
        direction TB
        
        L1[表现层 Presentation Layer]
        L2[应用层 Application Layer]
        L3[领域层 Domain Layer]
        L4[基础设施层 Infrastructure Layer]
        
        L1 --> |依赖| L2
        L2 --> |依赖| L3
        L2 --> |依赖| L4
        L4 --> |依赖| L3
    end
    
    subgraph "表现层 Presentation"
        CTRL[Controller<br/>请求处理/响应封装]
        DTO[DTO<br/>数据传输对象]
        VALID[Validator<br/>参数校验]
    end
    
    subgraph "应用层 Application"
        SVC[Service<br/>业务逻辑编排]
        TX[Transaction<br/>事务管理]
    end
    
    subgraph "领域层 Domain"
        ENTITY[Entity<br/>业务实体]
        ENUM[Enum<br/>枚举定义]
        VO[VO<br/>值对象]
    end
    
    subgraph "基础设施层 Infrastructure"
        MAPPER[Mapper<br/>数据访问]
        CONFIG[Config<br/>配置类]
        UTIL[Util<br/>工具类]
    end
```

---

### 模块依赖关系图

<!-- 在此填写: 使用 Mermaid graph 绘制模块依赖关系图 -->

```mermaid
graph LR
    subgraph "模块结构 Module Structure"
        direction TB
        
        START[{project-name}-start<br/>启动模块]
        APP[{project-name}-app<br/>应用模块]
        DOMAIN[{project-name}-domain<br/>领域模块]
    end
    
    subgraph "功能模块 Functional Modules"
        direction TB
        <!-- 在此填写: 列出系统的功能模块 -->
        M1[模块1]
        M2[模块2]
        M3[模块3]
    end
    
    START --> APP
    APP --> DOMAIN
    
    APP --> M1
    APP --> M2
    APP --> M3
```

---

### 数据模型关系图

<!-- 在此填写: 使用 Mermaid erDiagram 绘制数据模型关系图 -->

```mermaid
erDiagram
    <!-- 在此填写: 定义实体间的关系 -->
    ENTITY1 ||--o{ ENTITY2 : has
    ENTITY2 ||--o{ ENTITY3 : has
    
    ENTITY1 {
        <!-- 在此填写: 实体1的字段定义 -->
        bigint id PK
        varchar field1 UK
        varchar field2
        datetime create_time
        datetime update_time
    }
    
    ENTITY2 {
        <!-- 在此填写: 实体2的字段定义 -->
        bigint id PK
        bigint entity1_id FK
        varchar code UK
        varchar name
        tinyint status
        datetime create_time
    }
    
    ENTITY3 {
        <!-- 在此填写: 实体3的字段定义 -->
        bigint id PK
        bigint entity2_id FK
        varchar field
        datetime create_time
    }
```

---

### 认证授权流程图

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制认证授权流程图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Auth as AuthController
    participant Svc as AuthService
    participant DB as Database
    participant Redis as Redis
    participant JWT as JWTUtil
    
    C->>Auth: 1. POST /auth/login<br/>username, password
    Auth->>Svc: 2. login(username, password)
    
    Svc->>Redis: 3. 检查账号锁定
    Redis-->>Svc: 锁定状态
    
    Svc->>DB: 4. 查询用户信息
    DB-->>Svc: 用户数据
    
    alt 用户不存在或密码错误
        Svc->>Redis: 5. 记录登录失败
        Svc-->>Auth: 6. 抛出认证异常
        Auth-->>C: 7. 401 Unauthorized
    else 认证成功
        Svc->>JWT: 8. 生成 Access Token
        JWT-->>Svc: Token
        Svc->>JWT: 9. 生成 Refresh Token
        JWT-->>Svc: Token
        Svc->>Redis: 10. 缓存 Token
        Svc-->>Auth: 11. TokenVO
        Auth-->>C: 12. 200 OK + Token
    end
```

---

### 权限校验流程图

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制权限校验流程图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Filter as AuthFilter
    participant Ctrl as Controller
    participant Svc as Service
    participant Redis as Redis
    participant DB as Database
    
    C->>Filter: 1. Request + Token
    Filter->>Filter: 2. 解析 Token
    
    alt Token 无效或过期
        Filter-->>C: 3. 401 Unauthorized
    else Token 有效
        Filter->>Redis: 4. 获取用户权限
        Redis-->>Filter: 权限列表
        
        alt 缓存未命中
            Filter->>DB: 5. 查询用户角色
            DB-->>Filter: 角色列表
            Filter->>DB: 6. 查询角色权限
            DB-->>Filter: 权限列表
            Filter->>Redis: 7. 缓存权限
        end
        
        Filter->>Filter: 8. 校验接口权限
        
        alt 无权限
            Filter-->>C: 9. 403 Forbidden
        else 有权限
            Filter->>Ctrl: 10. 转发请求
            Ctrl->>Svc: 11. 业务处理
            Svc-->>Ctrl: 12. 返回结果
            Ctrl-->>C: 13. 200 OK
        end
    end
```

---

### 部署架构图

<!-- 在此填写: 使用 Mermaid graph 绘制部署架构图 -->

```mermaid
graph TB
    subgraph "生产环境部署架构 Production Deployment"
        
        subgraph "负载均衡层"
            NGINX[Nginx 集群<br/>Active-Standby]
        end
        
        subgraph "应用服务层"
            APP1[{项目名}-1<br/>Instance 1]
            APP2[{项目名}-2<br/>Instance 2]
            APP3[{项目名}-3<br/>Instance N]
        end
        
        subgraph "数据层"
            MYSQL_MASTER[(MySQL Master<br/>写操作)]
            MYSQL_SLAVE[(MySQL Slave<br/>读操作)]
            REDIS_MASTER[(Redis Master)]
            REDIS_SLAVE[(Redis Slave)]
        end
        
        subgraph "监控层"
            PROM[Prometheus]
            GRAF[Grafana]
        end
    end
    
    NGINX --> APP1
    NGINX --> APP2
    NGINX --> APP3
    
    APP1 & APP2 & APP3 --> MYSQL_MASTER
    APP1 & APP2 & APP3 --> MYSQL_SLAVE
    APP1 & APP2 & APP3 --> REDIS_MASTER
    
    MYSQL_MASTER --> MYSQL_SLAVE
    REDIS_MASTER --> REDIS_SLAVE
    
    APP1 & APP2 & APP3 --> PROM
    PROM --> GRAF
```

---

### 缓存架构图

<!-- 在此填写: 使用 Mermaid graph 绘制缓存架构图 -->

```mermaid
graph TB
    subgraph "缓存架构 Cache Architecture"
        
        subgraph "应用层"
            APP[{项目名称} Application]
        end
        
        subgraph "Redis 缓存层"
            CACHE1["缓存1<br/>prefix:key:{id}"]
            CACHE2["缓存2<br/>prefix:key2:{id}"]
            CACHE3["缓存3<br/>prefix:key3:{id}"]
        end
        
        subgraph "本地缓存层 Caffeine"
            LOCAL["本地缓存<br/>热数据"]
        end
        
        subgraph "数据库层"
            DB[(MySQL)]
        end
    end
    
    APP --> CACHE1
    APP --> CACHE2
    APP --> CACHE3
    APP --> LOCAL
    
    APP -.->|缓存未命中 | DB
    LOCAL -.->|同步 | CACHE1
```

---

**文档结束**
