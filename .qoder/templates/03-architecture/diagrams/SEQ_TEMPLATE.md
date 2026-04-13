# {模块名}核心流程时序图

## {项目名称}

---

> ## 模板使用说明
> 
> 本模板用于创建系统核心流程时序图。
> 
> **使用步骤：**
> 1. 替换 `{项目名称}`、`{模块名}` 为实际信息
> 2. 根据项目实际情况修改 Mermaid 时序图内容
> 3. 删除所有 `<!-- 说明: xxx -->` 注释
> 
> **交付标准：**
> - 时序图清晰展示参与者交互
> - 包含激活/停用、条件分支、异常处理

---

## 1. 创建流程

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制创建流程时序图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Ctrl as {Entity}Controller
    participant Valid as Validator
    participant Svc as {Entity}ServiceImpl
    participant Mapper as {Entity}Mapper
    participant DB as Database
    participant Redis as Redis
    
    C->>Ctrl: POST /api/v1/{resource}<br/>{Entity}CreateRequest
    activate Ctrl
    
    Note over Ctrl: 1. 接收请求
    
    Ctrl->>Valid: 参数校验
    activate Valid
    Valid->>Valid: 校验 field1 格式
    Valid->>Valid: 校验 field2 格式
    Valid-->>Ctrl: 校验通过
    deactivate Valid
    
    Note over Ctrl: 2. 调用服务层
    Ctrl->>Svc: create(dto)
    activate Svc
    
    Note over Svc: 3. 唯一性校验
    Svc->>Svc: checkUnique(field)
    Svc->>Mapper: selectByField(field)
    activate Mapper
    Mapper->>DB: SELECT * FROM {table}<br/>WHERE field = ?
    activate DB
    DB-->>Mapper: null (不存在)
    deactivate DB
    Mapper-->>Svc: null
    deactivate Mapper
    
    alt 条件分支示例
        Svc->>Svc: 执行条件逻辑
    end
    
    Note over Svc: 4. 构建实体
    Svc->>Svc: new {Entity}()
    Svc->>Svc: 设置属性
    Note right of Svc: field1, field2,<br/>status=ENABLED
    
    Note over Svc: 5. 保存实体
    Svc->>Mapper: insert(entity)
    activate Mapper
    Mapper->>DB: INSERT INTO {table} ...
    activate DB
    DB-->>Mapper: affected=1, id=1001
    deactivate DB
    Mapper-->>Svc: 返回结果
    deactivate Mapper
    
    Note over Svc: 6. 记录审计日志
    Svc->>Svc: 异步记录操作日志
    Note right of Svc: operation=CREATE,<br/>target=id:1001
    
    Svc-->>Ctrl: id=1001
    deactivate Svc
    
    Note over Ctrl: 7. 封装响应
    Ctrl-->>C: Result.success(id)
    deactivate Ctrl
```

---

## 2. 查询流程

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制查询流程时序图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Ctrl as {Entity}Controller
    participant Svc as {Entity}ServiceImpl
    participant Mapper as {Entity}Mapper
    participant DB as Database
    
    C->>Ctrl: GET /api/v1/{resource}<br/>?field=value&page=1&size=20
    activate Ctrl
    
    Note over Ctrl: 1. 接收请求
    
    Note over Ctrl: 2. 构建查询条件
    Ctrl->>Ctrl: new {Entity}Query()
    Ctrl->>Ctrl: 设置查询参数
    Note right of Ctrl: field=value<br/>page=1, size=20
    
    Note over Ctrl: 3. 调用服务层
    Ctrl->>Svc: query(query)
    activate Svc
    
    Note over Svc: 4. 构建分页对象
    Svc->>Svc: new Page<>(page, size)
    
    Note over Svc: 5. 执行分页查询
    Svc->>Mapper: selectPage(page, query)
    activate Mapper
    Mapper->>DB: SELECT * FROM {table}<br/>WHERE field LIKE ?<br/>LIMIT ?, ?
    activate DB
    DB-->>Mapper: 列表 + 总数
    deactivate DB
    Mapper-->>Svc: IPage<{Entity}>
    deactivate Mapper
    
    Note over Svc: 6. 数据转换
    Svc->>Svc: 实体列表转 VO 列表
    loop 遍历列表
        Svc->>Svc: 转换单个实体
        Note right of Svc: entity -> VO
    end
    
    Svc-->>Ctrl: PageResult<VO>
    deactivate Svc
    
    Note over Ctrl: 7. 封装响应
    Ctrl-->>C: Result.success(pageResult)
    deactivate Ctrl
```

---

