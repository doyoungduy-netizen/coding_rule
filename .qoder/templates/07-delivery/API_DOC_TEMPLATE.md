# {项目名称} - API 接口文档

> **模板使用说明**
> 
> 1. 将所有 `{项目名称}` 替换为实际项目名称
> 2. 将所有 `{模块名}` 替换为实际模块名称
> 3. 根据实际 API 设计填写接口信息
> 4. 保留文档骨架结构，替换示例内容为实际内容
> 5. 确保错误码与实际系统保持一致

## 文档信息

| 项目 | 内容 |
|------|------|
| 文档名称 | {项目名称} API 接口文档 |
| 版本号 | {版本号} |
| 发布日期 | {日期} |
| 适用系统 | {项目名称} |
| 文档状态 | 正式发布 |

---

## 目录

1. [概述](#1-概述)
2. [认证说明](#2-认证说明)
3. [接口规范](#3-接口规范)
4. [{模块1}模块](#4-模块1模块)
5. [{模块2}模块](#5-模块2模块)
6. [错误码说明](#6-错误码说明)
7. [调用示例](#7-调用示例)

---

## 1. 概述

### 1.1 系统简介

<!-- 在此填写: 系统的简要介绍，包括核心功能和业务价值 -->

{项目名称} 是一个<!-- 系统类型 -->系统，提供<!-- 核心功能概述 -->功能。

### 1.2 API 基本信息

| 项目 | 说明 |
|------|------|
| 基础路径 | `/api/v1` |
| 协议 | HTTPS（生产环境）/ HTTP（开发环境） |
| 数据格式 | JSON |
| 字符编码 | UTF-8 |
| 时间格式 | ISO 8601（yyyy-MM-dd'T'HH:mm:ss） |
| 日期格式 | yyyy-MM-dd |

### 1.3 环境说明

| 环境 | 基础 URL | 说明 |
|------|----------|------|
| 开发环境 | `http://localhost:8080/api/v1` | 本地开发测试 |
| 测试环境 | `https://test.{域名}.example.com/api/v1` | 集成测试 |
| 生产环境 | `https://{域名}.example.com/api/v1` | 正式环境 |

---

## 2. 认证说明

### 2.1 JWT Token 认证

系统采用 JWT（JSON Web Token）进行身份认证，所有受保护的 API 都需要在请求头中携带有效的 Token。

### 2.2 Token 获取

通过登录接口获取 Token：
- 接口：`POST /api/v1/auth/login`
- 成功后返回 `accessToken` 和 `refreshToken`

### 2.3 Token 使用

在请求头中添加 Authorization 字段：

```http
Authorization: Bearer {accessToken}
```

### 2.4 Token 刷新

当 accessToken 过期时，使用 refreshToken 获取新的 Token：
- 接口：`POST /api/v1/auth/refresh`
- 请求体中包含 `refreshToken`

### 2.5 Token 有效期

| Token 类型 | 有效期 | 说明 |
|------------|--------|------|
| accessToken | 2 小时 | 访问令牌，用于 API 调用 |
| refreshToken | 7 天 | 刷新令牌，用于获取新的 accessToken |

---

## 3. 接口规范

### 3.1 通用请求头

| 请求头 | 必填 | 说明 |
|--------|------|------|
| Content-Type | 是 | `application/json` |
| Authorization | 条件 | `Bearer {token}`，除登录/注册外必填 |
| X-Request-ID | 否 | 请求唯一标识，用于链路追踪 |

### 3.2 通用响应格式

```json
{
  "code": 200,
  "message": "操作成功",
  "data": {},
  "timestamp": 1649644800000,
  "requestId": "req-xxx-xxx"
}
```

### 3.3 分页请求参数

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| pageNum | int | 否 | 1 | 当前页码，从 1 开始 |
| pageSize | int | 否 | 10 | 每页记录数，最大 100 |
| sortField | string | 否 | - | 排序字段 |
| sortOrder | string | 否 | asc | 排序方向：asc/desc |

### 3.4 分页响应格式

```json
{
  "code": 200,
  "message": "操作成功",
  "data": {
    "list": [],
    "total": 100,
    "pageNum": 1,
    "pageSize": 10,
    "pages": 10,
    "hasNextPage": true,
    "hasPreviousPage": false
  }
}
```

---

## 4. {模块1}模块

<!-- 在此填写: 模块1的接口详述，以下为示例结构 -->

### 4.1 {功能名称}

**接口说明**：<!-- 在此填写: 接口的功能说明 -->

**请求信息**

| 项目 | 内容 |
|------|------|
| 请求方法 | POST/GET/PUT/DELETE |
| 请求路径 | `/api/v1/{模块}/{资源}` |
| 认证要求 | 是/否 |
| 权限要求 | `{模块}:{操作}` |

**请求参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| <!-- 参数名 --> | <!-- 类型 --> | <!-- 是/否 --> | <!-- 说明 --> |
| <!-- 示例：username --> | <!-- string --> | <!-- 是 --> | <!-- 用户名，4-32字符 --> |

**请求示例**

```json
{
  "<!-- 参数名 -->": "<!-- 示例值 -->"
}
```

**响应示例（成功）**

```json
{
  "code": 200,
  "message": "操作成功",
  "data": {
    "<!-- 返回字段 -->": "<!-- 示例值 -->"
  },
  "timestamp": 1649644800000
}
```

**响应示例（失败）**

```json
{
  "code": 400001,
  "message": "请求参数错误",
  "data": null,
  "timestamp": 1649644800000
}
```

---

### 4.2 {功能名称}

<!-- 在此填写: 参照4.1的格式添加更多接口 -->

---

## 5. {模块2}模块

<!-- 在此填写: 模块2的接口详述，参照模块1的结构 -->

### 5.1 {功能名称}

**接口说明**：<!-- 在此填写: 接口的功能说明 -->

**请求信息**

| 项目 | 内容 |
|------|------|
| 请求方法 | POST/GET/PUT/DELETE |
| 请求路径 | `/api/v1/{模块}/{资源}` |
| 认证要求 | 是/否 |
| 权限要求 | `{模块}:{操作}` |

**请求参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| <!-- 参数名 --> | <!-- 类型 --> | <!-- 是/否 --> | <!-- 说明 --> |

**请求示例**

```json
{
  "<!-- 参数名 -->": "<!-- 示例值 -->"
}
```

**响应示例（成功）**

```json
{
  "code": 200,
  "message": "操作成功",
  "data": {},
  "timestamp": 1649644800000
}
```

---

## 6. 错误码说明

### 6.1 错误码格式

错误码采用 6 位数字编码，格式为：`ABCXXX`

| 位 | 含义 | 说明 |
|----|------|------|
| A | 错误级别 | 1-系统级，2-业务级，3-第三方级 |
| BC | 模块编码 | 00-通用，01-{模块1}，02-{模块2}，... |
| XXX | 具体错误 | 顺序编号 |

### 6.2 通用错误码（100XXX）

| 错误码 | 错误信息 | 说明 |
|--------|----------|------|
| 100001 | 系统繁忙，请稍后重试 | 系统内部错误 |
| 100002 | 请求参数错误 | 参数校验失败 |
| 100003 | 请求方法不支持 | HTTP 方法错误 |
| 100004 | 请求路径不存在 | URL 错误 |
| 100005 | 请求过于频繁，请稍后重试 | 限流触发 |
| 100006 | 服务暂不可用 | 服务降级或熔断 |

### 6.3 {模块1}错误码（101XXX）

| 错误码 | 错误信息 | 说明 |
|--------|----------|------|
| 101001 | <!-- 错误信息 --> | <!-- 说明 --> |
| 101002 | <!-- 错误信息 --> | <!-- 说明 --> |

### 6.4 {模块2}错误码（102XXX）

| 错误码 | 错误信息 | 说明 |
|--------|----------|------|
| 102001 | <!-- 错误信息 --> | <!-- 说明 --> |
| 102002 | <!-- 错误信息 --> | <!-- 说明 --> |

### 6.5 权限不足错误码（109XXX）

| 错误码 | 错误信息 | 说明 |
|--------|----------|------|
| 109001 | 未登录或登录已过期 | 需要登录 |
| 109002 | 无权访问该资源 | 没有接口权限 |
| 109003 | 无权执行该操作 | 没有操作权限 |

---

## 7. 调用示例

### 7.1 登录并获取 Token

```bash
curl -X POST "http://localhost:8080/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "<!-- MD5加密后的密码 -->"
  }'
```

### 7.2 获取列表

```bash
curl -X GET "http://localhost:8080/api/v1/{资源}?pageNum=1&pageSize=10" \
  -H "Authorization: Bearer {accessToken}"
```

### 7.3 创建资源

```bash
curl -X POST "http://localhost:8080/api/v1/{资源}" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {accessToken}" \
  -d '{
    "<!-- 字段 -->": "<!-- 值 -->"
  }'
```

### 7.4 更新资源

```bash
curl -X PUT "http://localhost:8080/api/v1/{资源}/{id}" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {accessToken}" \
  -d '{
    "<!-- 字段 -->": "<!-- 值 -->"
  }'
```

### 7.5 删除资源

```bash
curl -X DELETE "http://localhost:8080/api/v1/{资源}/{id}" \
  -H "Authorization: Bearer {accessToken}"
```

### 7.6 Python 调用示例

```python
import requests

# 登录获取 Token
login_url = "http://localhost:8080/api/v1/auth/login"
login_data = {
    "username": "admin",
    "password": "<!-- 密码 -->"
}
response = requests.post(login_url, json=login_data)
token = response.json()["data"]["accessToken"]

# 使用 Token 调用 API
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}
api_url = "http://localhost:8080/api/v1/{资源}"
response = requests.get(api_url, headers=headers)
print(response.json())
```

### 7.7 JavaScript 调用示例

```javascript
// 登录获取 Token
async function login(username, password) {
  const response = await fetch('http://localhost:8080/api/v1/auth/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username, password })
  });
  const data = await response.json();
  return data.data.accessToken;
}

// 使用 Token 调用 API
async function callApi(token) {
  const response = await fetch('http://localhost:8080/api/v1/{资源}', {
    method: 'GET',
    headers: { 
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json'
    }
  });
  return await response.json();
}
```

---

## 附录

### A. HTTP 状态码

| 状态码 | 说明 |
|--------|------|
| 200 | 请求成功 |
| 400 | 请求参数错误 |
| 401 | 未认证或认证失败 |
| 403 | 无权访问 |
| 404 | 资源不存在 |
| 405 | 请求方法不支持 |
| 429 | 请求过于频繁 |
| 500 | 服务器内部错误 |

### B. 数据类型说明

| 类型 | 说明 | 示例 |
|------|------|------|
| int | 整数 | 123 |
| long | 长整数 | 1649644800000 |
| string | 字符串 | "hello" |
| boolean | 布尔值 | true/false |
| array | 数组 | [1, 2, 3] |
| object | 对象 | {"key": "value"} |
| datetime | 日期时间 | "2024-04-10T12:00:00" |

### C. 变更历史

| 版本 | 日期 | 修订人 | 修订内容 |
|------|------|--------|----------|
| {版本号} | {日期} | 技术文档工程师 | 初始版本 |

---

**文档结束**
