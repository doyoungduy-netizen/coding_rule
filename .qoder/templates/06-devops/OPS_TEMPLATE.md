<!--
=============================================================================
模板使用说明
=============================================================================
本模板用于创建项目的运维手册文档。

占位符替换说明：
- {项目名称}      → 项目中文名称（如：权限管理系统）
- {project-name}  → 项目英文名称（kebab-case，如：perm-auth）
- {ProjectName}   → 项目英文名称（PascalCase，如：PermAuth）
- {版本号}        → 文档版本号（如：V1.0）
- {日期}          → 文档创建日期（如：2026-04-10）
- {registry}      → Docker镜像仓库地址（如：registry.company.com）
- {namespace}     → Docker镜像命名空间（如：permauth）

使用方法：
1. 复制本模板到 docs/06-devops/OPS_{项目名称}_v{版本号}.md
2. 替换所有占位符
3. 根据实际项目调整组件清单、端口、配置等
=============================================================================
-->

# {项目名称} - 运维手册

**版本**: {版本号}  
**日期**: {日期}  
**作者**: DevOps Engineer  
**状态**: 正式发布

---

## 目录

1. [系统架构概览](#1-系统架构概览)
2. [部署说明](#2-部署说明)
3. [日常运维](#3-日常运维)
4. [故障处理](#4-故障处理)
5. [性能优化](#5-性能优化)
6. [版本升级流程](#6-版本升级流程)
7. [回滚方案](#7-回滚方案)

---

## 1. 系统架构概览

### 1.1 系统组件清单

| 组件 | 版本 | 端口 | 部署方式 | 说明 |
|------|------|------|----------|------|
| {ProjectName} App | {版本号} | 8080 | Docker/K8s | 主应用服务 |
| MySQL | 8.0+ | 3306 | Docker/物理机 | 关系型数据库 |
| Redis | 7.2+ | 6379 | Docker/物理机 | 缓存/会话存储 |
| Nginx | 1.25+ | 80/443 | Docker/物理机 | 反向代理/负载均衡 |
| Prometheus | 2.50+ | 9090 | Docker | 指标采集 |
| Grafana | 10.0+ | 3000 | Docker | 可视化监控 |
| AlertManager | 0.27+ | 9093 | Docker | 告警管理 |

### 1.2 部署架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                        用户请求入口                              │
└───────────────────────────┬─────────────────────────────────────┘
                            │ HTTPS (443)
┌───────────────────────────▼─────────────────────────────────────┐
│              Nginx 负载均衡 (Active-Standby)                    │
│                   SSL 终止 / 静态资源缓存                         │
└───────────────────────────┬─────────────────────────────────────┘
                            │
            ┌───────────────┼───────────────┐
            ▼               ▼               ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│  {ProjectName}-1  │   │  {ProjectName}-2  │   │  {ProjectName}-3  │
│  (应用实例)    │   │  (应用实例)    │   │  (应用实例)    │
│  Port: 8080   │   │  Port: 8080   │   │  Port: 8080   │
└───────┬───────┘   └───────┬───────┘   └───────┬───────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            │
        ┌───────────────────┴───────────────────┐
        ▼                                       ▼
┌───────────────┐                       ┌───────────────┐
│  MySQL 8.0    │                       │  Redis 7.2    │
│  (主从架构)    │                       │ (Sentinel)    │
│  Port: 3306   │                       │  Port: 6379   │
└───────────────┘                       └───────────────┘
```

### 1.3 资源规划

| 环境 | 应用实例 | 数据库 | Redis | 推荐配置 |
|------|----------|--------|-------|----------|
| 开发环境 (DEV) | 1 | MySQL 单机 | Redis 单机 | 2C4G |
| 测试环境 (TEST) | 2 | MySQL 主从 | Redis 主从 | 4C8G |
| 生产环境 (PROD) | 3+ | MySQL 主从 | Redis 集群 | 8C16G |

---

## 2. 部署说明

### 2.1 环境要求

#### 2.1.1 硬件要求

| 组件 | CPU | 内存 | 磁盘 | 网络 |
|------|-----|------|------|------|
| 应用服务器 | 4核+ | 8GB+ | 50GB+ SSD | 千兆 |
| 数据库服务器 | 8核+ | 16GB+ | 200GB+ SSD | 千兆 |
| 缓存服务器 | 2核+ | 4GB+ | 20GB+ SSD | 千兆 |

#### 2.1.2 软件要求

| 软件 | 版本要求 | 说明 |
|------|----------|------|
| Docker | 24.0+ | 容器运行时 |
| Docker Compose | 2.20+ | 容器编排 |
| Kubernetes | 1.28+ | 可选，生产环境推荐 |
| JDK | 17 LTS | 应用运行环境 |
| Maven | 3.9+ | 构建工具 |

### 2.2 部署步骤

#### 2.2.1 Docker Compose 部署（推荐开发/测试环境）

```bash
# 1. 克隆代码仓库
git clone https://github.com/company/{project-name}.git
cd {project-name}

# 2. 构建应用镜像
docker-compose -f docs/06-devops/deploy/docker-compose.yml build

# 3. 启动服务
docker-compose -f docs/06-devops/deploy/docker-compose.yml up -d

# 4. 验证部署
curl http://localhost:8080/actuator/health

# 5. 查看日志
docker-compose -f docs/06-devops/deploy/docker-compose.yml logs -f app
```

#### 2.2.2 Kubernetes 部署（推荐生产环境）

```bash
# 1. 创建命名空间
kubectl create namespace {project-name}-prod

# 2. 部署 ConfigMap
kubectl apply -f k8s/configmap.yml

# 3. 部署 Secret
kubectl apply -f k8s/secret.yml

# 4. 部署应用
kubectl apply -f k8s/deployment.yml

# 5. 部署服务
kubectl apply -f k8s/service.yml

# 6. 部署 Ingress
kubectl apply -f k8s/ingress.yml

# 7. 验证部署
kubectl get pods -n {project-name}-prod
kubectl get svc -n {project-name}-prod
```

### 2.3 配置说明

#### 2.3.1 应用配置 (application.yml)

```yaml
server:
  port: 8080
  servlet:
    context-path: /

spring:
  application:
    name: {project-name}
  
  profiles:
    active: ${SPRING_PROFILES_ACTIVE:prod}
  
  datasource:
    url: jdbc:mysql://${DB_HOST:localhost}:3306/{project-name}?useUnicode=true&characterEncoding=utf8&useSSL=false&serverTimezone=Asia/Shanghai
    username: ${DB_USERNAME:{project-name}}
    password: ${DB_PASSWORD:YourPassword@2026}
    driver-class-name: com.mysql.cj.jdbc.Driver
    hikari:
      maximum-pool-size: 20
      minimum-idle: 5
      connection-timeout: 30000
      idle-timeout: 600000
      max-lifetime: 1800000
  
  redis:
    host: ${REDIS_HOST:localhost}
    port: ${REDIS_PORT:6379}
    password: ${REDIS_PASSWORD:Redis@2026}
    database: 0
    timeout: 3000
    lettuce:
      pool:
        max-active: 8
        max-idle: 8
        min-idle: 0
  
  jackson:
    date-format: yyyy-MM-dd HH:mm:ss
    time-zone: Asia/Shanghai

# JWT 配置
jwt:
  secret: ${JWT_SECRET:your-secret-key-here}
  expiration: 7200000  # 2小时
  refresh-expiration: 604800000  # 7天

# 日志配置
logging:
  level:
    root: INFO
    com.company.{project-name}: INFO
  file:
    name: /app/logs/{project-name}.log
    max-size: 100MB
    max-history: 30
```

#### 2.3.2 Nginx 配置

```nginx
# nginx.conf
user nginx;
worker_processes auto;
error_log /var/log/nginx/error.log warn;
pid /var/run/nginx.pid;

events {
    worker_connections 1024;
    use epoll;
    multi_accept on;
}

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;

    log_format main '$remote_addr - $remote_user [$time_local] "$request" '
                    '$status $body_bytes_sent "$http_referer" '
                    '"$http_user_agent" "$http_x_forwarded_for" '
                    'rt=$request_time uct="$upstream_connect_time" '
                    'uht="$upstream_header_time" urt="$upstream_response_time"';

    access_log /var/log/nginx/access.log main;

    sendfile on;
    tcp_nopush on;
    tcp_nodelay on;
    keepalive_timeout 65;
    types_hash_max_size 2048;

    # Gzip 压缩
    gzip on;
    gzip_vary on;
    gzip_proxied any;
    gzip_comp_level 6;
    gzip_types text/plain text/css text/xml application/json application/javascript 
               application/rss+xml application/atom+xml image/svg+xml;

    # 限流配置
    limit_req_zone $binary_remote_addr zone=api_limit:10m rate=10r/s;
    limit_conn_zone $binary_remote_addr zone=addr:10m;

    # 上游服务器配置
    upstream {project-name}_backend {
        least_conn;
        server {project-name}-app-1:8080 weight=5 max_fails=3 fail_timeout=30s;
        server {project-name}-app-2:8080 weight=5 max_fails=3 fail_timeout=30s;
        server {project-name}-app-3:8080 weight=5 max_fails=3 fail_timeout=30s;
        
        keepalive 32;
    }

    # HTTP 重定向到 HTTPS
    server {
        listen 80;
        server_name _;
        return 301 https://$host$request_uri;
    }

    # HTTPS 服务器
    server {
        listen 443 ssl http2;
        server_name {project-name}.company.com;

        # SSL 证书
        ssl_certificate /etc/nginx/ssl/cert.pem;
        ssl_certificate_key /etc/nginx/ssl/key.pem;
        ssl_protocols TLSv1.2 TLSv1.3;
        ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
        ssl_prefer_server_ciphers off;

        # 安全头
        add_header X-Frame-Options "SAMEORIGIN" always;
        add_header X-Content-Type-Options "nosniff" always;
        add_header X-XSS-Protection "1; mode=block" always;
        add_header Referrer-Policy "strict-origin-when-cross-origin" always;

        # 静态资源
        location /static/ {
            alias /usr/share/nginx/html/static/;
            expires 1y;
            add_header Cache-Control "public, immutable";
        }

        # API 代理
        location /api/ {
            limit_req zone=api_limit burst=20 nodelay;
            limit_conn addr 10;
            
            proxy_pass http://{project-name}_backend;
            proxy_http_version 1.1;
            proxy_set_header Connection "";
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            
            proxy_connect_timeout 30s;
            proxy_send_timeout 30s;
            proxy_read_timeout 30s;
            
            proxy_buffering on;
            proxy_buffer_size 4k;
            proxy_buffers 8 4k;
        }

        # 健康检查
        location /health {
            access_log off;
            return 200 "healthy\n";
            add_header Content-Type text/plain;
        }
    }
}
```

---

## 3. 日常运维

### 3.1 巡检清单

#### 每日巡检

| 检查项 | 检查命令 | 正常标准 | 异常处理 |
|--------|----------|----------|----------|
| 应用状态 | `curl http://localhost:8080/actuator/health` | {"status":"UP"} | 查看日志重启 |
| 服务进程 | `docker ps` / `kubectl get pods` | 全部 Running | 重启异常容器 |
| 磁盘空间 | `df -h` | < 80% | 清理日志/扩容 |
| 内存使用 | `free -h` | < 80% | 优化配置/扩容 |
| 错误日志 | `grep ERROR /app/logs/{project-name}.log` | 无新增错误 | 分析并修复 |

#### 每周巡检

| 检查项 | 检查方法 | 正常标准 |
|--------|----------|----------|
| 数据库连接池 | Grafana 仪表盘 | 使用率 < 80% |
| 慢查询分析 | MySQL slow log | 慢查询 < 10/天 |
| 备份验证 | 恢复测试 | 备份完整可用 |
| 安全补丁 | 系统更新检查 | 无高危漏洞 |
| 证书有效期 | `openssl x509 -in cert.pem -noout -dates` | > 30 天 |

#### 每月巡检

| 检查项 | 检查方法 | 正常标准 |
|--------|----------|----------|
| 性能基线 | 压测对比 | 性能下降 < 10% |
| 容量规划 | 增长趋势分析 | 容量充足 |
| 日志归档 | 检查归档策略 | 归档正常 |
| 监控覆盖 | 检查告警规则 | 覆盖全面 |

### 3.2 日志查看

#### 3.2.1 应用日志

```bash
# 实时查看日志
docker logs -f {project-name}-app

# 查看最近 100 行
docker logs --tail 100 {project-name}-app

# 查看特定时间段的日志
docker logs --since "2026-04-10T10:00:00" --until "2026-04-10T11:00:00" {project-name}-app

# 查看错误日志
docker logs {project-name}-app 2>&1 | grep ERROR

# 查看日志文件
tail -f /app/logs/{project-name}.log
```

#### 3.2.2 日志分析命令

```bash
# 统计错误数量
grep -c "ERROR" /app/logs/{project-name}.log

# 查找特定异常
grep "NullPointerException" /app/logs/{project-name}.log

# 统计接口响应时间
grep "Completed" /app/logs/{project-name}.log | awk '{print $NF}' | sort -n | tail -20

# 统计 QPS
awk '/Completed/ {print $1}' /app/logs/{project-name}.log | uniq -c
```

### 3.3 备份恢复

#### 3.3.1 数据库备份

```bash
#!/bin/bash
# backup-mysql.sh

BACKUP_DIR="/backup/mysql/$(date +%Y%m%d)"
DB_NAME="{project-name}"
DB_USER="backup"
DB_PASS="Backup@2026"
RETENTION_DAYS=30

# 创建备份目录
mkdir -p $BACKUP_DIR

# 执行全量备份
mysqldump -u$DB_USER -p$DB_PASS \
    --single-transaction \
    --routines \
    --triggers \
    --databases $DB_NAME \
    | gzip > $BACKUP_DIR/${DB_NAME}_$(date +%H%M%S).sql.gz

# 备份二进制日志（用于增量恢复）
mysqlbinlog --read-from-remote-server --raw --stop-never \
    mysql-bin.000001 > $BACKUP_DIR/binlog/

# 删除过期备份
find /backup/mysql -type d -mtime +$RETENTION_DAYS -exec rm -rf {} \;

echo "备份完成: $BACKUP_DIR"
```

#### 3.3.2 数据库恢复

```bash
#!/bin/bash
# restore-mysql.sh

BACKUP_FILE="$1"
DB_NAME="{project-name}"
DB_USER="root"
DB_PASS="Root@2026"

if [ -z "$BACKUP_FILE" ]; then
    echo "用法: $0 <备份文件路径>"
    exit 1
fi

# 停止应用（防止写入）
docker stop {project-name}-app

# 恢复数据
zcat $BACKUP_FILE | mysql -u$DB_USER -p$DB_PASS $DB_NAME

# 启动应用
docker start {project-name}-app

# 验证恢复
curl http://localhost:8080/actuator/health

echo "恢复完成"
```

#### 3.3.3 Redis 备份

```bash
# 手动触发 RDB 备份
docker exec {project-name}-redis redis-cli BGSAVE

# 复制 RDB 文件
docker cp {project-name}-redis:/data/dump.rdb /backup/redis/

# 配置 AOF 持久化（已在 docker-compose 中配置）
# appendonly yes
# appendfsync everysec
```

---

## 4. 故障处理

### 4.1 常见问题及解决方案

#### 问题 1：应用无法启动

**症状**：容器启动后立即退出

**排查步骤**：
```bash
# 1. 查看容器日志
docker logs {project-name}-app

# 2. 检查端口占用
netstat -tlnp | grep 8080

# 3. 检查配置文件
docker exec {project-name}-app cat /app/config/application.yml

# 4. 检查依赖服务
docker ps | grep -E "mysql|redis"
```

**常见原因**：
- 端口冲突
- 数据库连接失败
- 配置文件错误
- 内存不足

#### 问题 2：数据库连接池耗尽

**症状**：应用响应缓慢，出现 `ConnectionPoolTimeoutException`

**排查步骤**：
```bash
# 1. 查看当前连接数
docker exec {project-name}-mysql mysql -uroot -p -e "SHOW PROCESSLIST;"

# 2. 查看连接池状态
curl http://localhost:8080/actuator/metrics/jdbc.connections.active

# 3. 检查慢查询
docker exec {project-name}-mysql mysql -uroot -p -e "SELECT * FROM mysql.slow_log ORDER BY start_time DESC LIMIT 10;"
```

**解决方案**：
1. 增加连接池大小
2. 优化慢查询
3. 检查连接泄漏
4. 增加数据库连接数限制

#### 问题 3：Redis 连接失败

**症状**：缓存功能异常，大量查询直接走数据库

**排查步骤**：
```bash
# 1. 检查 Redis 服务状态
docker ps | grep redis

# 2. 测试 Redis 连接
docker exec {project-name}-redis redis-cli PING

# 3. 查看 Redis 日志
docker logs {project-name}-redis

# 4. 检查内存使用
docker exec {project-name}-redis redis-cli INFO memory
```

**解决方案**：
1. 重启 Redis 服务
2. 增加内存限制
3. 检查网络连通性
4. 检查密码配置

#### 问题 4：内存溢出 (OOM)

**症状**：应用被系统杀死，日志中出现 `OutOfMemoryError`

**排查步骤**：
```bash
# 1. 查看系统日志
dmesg | grep -i "killed process"

# 2. 分析堆转储文件
jmap -dump:format=b,file=heap.hprof <pid>
jhat heap.hprof

# 3. 查看 JVM 内存使用
curl http://localhost:8080/actuator/metrics/jvm.memory.used
```

**解决方案**：
1. 增加 JVM 堆内存
2. 优化代码，减少内存占用
3. 检查内存泄漏
4. 增加物理内存或容器内存限制

### 4.2 应急预案

#### 4.2.1 服务宕机应急

```bash
#!/bin/bash
# emergency-restart.sh

echo "执行紧急重启..."

# 1. 保存现场
docker logs {project-name}-app > /tmp/{project-name}-crash-$(date +%Y%m%d%H%M%S).log 2>&1

# 2. 停止服务
docker-compose down

# 3. 清理资源
docker system prune -f

# 4. 重新启动
docker-compose up -d

# 5. 验证服务
sleep 30
if curl -f http://localhost:8080/actuator/health > /dev/null 2>&1; then
    echo "服务恢复成功"
else
    echo "服务恢复失败，请人工介入"
    exit 1
fi
```

#### 4.2.2 数据库故障切换

```bash
#!/bin/bash
# mysql-failover.sh

# 当主库故障时，将从库提升为主库

MASTER_HOST="mysql-master"
SLAVE_HOST="mysql-slave"

# 1. 检查主库状态
if mysql -h$MASTER_HOST -uroot -p -e "SELECT 1;" > /dev/null 2>&1; then
    echo "主库正常，无需切换"
    exit 0
fi

echo "主库故障，执行切换..."

# 2. 在从库上停止复制
mysql -h$SLAVE_HOST -uroot -p -e "STOP SLAVE;"

# 3. 将从库提升为主库
mysql -h$SLAVE_HOST -uroot -p -e "RESET SLAVE ALL;"

# 4. 更新应用配置（指向新的主库）
sed -i "s/$MASTER_HOST/$SLAVE_HOST/g" /app/config/application.yml

# 5. 重启应用
docker restart {project-name}-app

echo "切换完成，新的主库: $SLAVE_HOST"
```

#### 4.2.3 流量降级方案

```nginx
# 在 Nginx 中配置降级
server {
    location /api/ {
        # 当后端不可用时，返回静态降级页面
        error_page 502 503 504 = @fallback;
        
        proxy_pass http://{project-name}_backend;
    }
    
    location @fallback {
        return 503 '{"code": 503, "message": "服务暂时不可用，请稍后重试"}';
        add_header Content-Type application/json;
    }
}
```

---

## 5. 性能优化

### 5.1 JVM 调优

#### 5.1.1 推荐配置

```bash
# 生产环境推荐 JVM 参数
JAVA_OPTS="
    -server
    -Xms4g -Xmx4g
    -XX:+UseG1GC
    -XX:MaxGCPauseMillis=200
    -XX:+DisableExplicitGC
    -XX:+ParallelRefProcEnabled
    -XX:+AlwaysPreTouch
    -XX:+HeapDumpOnOutOfMemoryError
    -XX:HeapDumpPath=/app/logs/heapdump.hprof
    -XX:ErrorFile=/app/logs/hs_err_pid%p.log
    -Xlog:gc*:file=/app/logs/gc.log:time:filecount=5,filesize=100m
    -Djava.security.egd=file:/dev/./urandom
    -Dfile.encoding=UTF-8
    -Duser.timezone=Asia/Shanghai
"
```

#### 5.1.2 GC 优化

| 场景 | 推荐 GC | 参数 |
|------|---------|------|
| 低延迟要求 | G1 | `-XX:+UseG1GC -XX:MaxGCPauseMillis=100` |
| 大堆内存 | ZGC | `-XX:+UseZGC` |
| 吞吐量优先 | Parallel | `-XX:+UseParallelGC` |

### 5.2 数据库优化

#### 5.2.1 MySQL 配置优化

```ini
[mysqld]
# 缓冲池配置（建议为物理内存的 50-70%）
innodb_buffer_pool_size = 4G
innodb_buffer_pool_instances = 4

# 日志配置
innodb_log_file_size = 512M
innodb_log_files_in_group = 2
innodb_flush_log_at_trx_commit = 2

# 连接配置
max_connections = 500
max_connect_errors = 1000
wait_timeout = 600
interactive_timeout = 600

# 查询缓存（MySQL 8.0 已移除）
# 使用连接池替代

# 临时表配置
tmp_table_size = 64M
max_heap_table_size = 64M

# 慢查询日志
slow_query_log = 1
slow_query_log_file = /var/log/mysql/slow.log
long_query_time = 1
```

#### 5.2.2 SQL 优化建议

```sql
-- 1. 添加必要索引
CREATE INDEX idx_user_username ON sys_user(username);
CREATE INDEX idx_user_status ON sys_user(status);

-- 2. 查询优化示例
-- 优化前
SELECT * FROM sys_user WHERE username LIKE '%admin%';

-- 优化后
SELECT id, username, email, status FROM sys_user 
WHERE username LIKE 'admin%';

-- 3. 使用覆盖索引
SELECT id, username FROM sys_user WHERE username = 'admin';
-- 确保 username 上有索引
```

### 5.3 缓存优化

#### 5.3.1 Redis 配置优化

```bash
# redis.conf

# 内存配置
maxmemory 2gb
maxmemory-policy allkeys-lru

# 持久化配置
save 900 1
save 300 10
save 60 10000

# AOF 配置
appendonly yes
appendfsync everysec
no-appendfsync-on-rewrite yes
auto-aof-rewrite-percentage 100
auto-aof-rewrite-min-size 64mb

# 客户端配置
timeout 300
tcp-keepalive 60
```

#### 5.3.2 缓存策略

| 数据类型 | 缓存策略 | TTL | 更新策略 |
|----------|----------|-----|----------|
| 用户会话 | 分布式缓存 | 2h | 延迟删除 |
| 用户权限 | 本地 + 分布式 | 30min | 主动更新 |
| 角色权限 | 分布式缓存 | 1h | 主动更新 |
| 系统配置 | 本地缓存 | 10min | 定时刷新 |

---

## 6. 版本升级流程

### 6.1 升级前准备

```bash
# 1. 检查当前版本
curl http://localhost:8080/actuator/info

# 2. 备份数据
./backup-mysql.sh
./backup-redis.sh

# 3. 备份配置文件
cp application.yml application.yml.bak.$(date +%Y%m%d)

# 4. 检查升级文档
# 阅读 CHANGELOG.md 了解版本变更

# 5. 在测试环境验证
# 执行全量测试
```

### 6.2 滚动升级步骤

```bash
#!/bin/bash
# rolling-upgrade.sh

NEW_VERSION="1.1.0"
NAMESPACE="{project-name}-prod"
DEPLOYMENT="{project-name}"

# 1. 更新镜像
echo "更新镜像到版本 $NEW_VERSION..."
kubectl set image deployment/$DEPLOYMENT \
    app={registry}/{namespace}/{project-name}:$NEW_VERSION \
    -n $NAMESPACE

# 2. 监控滚动更新
echo "监控滚动更新..."
kubectl rollout status deployment/$DEPLOYMENT -n $NAMESPACE --timeout=300s

# 3. 验证新版本
echo "验证新版本..."
sleep 10
if kubectl get pods -n $NAMESPACE | grep -q "0/1"; then
    echo "升级失败，执行回滚"
    kubectl rollout undo deployment/$DEPLOYMENT -n $NAMESPACE
    exit 1
fi

# 4. 健康检查
echo "执行健康检查..."
for i in {1..5}; do
    if curl -f http://{project-name}.company.com/actuator/health > /dev/null 2>&1; then
        echo "健康检查通过"
        break
    fi
    echo "等待健康检查... ($i/5)"
    sleep 10
done

echo "升级完成"
```

### 6.3 升级后验证

| 验证项 | 验证方法 | 预期结果 |
|--------|----------|----------|
| 版本号 | `/actuator/info` | 显示新版本 |
| 健康状态 | `/actuator/health` | {"status":"UP"} |
| 功能测试 | 执行测试用例 | 全部通过 |
| 性能测试 | 压测对比 | 性能不下降 |
| 监控数据 | Grafana 仪表盘 | 数据正常 |

---

## 7. 回滚方案

### 7.1 自动回滚触发条件

| 触发条件 | 检测方式 | 回滚动作 |
|----------|----------|----------|
| 健康检查失败 | HTTP 探测 | 自动回滚 |
| 错误率过高 | 监控告警 | 人工确认后回滚 |
| 响应时间过长 | 监控告警 | 人工确认后回滚 |
| 内存溢出 | 应用崩溃 | 自动回滚 |

### 7.2 回滚操作步骤

#### 7.2.1 Docker Compose 回滚

```bash
#!/bin/bash
# rollback-docker.sh

PREVIOUS_VERSION="1.0.0"

echo "回滚到版本 $PREVIOUS_VERSION..."

# 1. 停止当前版本
docker-compose down

# 2. 切换到旧版本镜像
export IMAGE_TAG=$PREVIOUS_VERSION

# 3. 启动旧版本
docker-compose up -d

# 4. 验证回滚
sleep 30
curl http://localhost:8080/actuator/health

echo "回滚完成"
```

#### 7.2.2 Kubernetes 回滚

```bash
#!/bin/bash
# rollback-k8s.sh

NAMESPACE="{project-name}-prod"
DEPLOYMENT="{project-name}"

echo "查看历史版本..."
kubectl rollout history deployment/$DEPLOYMENT -n $NAMESPACE

# 回滚到上一个版本
echo "执行回滚..."
kubectl rollout undo deployment/$DEPLOYMENT -n $NAMESPACE

# 监控回滚进度
echo "监控回滚进度..."
kubectl rollout status deployment/$DEPLOYMENT -n $NAMESPACE --timeout=300s

# 验证回滚
echo "验证回滚结果..."
kubectl get pods -n $NAMESPACE
curl http://{project-name}.company.com/actuator/info

echo "回滚完成"
```

#### 7.2.3 数据库回滚

```bash
#!/bin/bash
# rollback-database.sh

BACKUP_FILE="/backup/mysql/20260410/{project-name}_120000.sql.gz"

echo "警告: 这将恢复数据库到备份时间点，期间的数据将丢失！"
read -p "确认执行回滚? (yes/no): " confirm

if [ "$confirm" != "yes" ]; then
    echo "取消回滚"
    exit 0
fi

# 1. 停止应用
docker-compose stop app

# 2. 恢复数据库
./restore-mysql.sh $BACKUP_FILE

# 3. 启动应用
docker-compose start app

echo "数据库回滚完成"
```

### 7.3 回滚验证清单

- [ ] 应用正常启动
- [ ] 健康检查通过
- [ ] 数据库连接正常
- [ ] 缓存连接正常
- [ ] 核心功能正常
- [ ] 监控数据正常
- [ ] 日志无异常

---

## 附录

### A. 常用命令速查

```bash
# 查看应用状态
curl http://localhost:8080/actuator/health

# 查看应用信息
curl http://localhost:8080/actuator/info

# 查看指标
curl http://localhost:8080/actuator/metrics

# 查看日志
docker logs -f {project-name}-app

# 进入容器
docker exec -it {project-name}-app sh

# 查看进程
ps aux | grep java

# 查看端口占用
netstat -tlnp | grep 8080
```

### B. 联系信息

| 角色 | 联系方式 | 职责 |
|------|----------|------|
| 运维值班 | oncall@company.com | 7x24 值班 |
| 后端团队 | backend@company.com | 应用问题 |
| DBA 团队 | dba@company.com | 数据库问题 |
| 安全团队 | security@company.com | 安全问题 |

---

**文档结束**
