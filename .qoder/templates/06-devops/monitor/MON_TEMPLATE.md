<!--
=============================================================================
模板使用说明
=============================================================================
本模板用于创建项目的监控告警配置文档。

占位符替换说明：
- {项目名称}      → 项目中文名称（如：权限管理系统）
- {project-name}  → 项目英文名称（kebab-case，如：perm-auth）
- {ProjectName}   → 项目英文名称（PascalCase，如：PermAuth）
- {project-prefix} → 指标前缀（如：permauth）
- {版本号}        → 文档版本号（如：V1.0）
- {日期}          → 文档创建日期（如：2026-04-10）

使用方法：
1. 复制本模板到 docs/06-devops/monitor/MON_{项目名称}_v{版本号}.md
2. 替换所有占位符
3. 根据实际项目调整监控指标、告警阈值等
=============================================================================
-->

# {项目名称} - 监控告警配置文档

**版本**: {版本号}  
**日期**: {日期}  
**作者**: DevOps Engineer  
**状态**: 正式发布

---

## 目录

1. [监控体系概述](#1-监控体系概述)
2. [监控指标定义](#2-监控指标定义)
3. [告警规则配置](#3-告警规则配置)
4. [告警分级体系](#4-告警分级体系)
5. [通知渠道配置](#5-通知渠道配置)
6. [Prometheus 配置](#6-prometheus-配置)
7. [Grafana 仪表盘](#7-grafana-仪表盘)
8. [AlertManager 配置](#8-alertmanager-配置)
9. [监控运维指南](#9-监控运维指南)

---

## 1. 监控体系概述

### 1.1 监控架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                         数据采集层                               │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
│  │  Micrometer │  │  JMX Exp    │  │      Node Exporter      │  │
│  │  应用指标    │  │  JVM 指标    │  │      系统指标            │  │
│  └──────┬──────┘  └──────┬──────┘  └───────────┬─────────────┘  │
│         │                │                      │                │
└─────────┼────────────────┼──────────────────────┼────────────────┘
          │                │                      │
          ▼                ▼                      ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Prometheus 时序数据库                        │
│              （指标存储、查询、告警规则评估）                      │
└───────────────────────────┬─────────────────────────────────────┘
                            │
            ┌───────────────┼───────────────┐
            ▼               ▼               ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│    Grafana    │   │ AlertManager  │   │   日志系统     │
│   可视化仪表盘   │   │   告警管理     │   │  ELK/Loki    │
└───────────────┘   └───────┬───────┘   └───────────────┘
                            │
            ┌───────────────┼───────────────┐
            ▼               ▼               ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│    邮件通知    │   │   钉钉通知     │   │   企业微信     │
└───────────────┘   └───────────────┘   └───────────────┘
```

### 1.2 监控覆盖范围

| 监控层级 | 监控对象 | 采集方式 | 采集频率 |
|----------|----------|----------|----------|
| 基础设施 | 服务器 CPU、内存、磁盘、网络 | Node Exporter | 15s |
| 中间件 | MySQL、Redis、Nginx | Exporter | 15s |
| 应用服务 | JVM、HTTP 接口、业务指标 | Micrometer | 15s |
| 业务监控 | 登录、权限校验、用户操作 | 应用埋点 | 实时 |

---

## 2. 监控指标定义

### 2.1 系统指标

#### 2.1.1 服务器资源

| 指标名称 | 指标类型 | 说明 | 采集来源 |
|----------|----------|------|----------|
| `node_cpu_usage` | Gauge | CPU 使用率 (%) | node_exporter |
| `node_memory_usage` | Gauge | 内存使用率 (%) | node_exporter |
| `node_disk_usage` | Gauge | 磁盘使用率 (%) | node_exporter |
| `node_disk_io_read` | Counter | 磁盘读取速率 (MB/s) | node_exporter |
| `node_disk_io_write` | Counter | 磁盘写入速率 (MB/s) | node_exporter |
| `node_network_receive` | Counter | 网络接收速率 (MB/s) | node_exporter |
| `node_network_transmit` | Counter | 网络发送速率 (MB/s) | node_exporter |
| `node_load1` | Gauge | 1分钟平均负载 | node_exporter |
| `node_filefd_allocated` | Gauge | 已分配文件描述符 | node_exporter |

#### 2.1.2 MySQL 数据库

| 指标名称 | 指标类型 | 说明 | 告警阈值 |
|----------|----------|------|----------|
| `mysql_up` | Gauge | MySQL 服务状态 | = 0 |
| `mysql_global_status_threads_connected` | Gauge | 当前连接数 | > 400 |
| `mysql_global_status_slow_queries` | Counter | 慢查询数量 | 增量 > 10/5min |
| `mysql_global_status_innodb_row_lock_waits` | Counter | 行锁等待次数 | 增量 > 5/5min |
| `mysql_global_status_uptime` | Counter | 运行时间 | - |
| `mysql_global_variables_max_connections` | Gauge | 最大连接数配置 | - |

#### 2.1.3 Redis 缓存

| 指标名称 | 指标类型 | 说明 | 告警阈值 |
|----------|----------|------|----------|
| `redis_up` | Gauge | Redis 服务状态 | = 0 |
| `redis_memory_used_bytes` | Gauge | 已使用内存 | > 400MB |
| `redis_memory_max_bytes` | Gauge | 最大内存限制 | - |
| `redis_connected_clients` | Gauge | 当前连接数 | > 100 |
| `redis_keyspace_hits` | Counter | 键命中次数 | - |
| `redis_keyspace_misses` | Counter | 键未命中次数 | - |
| `redis_instantaneous_ops_per_sec` | Gauge | 每秒操作数 | > 10000 |

### 2.2 应用指标

#### 2.2.1 JVM 指标

| 指标名称 | 指标类型 | 说明 | 告警阈值 |
|----------|----------|------|----------|
| `jvm_memory_used_bytes` | Gauge | JVM 已使用内存 | > 80% |
| `jvm_memory_max_bytes` | Gauge | JVM 最大内存 | - |
| `jvm_gc_pause_seconds_count` | Counter | GC 暂停次数 | > 10/min |
| `jvm_gc_pause_seconds_sum` | Counter | GC 暂停总时间 | - |
| `jvm_threads_live` | Gauge | 活跃线程数 | > 500 |
| `jvm_classes_loaded` | Gauge | 已加载类数量 | - |
| `jvm_buffer_memory_used_bytes` | Gauge | 堆外内存使用 | > 100MB |

#### 2.2.2 HTTP 接口指标

| 指标名称 | 指标类型 | 说明 | 告警阈值 |
|----------|----------|------|----------|
| `http_server_requests_seconds_count` | Counter | HTTP 请求总数 | - |
| `http_server_requests_seconds_sum` | Counter | HTTP 请求总耗时 | - |
| `http_server_requests_seconds_max` | Gauge | HTTP 请求最大耗时 | > 5s |
| `http_server_requests_seconds_bucket` | Histogram | HTTP 请求耗时分布 | - |
| `http_server_requests_seconds_count{status=~"5.."}` | Counter | 5xx 错误数 | 增量 > 10/5min |
| `http_server_requests_seconds_count{status=~"4.."}` | Counter | 4xx 错误数 | 增量 > 100/5min |

#### 2.2.3 Tomcat 指标

| 指标名称 | 指标类型 | 说明 | 告警阈值 |
|----------|----------|------|----------|
| `tomcat_sessions_active_current` | Gauge | 当前活跃会话数 | > 1000 |
| `tomcat_threads_busy` | Gauge | 忙碌线程数 | > 100 |
| `tomcat_threads_config_max` | Gauge | 最大线程数配置 | - |

### 2.3 业务指标

#### 2.3.1 核心业务指标

| 指标名称 | 指标类型 | 说明 | 业务意义 |
|----------|----------|------|----------|
| `{project-prefix}_login_total` | Counter | 登录请求总数 | 监控登录流量 |
| `{project-prefix}_login_success_total` | Counter | 登录成功数 | 计算登录成功率 |
| `{project-prefix}_login_failure_total` | Counter | 登录失败数 | 识别异常登录 |
| `{project-prefix}_logout_total` | Counter | 登出请求数 | 会话管理 |
| `{project-prefix}_token_refresh_total` | Counter | Token 刷新数 | Token 使用情况 |
| `{project-prefix}_api_request_total` | Counter | API 请求总数 | 系统负载监控 |
| `{project-prefix}_api_request_duration` | Histogram | API 请求耗时 | 性能监控 |

#### 2.3.2 用户操作指标

| 指标名称 | 指标类型 | 说明 | 业务意义 |
|----------|----------|------|----------|
| `{project-prefix}_user_create_total` | Counter | 用户创建数 | 用户增长 |
| `{project-prefix}_user_update_total` | Counter | 用户更新数 | 操作频率 |
| `{project-prefix}_data_query_total` | Counter | 数据查询数 | 查询负载 |
| `{project-prefix}_data_modify_total` | Counter | 数据修改数 | 写操作频率 |

---

## 3. 告警规则配置

### 3.1 告警规则文件

```yaml
# prometheus-rules.yml
groups:
  # ========================================================================
  # 系统级告警
  # ========================================================================
  - name: system-alerts
    rules:
      # CPU 使用率过高
      - alert: HighCPUUsage
        expr: 100 - (avg by(instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 80
        for: 5m
        labels:
          severity: warning
          team: ops
        annotations:
          summary: "服务器 CPU 使用率过高"
          description: "实例 {{ $labels.instance }} CPU 使用率超过 80%，当前值: {{ $value }}%"
          runbook_url: "https://wiki.company.com/runbooks/high-cpu"

      # 内存使用率过高
      - alert: HighMemoryUsage
        expr: (node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes) / node_memory_MemTotal_bytes * 100 > 85
        for: 5m
        labels:
          severity: warning
          team: ops
        annotations:
          summary: "服务器内存使用率过高"
          description: "实例 {{ $labels.instance }} 内存使用率超过 85%，当前值: {{ $value }}%"

      # 磁盘使用率过高
      - alert: HighDiskUsage
        expr: (node_filesystem_size_bytes{mountpoint="/"} - node_filesystem_avail_bytes{mountpoint="/"}) / node_filesystem_size_bytes{mountpoint="/"} * 100 > 85
        for: 5m
        labels:
          severity: critical
          team: ops
        annotations:
          summary: "服务器磁盘使用率过高"
          description: "实例 {{ $labels.instance }} 磁盘使用率超过 85%，当前值: {{ $value }}%"

      # 系统负载过高
      - alert: HighSystemLoad
        expr: node_load1 / count(node_cpu_seconds_total{mode="idle"}) without (cpu,mode) > 2
        for: 5m
        labels:
          severity: warning
          team: ops
        annotations:
          summary: "系统负载过高"
          description: "实例 {{ $labels.instance }} 1分钟负载过高，当前值: {{ $value }}"

  # ========================================================================
  # 应用级告警
  # ========================================================================
  - name: application-alerts
    rules:
      # 应用宕机
      - alert: ApplicationDown
        expr: up{job="{project-name}-app"} == 0
        for: 1m
        labels:
          severity: critical
          team: backend
        annotations:
          summary: "{ProjectName} 应用不可用"
          description: "实例 {{ $labels.instance }} 已宕机超过 1 分钟"

      # HTTP 错误率过高
      - alert: HighHttpErrorRate
        expr: |
          sum(rate(http_server_requests_seconds_count{job="{project-name}-app",status=~"5.."}[5m])) 
          / 
          sum(rate(http_server_requests_seconds_count{job="{project-name}-app"}[5m])) * 100 > 5
        for: 2m
        labels:
          severity: critical
          team: backend
        annotations:
          summary: "HTTP 5xx 错误率过高"
          description: "应用 {{ $labels.instance }} 5xx 错误率超过 5%，当前值: {{ $value }}%"

      # 响应时间过长
      - alert: HighResponseTime
        expr: histogram_quantile(0.95, sum(rate(http_server_requests_seconds_bucket{job="{project-name}-app"}[5m])) by (le,instance)) > 2
        for: 5m
        labels:
          severity: warning
          team: backend
        annotations:
          summary: "HTTP 响应时间过长"
          description: "实例 {{ $labels.instance }} P95 响应时间超过 2 秒，当前值: {{ $value }}s"

      # QPS 异常波动
      - alert: QPSAnomaly
        expr: |
          abs(
            sum(rate(http_server_requests_seconds_count[5m])) 
            - avg_over_time(sum(rate(http_server_requests_seconds_count[5m]))[1h:5m])
          ) / avg_over_time(sum(rate(http_server_requests_seconds_count[5m]))[1h:5m]) > 0.5
        for: 5m
        labels:
          severity: warning
          team: backend
        annotations:
          summary: "QPS 异常波动"
          description: "应用流量异常，偏离历史平均值超过 50%"

  # ========================================================================
  # JVM 告警
  # ========================================================================
  - name: jvm-alerts
    rules:
      # 堆内存使用率过高
      - alert: HighJvmHeapUsage
        expr: jvm_memory_used_bytes{area="heap"} / jvm_memory_max_bytes{area="heap"} * 100 > 80
        for: 5m
        labels:
          severity: warning
          team: backend
        annotations:
          summary: "JVM 堆内存使用率过高"
          description: "实例 {{ $labels.instance }} 堆内存使用率超过 80%，当前值: {{ $value }}%"

      # GC 过于频繁
      - alert: FrequentGC
        expr: rate(jvm_gc_pause_seconds_count[5m]) > 0.5
        for: 5m
        labels:
          severity: warning
          team: backend
        annotations:
          summary: "GC 过于频繁"
          description: "实例 {{ $labels.instance }} GC 频率过高，每秒 {{ $value }} 次"

      # GC 暂停时间过长
      - alert: LongGCPause
        expr: histogram_quantile(0.99, sum(rate(jvm_gc_pause_seconds_bucket[5m])) by (le,instance)) > 1
        for: 3m
        labels:
          severity: critical
          team: backend
        annotations:
          summary: "GC 暂停时间过长"
          description: "实例 {{ $labels.instance }} GC 暂停时间 P99 超过 1 秒"

      # 线程数过多
      - alert: TooManyThreads
        expr: jvm_threads_live > 500
        for: 5m
        labels:
          severity: warning
          team: backend
        annotations:
          summary: "JVM 线程数过多"
          description: "实例 {{ $labels.instance }} 活跃线程数超过 500，当前值: {{ $value }}"

  # ========================================================================
  # 数据库告警
  # ========================================================================
  - name: database-alerts
    rules:
      # MySQL 宕机
      - alert: MySQLDown
        expr: mysql_up == 0
        for: 1m
        labels:
          severity: critical
          team: dba
        annotations:
          summary: "MySQL 服务不可用"
          description: "MySQL 实例 {{ $labels.instance }} 已宕机"

      # MySQL 连接数过高
      - alert: MySQLHighConnections
        expr: mysql_global_status_threads_connected / mysql_global_variables_max_connections * 100 > 80
        for: 5m
        labels:
          severity: warning
          team: dba
        annotations:
          summary: "MySQL 连接数过高"
          description: "MySQL 连接数使用率超过 80%，当前值: {{ $value }}%"

      # MySQL 慢查询过多
      - alert: MySQLSlowQueries
        expr: increase(mysql_global_status_slow_queries[5m]) > 10
        for: 5m
        labels:
          severity: warning
          team: dba
        annotations:
          summary: "MySQL 慢查询过多"
          description: "5分钟内慢查询数量: {{ $value }}"

      # Redis 宕机
      - alert: RedisDown
        expr: redis_up == 0
        for: 1m
        labels:
          severity: critical
          team: backend
        annotations:
          summary: "Redis 服务不可用"
          description: "Redis 实例 {{ $labels.instance }} 已宕机"

      # Redis 内存使用率过高
      - alert: RedisHighMemory
        expr: redis_memory_used_bytes / redis_memory_max_bytes * 100 > 80
        for: 5m
        labels:
          severity: warning
          team: backend
        annotations:
          summary: "Redis 内存使用率过高"
          description: "Redis 内存使用率超过 80%，当前值: {{ $value }}%"

      # Redis 连接数过高
      - alert: RedisHighConnections
        expr: redis_connected_clients > 100
        for: 5m
        labels:
          severity: warning
          team: backend
        annotations:
          summary: "Redis 连接数过高"
          description: "Redis 连接数超过 100，当前值: {{ $value }}"

  # ========================================================================
  # 业务告警
  # ========================================================================
  - name: business-alerts
    rules:
      # 登录失败率过高
      - alert: HighLoginFailureRate
        expr: |
          rate({project-prefix}_login_failure_total[5m]) 
          / 
          rate({project-prefix}_login_total[5m]) * 100 > 20
        for: 5m
        labels:
          severity: warning
          team: security
        annotations:
          summary: "登录失败率过高"
          description: "登录失败率超过 20%，可能存在暴力破解攻击"

      # API 请求耗时过长
      - alert: SlowAPIRequest
        expr: histogram_quantile(0.95, sum(rate({project-prefix}_api_request_duration_bucket[5m])) by (le)) > 0.5
        for: 5m
        labels:
          severity: warning
          team: backend
        annotations:
          summary: "API 请求耗时过长"
          description: "API 请求 P95 耗时超过 500ms"
```

---

## 4. 告警分级体系

### 4.1 告警级别定义

| 级别 | 名称 | 响应时间 | 通知方式 | 升级策略 |
|------|------|----------|----------|----------|
| P0 | 紧急 (Critical) | 5分钟内 | 电话 + 短信 + 钉钉 | 5分钟无响应升级至主管 |
| P1 | 高 (High) | 15分钟内 | 钉钉 + 邮件 | 30分钟无响应升级至经理 |
| P2 | 中 (Medium) | 30分钟内 | 钉钉 | 1小时无响应升级至主管 |
| P3 | 低 (Low) | 2小时内 | 邮件 | 工作日处理 |

### 4.2 告警级别映射

| 告警名称 | 级别 | 处理团队 |
|----------|------|----------|
| ApplicationDown | P0 | 后端团队 |
| MySQLDown | P0 | DBA 团队 |
| RedisDown | P0 | 后端团队 |
| HighHttpErrorRate | P0 | 后端团队 |
| LongGCPause | P0 | 后端团队 |
| HighCPUUsage | P1 | 运维团队 |
| HighMemoryUsage | P1 | 运维团队 |
| HighDiskUsage | P1 | 运维团队 |
| HighJvmHeapUsage | P1 | 后端团队 |
| MySQLHighConnections | P1 | DBA 团队 |
| HighResponseTime | P2 | 后端团队 |
| FrequentGC | P2 | 后端团队 |
| TooManyThreads | P2 | 后端团队 |
| RedisHighMemory | P2 | 后端团队 |
| MySQLSlowQueries | P2 | DBA 团队 |
| HighLoginFailureRate | P2 | 安全团队 |
| HighSystemLoad | P3 | 运维团队 |
| QPSAnomaly | P3 | 后端团队 |
| SlowAPIRequest | P3 | 后端团队 |

---

## 5. 通知渠道配置

### 5.1 邮件通知模板

```yaml
# alertmanager-email.tmpl
{{ define "email.subject" }}
[{{ .Status | toUpper }}{{ if eq .Status "firing" }}:{{ .Alerts.Firing | len }}{{ end }}] {{ .GroupLabels.alertname }}
{{ end }}

{{ define "email.body" }}
<h2>告警通知</h2>
<p><strong>状态:</strong> {{ .Status }}</p>
<p><strong>告警名称:</strong> {{ .GroupLabels.alertname }}</p>
<p><strong>严重程度:</strong> {{ .CommonLabels.severity }}</p>
<p><strong>时间:</strong> {{ .CommonAnnotations.timestamp }}</p>

<h3>告警详情</h3>
<table border="1">
  <tr>
    <th>实例</th>
    <th>描述</th>
    <th>值</th>
    <th>开始时间</th>
  </tr>
  {{ range .Alerts }}
  <tr>
    <td>{{ .Labels.instance }}</td>
    <td>{{ .Annotations.description }}</td>
    <td>{{ .Annotations.value }}</td>
    <td>{{ .StartsAt.Format "2006-01-02 15:04:05" }}</td>
  </tr>
  {{ end }}
</table>

<p><strong>查看详情:</strong> <a href="{{ .ExternalURL }}">AlertManager</a></p>
{{ end }}
```

### 5.2 钉钉通知模板

```json
{
  "msgtype": "markdown",
  "markdown": {
    "title": "{{ .Status }}: {{ .GroupLabels.alertname }}",
    "text": "## 告警通知\n\n**状态:** {{ if eq .Status \"firing\" }}🔴 触发{{ else }}🟢 恢复{{ end }}\n\n**告警名称:** {{ .GroupLabels.alertname }}\n\n**严重程度:** {{ .CommonLabels.severity }}\n\n**时间:** {{ .CommonAnnotations.timestamp }}\n\n---\n\n**告警详情:**\n{{ range .Alerts }}\n- **实例:** {{ .Labels.instance }}\n- **描述:** {{ .Annotations.description }}\n- **开始时间:** {{ .StartsAt.Format \"2006-01-02 15:04:05\" }}\n\n{{ end }}\n\n[查看详情]({{ .ExternalURL }})"
  },
  "at": {
    "isAtAll": false
  }
}
```

---

## 6. Prometheus 配置

### 6.1 主配置文件

```yaml
# prometheus.yml
global:
  scrape_interval: 15s
  evaluation_interval: 15s
  external_labels:
    cluster: {project-name}-prod
    replica: '{{.ExternalURL}}'

# 告警规则文件
rule_files:
  - /etc/prometheus/rules/*.yml

# 抓取配置
scrape_configs:
  # Prometheus 自身监控
  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']
    metrics_path: /metrics

  # {ProjectName} 应用监控
  - job_name: '{project-name}-app'
    static_configs:
      - targets: 
        - '{project-name}-app-1:8080'
        - '{project-name}-app-2:8080'
        - '{project-name}-app-3:8080'
    metrics_path: /actuator/prometheus
    scrape_interval: 15s
    scrape_timeout: 10s
    honor_labels: true

  # Node Exporter（系统监控）
  - job_name: 'node-exporter'
    static_configs:
      - targets:
        - 'node-exporter-1:9100'
        - 'node-exporter-2:9100'
        - 'node-exporter-3:9100'
    scrape_interval: 15s

  # MySQL Exporter
  - job_name: 'mysql-exporter'
    static_configs:
      - targets: ['mysql-exporter:9104']
    scrape_interval: 15s

  # Redis Exporter
  - job_name: 'redis-exporter'
    static_configs:
      - targets: ['redis-exporter:9121']
    scrape_interval: 15s

  # Nginx Exporter
  - job_name: 'nginx-exporter'
    static_configs:
      - targets: ['nginx-exporter:9113']
    scrape_interval: 15s

# 告警管理配置
alerting:
  alertmanagers:
    - static_configs:
        - targets: ['alertmanager:9093']
      timeout: 10s
      api_version: v2
```

### 6.2 记录规则

```yaml
# recording-rules.yml
groups:
  - name: {project-name}-recording-rules
    rules:
      # HTTP 请求速率
      - record: job:http_requests_total:rate5m
        expr: sum(rate(http_server_requests_seconds_count[5m])) by (job, status)
      
      # HTTP 平均响应时间
      - record: job:http_request_duration_seconds:avg
        expr: sum(rate(http_server_requests_seconds_sum[5m])) by (job) / sum(rate(http_server_requests_seconds_count[5m])) by (job)
      
      # HTTP P95 响应时间
      - record: job:http_request_duration_seconds:p95
        expr: histogram_quantile(0.95, sum(rate(http_server_requests_seconds_bucket[5m])) by (le, job))
      
      # JVM 堆内存使用率
      - record: job:jvm_heap_usage_percent
        expr: jvm_memory_used_bytes{area="heap"} / jvm_memory_max_bytes{area="heap"} * 100
      
      # 登录成功率
      - record: job:{project-prefix}_login_success_rate
        expr: rate({project-prefix}_login_success_total[5m]) / rate({project-prefix}_login_total[5m]) * 100
```

---

## 7. Grafana 仪表盘

### 7.1 仪表盘配置

```json
{
  "dashboard": {
    "id": null,
    "title": "{ProjectName} 应用监控",
    "tags": ["{project-name}", "application", "monitoring"],
    "timezone": "Asia/Shanghai",
    "refresh": "30s",
    "schemaVersion": 36,
    "version": 1,
    
    "panels": [
      {
        "id": 1,
        "title": "应用状态",
        "type": "stat",
        "targets": [
          {
            "expr": "up{job=\"{project-name}-app\"}",
            "legendFormat": "{{ instance }}"
          }
        ],
        "fieldConfig": {
          "defaults": {
            "mappings": [
              {"options": {"0": {"text": "Down", "color": "red"}}, "type": "value"},
              {"options": {"1": {"text": "Up", "color": "green"}}, "type": "value"}
            ]
          }
        },
        "gridPos": {"h": 4, "w": 6, "x": 0, "y": 0}
      },
      {
        "id": 2,
        "title": "QPS",
        "type": "stat",
        "targets": [
          {
            "expr": "sum(rate(http_server_requests_seconds_count{job=\"{project-name}-app\"}[1m]))",
            "legendFormat": "Requests/sec"
          }
        ],
        "gridPos": {"h": 4, "w": 6, "x": 6, "y": 0}
      },
      {
        "id": 3,
        "title": "平均响应时间",
        "type": "stat",
        "targets": [
          {
            "expr": "histogram_quantile(0.95, sum(rate(http_server_requests_seconds_bucket{job=\"{project-name}-app\"}[5m])) by (le)) * 1000",
            "legendFormat": "P95 (ms)"
          }
        ],
        "gridPos": {"h": 4, "w": 6, "x": 12, "y": 0}
      },
      {
        "id": 4,
        "title": "错误率",
        "type": "stat",
        "targets": [
          {
            "expr": "sum(rate(http_server_requests_seconds_count{job=\"{project-name}-app\",status=~\"5..\"}[5m])) / sum(rate(http_server_requests_seconds_count{job=\"{project-name}-app\"}[5m])) * 100",
            "legendFormat": "Error Rate (%)"
          }
        ],
        "gridPos": {"h": 4, "w": 6, "x": 18, "y": 0}
      },
      {
        "id": 5,
        "title": "HTTP 请求趋势",
        "type": "graph",
        "targets": [
          {
            "expr": "sum(rate(http_server_requests_seconds_count{job=\"{project-name}-app\"}[1m])) by (status)",
            "legendFormat": "{{ status }}"
          }
        ],
        "gridPos": {"h": 8, "w": 12, "x": 0, "y": 4}
      },
      {
        "id": 6,
        "title": "响应时间分布",
        "type": "graph",
        "targets": [
          {
            "expr": "histogram_quantile(0.50, sum(rate(http_server_requests_seconds_bucket{job=\"{project-name}-app\"}[5m])) by (le)) * 1000",
            "legendFormat": "P50"
          },
          {
            "expr": "histogram_quantile(0.95, sum(rate(http_server_requests_seconds_bucket{job=\"{project-name}-app\"}[5m])) by (le)) * 1000",
            "legendFormat": "P95"
          },
          {
            "expr": "histogram_quantile(0.99, sum(rate(http_server_requests_seconds_bucket{job=\"{project-name}-app\"}[5m])) by (le)) * 1000",
            "legendFormat": "P99"
          }
        ],
        "gridPos": {"h": 8, "w": 12, "x": 12, "y": 4}
      },
      {
        "id": 7,
        "title": "JVM 内存使用",
        "type": "graph",
        "targets": [
          {
            "expr": "jvm_memory_used_bytes{job=\"{project-name}-app\",area=\"heap\"} / 1024 / 1024",
            "legendFormat": "Heap Used (MB) - {{ instance }}"
          },
          {
            "expr": "jvm_memory_max_bytes{job=\"{project-name}-app\",area=\"heap\"} / 1024 / 1024",
            "legendFormat": "Heap Max (MB) - {{ instance }}"
          }
        ],
        "gridPos": {"h": 8, "w": 12, "x": 0, "y": 12}
      },
      {
        "id": 8,
        "title": "GC 情况",
        "type": "graph",
        "targets": [
          {
            "expr": "rate(jvm_gc_pause_seconds_count{job=\"{project-name}-app\"}[5m])",
            "legendFormat": "GC Rate - {{ instance }}"
          },
          {
            "expr": "histogram_quantile(0.99, sum(rate(jvm_gc_pause_seconds_bucket{job=\"{project-name}-app\"}[5m])) by (le)) * 1000",
            "legendFormat": "GC Time P99 (ms)"
          }
        ],
        "gridPos": {"h": 8, "w": 12, "x": 12, "y": 12}
      },
      {
        "id": 9,
        "title": "数据库连接池",
        "type": "graph",
        "targets": [
          {
            "expr": "hikaricp_connections_active{job=\"{project-name}-app\"}",
            "legendFormat": "Active - {{ instance }}"
          },
          {
            "expr": "hikaricp_connections_idle{job=\"{project-name}-app\"}",
            "legendFormat": "Idle - {{ instance }}"
          },
          {
            "expr": "hikaricp_connections_max{job=\"{project-name}-app\"}",
            "legendFormat": "Max - {{ instance }}"
          }
        ],
        "gridPos": {"h": 8, "w": 12, "x": 0, "y": 20}
      },
      {
        "id": 10,
        "title": "Redis 连接情况",
        "type": "graph",
        "targets": [
          {
            "expr": "redis_connected_clients",
            "legendFormat": "Connected Clients"
          },
          {
            "expr": "redis_memory_used_bytes / 1024 / 1024",
            "legendFormat": "Memory Used (MB)"
          }
        ],
        "gridPos": {"h": 8, "w": 12, "x": 12, "y": 20}
      }
    ]
  }
}
```

---

## 8. AlertManager 配置

### 8.1 主配置文件

```yaml
# alertmanager.yml
global:
  smtp_smarthost: 'smtp.company.com:587'
  smtp_from: 'alert@company.com'
  smtp_auth_username: 'alert@company.com'
  smtp_auth_password: 'your-email-password'
  smtp_require_tls: true
  
  # 钉钉 webhook
  dingtalk_api_url: 'https://oapi.dingtalk.com/robot/send'
  
  # 企业微信
  wechat_api_url: 'https://qyapi.weixin.qq.com/cgi-bin/'
  wechat_api_corp_id: 'your-corp-id'
  
  # 解决超时
  resolve_timeout: 5m

# 路由树
templates:
  - '/etc/alertmanager/templates/*.tmpl'

route:
  group_by: ['alertname', 'severity', 'team']
  group_wait: 30s
  group_interval: 5m
  repeat_interval: 4h
  receiver: 'default'
  
  routes:
    # P0 级别告警 - 立即通知
    - match:
        severity: critical
      receiver: 'p0-team'
      group_wait: 0s
      repeat_interval: 5m
      continue: true
    
    # 按团队路由
    - match:
        team: backend
      receiver: 'backend-team'
      routes:
        - match:
            severity: critical
          receiver: 'backend-p0'
    
    - match:
        team: dba
      receiver: 'dba-team'
      routes:
        - match:
            severity: critical
          receiver: 'dba-p0'
    
    - match:
        team: ops
      receiver: 'ops-team'
    
    - match:
        team: security
      receiver: 'security-team'

# 抑制规则
inhibit_rules:
  # 高级别告警抑制低级别告警
  - source_match:
      severity: 'critical'
    target_match:
      severity: 'warning'
    equal: ['alertname', 'instance']
  
  # 同实例的宕机告警抑制其他告警
  - source_match:
      alertname: 'ApplicationDown'
    target_match_re:
      alertname: 'High.*|Frequent.*|TooMany.*'
    equal: ['instance']

# 接收器配置
receivers:
  # 默认接收器
  - name: 'default'
    email_configs:
      - to: 'devops@company.com'
        subject: '{{ template "email.subject" . }}'
        body: '{{ template "email.body" . }}'

  # P0 级别告警
  - name: 'p0-team'
    email_configs:
      - to: 'oncall@company.com,manager@company.com'
        subject: '[P0] {{ template "email.subject" . }}'
        body: '{{ template "email.body" . }}'
        send_resolved: true
    
    webhook_configs:
      - url: 'http://dingtalk-webhook:8060/dingtalk/p0/send'
        send_resolved: true
      
      - url: 'http://phone-call-service:8080/call'
        send_resolved: false

  # 后端团队
  - name: 'backend-team'
    email_configs:
      - to: 'backend@company.com'
        subject: '{{ template "email.subject" . }}'
        body: '{{ template "email.body" . }}'
    
    dingtalk_configs:
      - webhook_url: 'https://oapi.dingtalk.com/robot/send?access_token=xxx'
        title: '{{ template "dingtalk.title" . }}'
        message: '{{ template "dingtalk.message" . }}'

  - name: 'backend-p0'
    email_configs:
      - to: 'backend@company.com,backend-lead@company.com'
        subject: '[P0] {{ template "email.subject" . }}'
    
    dingtalk_configs:
      - webhook_url: 'https://oapi.dingtalk.com/robot/send?access_token=xxx'
        @mention_all: true

  # DBA 团队
  - name: 'dba-team'
    email_configs:
      - to: 'dba@company.com'
    
    dingtalk_configs:
      - webhook_url: 'https://oapi.dingtalk.com/robot/send?access_token=yyy'

  - name: 'dba-p0'
    email_configs:
      - to: 'dba@company.com,dba-lead@company.com'
        subject: '[P0] {{ template "email.subject" . }}'

  # 运维团队
  - name: 'ops-team'
    email_configs:
      - to: 'ops@company.com'
    
    dingtalk_configs:
      - webhook_url: 'https://oapi.dingtalk.com/robot/send?access_token=zzz'

  # 安全团队
  - name: 'security-team'
    email_configs:
      - to: 'security@company.com'
    
    dingtalk_configs:
      - webhook_url: 'https://oapi.dingtalk.com/robot/send?access_token=aaa'
```

---

## 9. 监控运维指南

### 9.1 日常巡检清单

| 检查项 | 检查频率 | 正常标准 | 检查方法 |
|--------|----------|----------|----------|
| Prometheus 服务状态 | 每日 | 运行中 | `systemctl status prometheus` |
| Grafana 服务状态 | 每日 | 运行中 | `systemctl status grafana-server` |
| AlertManager 服务状态 | 每日 | 运行中 | `systemctl status alertmanager` |
| 磁盘空间使用率 | 每日 | < 80% | `df -h` |
| 监控数据存储 | 每日 | 正常写入 | Prometheus UI |
| 告警规则有效性 | 每周 | 无语法错误 | `promtool check rules` |

### 9.2 常见问题处理

#### 问题 1：Prometheus 无法抓取目标

**症状**：Target 状态显示为 DOWN

**排查步骤**：
1. 检查目标服务是否正常运行
2. 检查网络连通性：`curl http://target:port/metrics`
3. 检查防火墙规则
4. 检查 Prometheus 配置：`promtool check config`

#### 问题 2：告警未触发

**症状**：指标满足条件但未收到告警

**排查步骤**：
1. 在 Prometheus UI 中验证表达式
2. 检查告警规则语法：`promtool check rules`
3. 检查 AlertManager 是否收到告警
4. 检查告警路由配置

#### 问题 3：磁盘空间不足

**症状**：Prometheus 数据目录占满磁盘

**解决方案**：
```bash
# 查看数据目录大小
du -sh /var/lib/prometheus

# 设置数据保留时间（保留 15 天）
--storage.tsdb.retention.time=15d

# 手动清理旧数据
rm -rf /var/lib/prometheus/*
```

### 9.3 监控扩容指南

#### 场景 1：增加新的应用实例

```yaml
# 修改 prometheus.yml
scrape_configs:
  - job_name: '{project-name}-app'
    static_configs:
      - targets: 
        - '{project-name}-app-1:8080'
        - '{project-name}-app-2:8080'
        - '{project-name}-app-3:8080'  # 新增实例
        - '{project-name}-app-4:8080'  # 新增实例
```

#### 场景 2：增加新的告警规则

1. 创建新的规则文件
2. 使用 `promtool check rules` 验证语法
3. 重新加载 Prometheus 配置：`curl -X POST http://localhost:9090/-/reload`

### 9.4 监控数据备份

```bash
#!/bin/bash
# backup-prometheus.sh

BACKUP_DIR="/backup/prometheus/$(date +%Y%m%d)"
mkdir -p $BACKUP_DIR

# 备份 Prometheus 数据
tar czf $BACKUP_DIR/prometheus-data.tar.gz /var/lib/prometheus

# 备份配置文件
tar czf $BACKUP_DIR/prometheus-config.tar.gz /etc/prometheus

# 备份 Grafana 配置
tar czf $BACKUP_DIR/grafana-config.tar.gz /etc/grafana /var/lib/grafana

# 保留最近 30 天的备份
find /backup/prometheus -type d -mtime +30 -exec rm -rf {} \;
```

---

**文档结束**