## 3. 修改流程

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制修改流程时序图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Ctrl as {Entity}Controller
    participant Svc as {Entity}ServiceImpl
    participant Mapper as {Entity}Mapper
    participant DB as Database
    
    C->>Ctrl: PUT /api/v1/{resource}/1001<br/>{Entity}UpdateRequest
    activate Ctrl
    
    Note over Ctrl: 1. 接收请求
    
    Ctrl->>Ctrl: 参数校验
    Note right of Ctrl: 校验 field1 格式<br/>校验 field2 格式
    
    Note over Ctrl: 2. 调用服务层
    Ctrl->>Svc: update(id=1001, dto)
    activate Svc
    
    Note over Svc: 3. 校验资源存在
    Svc->>Mapper: selectById(1001)
    activate Mapper
    Mapper->>DB: SELECT * FROM {table}<br/>WHERE id = 1001
    activate DB
    DB-->>Mapper: {Entity}
    deactivate DB
    Mapper-->>Svc: {Entity}
    deactivate Mapper
    
    alt 资源不存在
        Svc-->>Ctrl: throw BusinessException<br/>NOT_FOUND
        Ctrl-->>C: 404 Not Found
    else 资源存在
        Note over Svc: 4. 唯一性校验
        
        alt 修改了唯一字段
            Svc->>Svc: checkUnique(field, 1001)
            Svc->>Mapper: selectByField(field)
            activate Mapper
            Mapper->>DB: SELECT * FROM {table}<br/>WHERE field = ?<br/>AND id != 1001
            activate DB
            DB-->>Mapper: null
            deactivate DB
            Mapper-->>Svc: null
            deactivate Mapper
        end
        
        Note over Svc: 5. 更新资源
        Svc->>Svc: 设置更新字段
        Note right of Svc: field1, field2,<br/>updateTime
        
        Svc->>Mapper: updateById(entity)
        activate Mapper
        Mapper->>DB: UPDATE {table} SET ...<br/>WHERE id = 1001
        activate DB
        DB-->>Mapper: affected=1
        deactivate DB
        Mapper-->>Svc: 返回结果
        deactivate Mapper
        
        Note over Svc: 6. 记录审计日志
        Svc->>Svc: 异步记录操作日志
        
        Svc-->>Ctrl: void
    end
    
    deactivate Svc
    
    Note over Ctrl: 7. 封装响应
    Ctrl-->>C: Result.success()
    deactivate Ctrl
```

---

## 4. 删除流程

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制删除流程时序图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Ctrl as {Entity}Controller
    participant Svc as {Entity}ServiceImpl
    participant Mapper as {Entity}Mapper
    participant RelMapper as {Relation}Mapper
    participant DB as Database
    
    C->>Ctrl: DELETE /api/v1/{resource}/1001<br/>?deleteType=PHYSICAL
    activate Ctrl
    
    Note over Ctrl: 1. 接收请求
    
    Note over Ctrl: 2. 调用服务层
    Ctrl->>Svc: delete(id=1001, deleteType=PHYSICAL)
    activate Svc
    
    Note over Svc: 3. 校验资源存在
    Svc->>Mapper: selectById(1001)
    activate Mapper
    Mapper->>DB: SELECT * FROM {table}<br/>WHERE id = 1001
    activate DB
    DB-->>Mapper: {Entity}
    deactivate DB
    Mapper-->>Svc: {Entity}
    deactivate Mapper
    
    alt 资源不存在
        Svc-->>Ctrl: throw BusinessException<br/>NOT_FOUND
        Ctrl-->>C: 404 Not Found
    else 资源存在
        Note over Svc: 4. 检查关联关系
        Svc->>RelMapper: selectBy{Entity}Id(1001)
        activate RelMapper
        RelMapper->>DB: SELECT * FROM {relation_table}<br/>WHERE {entity}_id = 1001
        activate DB
        DB-->>RelMapper: relations
        deactivate DB
        RelMapper-->>Svc: relations
        deactivate RelMapper
        
        alt 物理删除且有关联关系
            Svc-->>Ctrl: throw BusinessException<br/>HAS_RELATIONS
            Ctrl-->>C: 422 Unprocessable
        else 逻辑删除或无关联关系
            Note over Svc: 5. 执行删除
            
            alt 逻辑删除
                Svc->>Svc: entity.setStatus(DELETED)
                Svc->>Mapper: updateById(entity)
                activate Mapper
                Mapper->>DB: UPDATE {table}<br/>SET status = 2<br/>WHERE id = 1001
                activate DB
                DB-->>Mapper: affected=1
                deactivate DB
                Mapper-->>Svc: 返回结果
                deactivate Mapper
            else 物理删除
                Svc->>RelMapper: deleteBy{Entity}Id(1001)
                activate RelMapper
                RelMapper->>DB: DELETE FROM {relation_table}<br/>WHERE {entity}_id = 1001
                activate DB
                DB-->>RelMapper: affected=N
                deactivate DB
                RelMapper-->>Svc: 返回结果
                deactivate RelMapper
                
                Svc->>Mapper: deleteById(1001)
                activate Mapper
                Mapper->>DB: DELETE FROM {table}<br/>WHERE id = 1001
                activate DB
                DB-->>Mapper: affected=1
                deactivate DB
                Mapper-->>Svc: 返回结果
                deactivate Mapper
            end
            
            Note over Svc: 6. 记录审计日志
            Svc->>Svc: 异步记录操作日志
            
            Svc-->>Ctrl: void
        end
    end
    
    deactivate Svc
    
    Note over Ctrl: 7. 封装响应
    Ctrl-->>C: Result.success()
    deactivate Ctrl
```

---

## 5. 状态变更流程

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制状态变更流程时序图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Ctrl as {Entity}Controller
    participant Svc as {Entity}ServiceImpl
    participant Mapper as {Entity}Mapper
    participant DB as Database
    participant Redis as Redis
    
    C->>Ctrl: PATCH /api/v1/{resource}/1001/status<br/>{status: 0}
    activate Ctrl
    
    Note over Ctrl: 1. 接收请求
    
    Note over Ctrl: 2. 调用服务层
    Ctrl->>Svc: updateStatus(id=1001, status=0)
    activate Svc
    
    Note over Svc: 3. 校验资源存在
    Svc->>Mapper: selectById(1001)
    activate Mapper
    Mapper->>DB: SELECT * FROM {table}<br/>WHERE id = 1001
    activate DB
    DB-->>Mapper: {Entity}
    deactivate DB
    Mapper-->>Svc: {Entity}
    deactivate Mapper
    
    alt 资源不存在
        Svc-->>Ctrl: throw BusinessException<br/>NOT_FOUND
        Ctrl-->>C: 404 Not Found
    else 资源存在
        Note over Svc: 4. 检查当前状态
        
        alt 当前状态与目标状态相同
            Svc-->>Ctrl: throw BusinessException<br/>STATUS_SAME
            Ctrl-->>C: 422 Unprocessable
        else 状态不同
            Note over Svc: 5. 更新状态
            Svc->>Mapper: updateStatus(id, status)
            activate Mapper
            Mapper->>DB: UPDATE {table}<br/>SET status = 0,<br/>update_time = now()<br/>WHERE id = 1001
            activate DB
            DB-->>Mapper: affected=1
            deactivate DB
            Mapper-->>Svc: 返回结果
            deactivate Mapper
            
            alt 禁用资源
                Note over Svc: 6. 清除缓存
                Svc->>Redis: DELETE prefix:1001
                activate Redis
                Redis-->>Svc: OK
                deactivate Redis
            end
            
            Note over Svc: 7. 记录审计日志
            Svc->>Svc: 异步记录操作日志
            
            Svc-->>Ctrl: void
        end
    end
    
    deactivate Svc
    
    Note over Ctrl: 8. 封装响应
    Ctrl-->>C: Result.success()
    deactivate Ctrl
```

---

## 6. 关联操作流程

<!-- 在此填写: 使用 Mermaid sequenceDiagram 绘制关联操作流程时序图 -->

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant Ctrl as {Entity}Controller
    participant Svc as {Entity}ServiceImpl
    participant {Entity}Mapper as {Entity}Mapper
    participant {Related}Mapper as {Related}Mapper
    participant RelMapper as {Relation}Mapper
    participant DB as Database
    participant Redis as Redis
    
    C->>Ctrl: POST /api/v1/{resource}/1001/{relation}<br/>AssignRequest
    activate Ctrl
    
    Note over Ctrl: 1. 接收请求
    
    Ctrl->>Svc: assign{Relation}(id=1001, relatedIds)
    activate Svc
    
    Svc->>{Entity}Mapper: selectById(1001)
    activate {Entity}Mapper
    {Entity}Mapper->>DB: SELECT
    DB-->>{Entity}Mapper: {Entity}
    {Entity}Mapper-->>Svc: {Entity}
    deactivate {Entity}Mapper
    
    alt 资源不存在
        Svc-->>Ctrl: throw BusinessException
        Ctrl-->>C: 404 Not Found
    else 资源存在
        loop 遍历 relatedIds
            Svc->>{Related}Mapper: selectById(relatedId)
            activate {Related}Mapper
            {Related}Mapper->>DB: SELECT
            DB-->>{Related}Mapper: {Related}
            {Related}Mapper-->>Svc: {Related}
            deactivate {Related}Mapper
            
            alt 关联资源不存在
                Svc-->>Ctrl: throw BusinessException
            else 关联资源被禁用
                Svc-->>Ctrl: throw BusinessException
            end
        end
        
        Svc->>RelMapper: selectBy{Entity}Id(1001)
        activate RelMapper
        RelMapper->>DB: SELECT
        DB-->>RelMapper: existingIds
        RelMapper-->>Svc: existingIds
        deactivate RelMapper
        
        Svc->>Svc: 过滤已存在的关联
        
        alt 有新关联需要建立
            Svc->>RelMapper: insertBatch(relations)
            activate RelMapper
            RelMapper->>DB: INSERT
            DB-->>RelMapper: success
            RelMapper-->>Svc: affected
            deactivate RelMapper
        end
        
        Svc->>Redis: DELETE prefix:1001
        activate Redis
        Redis-->>Svc: OK
        deactivate Redis
        
        Svc-->>Ctrl: void
    end
    
    deactivate Svc
    
    Ctrl-->>C: Result.success()
    deactivate Ctrl
```

---

**文档结束**
