---
name: project-generator
description: 根据系统功能模块描述创建完整的 Maven 后端工程结构，包括父工程、子工程及技术分层模块 (API/APP/DOMAIN/DUBBO)。适用于从零开始构建基于 Spring Boot 的微服务项目。
---

# 项目工程生成技能

## 技能概述

本技能用于根据系统功能模块描述**独立生成**完整的 Maven 后端工程结构。支持:

- **多层级工程结构**: 父工程 → 子工程 → 技术分层子模块
- **标准化技术分层**: API、APP、MAGAPP、DOMAIN、DUBBO 五层架构
- **完整的配置文件**: POM、Spring Boot 配置、部署脚本等
- **本地文件创建**: 直接在指定工作空间生成可运行的工程
- **Web/非 Web 模块区分**: 智能识别 `-web` 后缀，生成不同结构
- **可定制化**: 支持版本、包路径等参数配置
- **模块名称确认**: 生成前提示用户确认模块命名
- **技术选型确认**: Spring Boot 版本、架构方式、包路径三选一

**关键特性:**
- ✅ **非 Web 模块** (`xxx-module`): 生成技术分层子模块 (API/DOMAIN/APP/MAGAPP/DUBBO)
- ✅ **Web 模块** (`xxx-web`): 生成完整的 Spring Boot Web 应用 (包含启动类、配置文件)
- ✅ **数据模型清晰**: `project.basePackage` (项目级) + `module.basePackage` (模块级)
- ✅ **本地创建**: 直接在本地文件系统生成，无需依赖任何外部项目
- ✅ **独立实现**: 技能自主生成工程，不调用 code-generator 或其他项目

**重要说明:**
- 🚫 **不依赖 code-generator**: 技能独立实现，不编译、不运行 code-generator
- 🚫 **不执行 Maven 命令**: 直接创建文件，不需要 Maven 环境
- ✅ **纯文件操作**: 仅通过文件创建实现工程生成

## 核心特性

### ✨ 三大技术选型确认

1. **Spring Boot 版本选择**
   - Spring Boot 2.x（成熟稳定）
   - Spring Boot 3.x（最新特性）

2. **技术物理分层方式**
   - 单体应用（APP + DOMAIN）
   - 管理应用（APP + DOMAIN + MAGAPP）
   - 微服务 (DUBBO)（API + APP + MAGAPP + DOMAIN + DUBBO）

3. **基础包路径**
   - 默认：com.ucbigdata.wisdomdata
   - 自定义：灵活配置

### 🏗️ 灵活架构支持

| 架构类型 | 子模块 | 适用场景 |
|---------|--------|---------|
| 单体应用 | APP、DOMAIN | 传统单体项目 |
| 管理应用 | APP、DOMAIN、MAGAPP | 前后端分离项目 |
| 微服务 (DUBBO) | API、APP、MAGAPP、DOMAIN、DUBBO | 分布式微服务架构 |

## 核心架构

### 工程层级结构

```
{project-name}/                          # 父工程
├── pom.xml                              # 父 POM
├── {module-name}/                       # 业务子工程
│   ├── pom.xml                          # 子工程 POM
│   ├── {module-name}-api/               # API 层 (接口定义)
│   │   └── pom.xml
│   │   └── src/main/
│   │       ├── java/                    # Java 源代码
│   │       └── resources/               # 配置文件
│   ├── {module-name}-domain/            # 领域层 (业务逻辑)
│   │   └── pom.xml
│   │   └── src/main/
│   │       ├── java/                    # Java 源代码
│   │       └── resources/               # 配置文件
│   ├── {module-name}-app/               # 应用接口 (对外服务)
│   │   └── pom.xml
│   │   └── src/main/
│   │       ├── java/                    # Java 源代码
│   │       └── resources/               # 配置文件
│   ├── {module-name}-magapp/               # 管理接口 (对外服务)
│   │   └── pom.xml
│   │   └── src/main/
│   │       ├── java/                    # Java 源代码
│   │       └── resources/               # 配置文件
│   └── {module-name}-dubbo/             # Dubbo 层 (服务实现)
│       └── pom.xml
│   │   └── src/main/
│   │       ├── java/                    # Java 源代码
│   │       └── resources/               # 配置文件
```

### 技术分层说明

| 分层 | 名称 | 职责 | 依赖关系 |
|-----|------|------|---------|
| **API** | 编程接口层 | 定义接口、DTO、常量 | 无依赖 |
| **DOMAIN** | 领域层 | 领域模型、业务逻辑、Entity、Mapper、Service | 依赖 API |
| **APP** | 应用接口层 | Controller、对外服务、配置类 | 依赖 API + DOMAIN |
| **MAGAPP** | 管理接口层 | Controller、对外服务、配置类 | 依赖 API + DOMAIN |
| **DUBBO** | 服务实现层 | Dubbo 服务实现、RPC 配置 | 依赖 API + DOMAIN |

## 使用流程

### 步骤 1: 解析功能模块描述

**输入格式:**
```
-- {系统名称}
---- {模块 A}
------ {功能 A1}
------ {功能 A2}
---- {模块 B}
------ {功能 B1}
------ {功能 B2}
```

**解析规则:**
- `-- ` 开头：系统名称 (对应父工程)
- `---- ` 开头：模块名称 (对应子工程)
- `------ ` 开头：功能描述 (用于生成文档注释)

**解析示例:**
```
-- 指标管理系统
---- 分类管理模块
------ 指标分类管理
------ 分类树形结构维护
---- 配置管理模块
------ 系统配置项管理
------ 配置版本控制
```

解析结果:
- 系统：指标管理系统 (`indicator-system`)
- 模块 1: 分类管理模块 (`category`)
- 模块 2: 配置管理模块 (`config`)

### 步骤 2: ⭐ 项目名称确认（必需）

**在生成工程前，系统会提示您确认项目名称：**

```
📋 项目名称确认

从功能描述解析出以下项目：
- 指标管理系统 → indicator-system

请确认项目名称是否合适？
[✓] 确认使用上述项目名称
[✎] 修改项目名称
```

**为什么需要确认？**
- ✅ 确保项目名称符合业务实际
- ✅ 避免自动生成不符合团队规范
- ✅ 项目名称将作为父工程目录名和 artifactId

**命名规范:**
- 使用小写字母和中划线
- 格式：`{业务域}-{系统名}`
- 示例：`indicator-system`, `user-center`, `order-management`

### 步骤 3: ⭐ 模块名称确认及 Web 模块添加（必需）

**系统会自动添加一个 Web 模块并提示您确认所有模块：**

```
📋 模块名称确认

从功能描述解析出以下业务模块，并已自动添加 Web 应用模块：

业务模块 (非 Web):
1. 分类管理模块 → category-module
2. 配置管理模块 → config-module

Web 应用模块:
3. 指标管理系统 Web 应用 → indicator-system-web

请确认以上模块名称是否合适？
[✓] 确认使用上述模块名称
[✎] 修改模块名称
```

**Web 模块命名规则:**
- 默认添加一个 `-web` 后缀的 Web 模块
- 命名格式：`{project-name}-web`
- 示例：
  - 项目：`indicator-system` → Web 模块：`indicator-system-web`
  - 项目：`user-center` → Web 模块：`user-center-web`

**为什么需要 Web 模块？**
- ✅ Web 模块是独立的 Spring Boot 应用，可以独立部署和运行
- ✅ 整合所有非 Web 业务模块，提供统一的 REST API
- ✅ 包含完整的配置文件 (application.yml, logback-spring.xml 等)
- ✅ 可以直接通过 `mvn spring-boot:run` 启动

**模块类型说明:**
- **业务模块** (`xxx-module`): 非 Web 模块，包含业务逻辑，作为依赖库
- **Web 模块** (`xxx-web`): Web 应用模块，整合所有业务模块，对外提供服务

### 步骤 4: 🔧 技术选型确认（新增）

**系统会提示您确认以下 3 个关键技术选型：**

#### 3.1 Spring Boot 版本选择

```
📦 Spring Boot 版本选择：

选项 1: Spring Boot 2.x（默认）
  - 成熟稳定，生态完善
  - 使用 javax.* 包
  - 推荐：已有项目扩展

选项 2: Spring Boot 3.x
  - 最新特性，性能更优
  - 使用 jakarta.* 包
  - 推荐：全新项目

请选择 [1/2]:
```

**版本差异：**
| 特性 | Spring Boot 2.x | Spring Boot 3.x |
|-----|----------------|----------------|
| Java 版本 | 8/11 | 17+ |
| 包名 | javax.* | jakarta.* |
| 性能 | 标准 | 优化 20%+ |
| 模板 | v5.0.0 | v6.0.0-sb3 |

#### 3.2 技术物理分层方式

```
🏗️ 技术物理分层方式：

选项 1: 单体应用
  - 子模块：APP、DOMAIN
  - 适用：简单项目、快速开发
  - 特点：部署简单、维护方便

选项 2: 管理应用（默认）
  - 子模块：APP、DOMAIN、MAGAPP
  - 适用：中小型微服务项目
  - 特点：前后端分离、管理独立

选项 3: 微服务 (DUBBO)
  - 子模块：API、APP、MAGAPP、DOMAIN、DUBBO
  - 适用：大型分布式系统
  - 特点：服务治理、RPC 调用

请选择 [1/2/3]:
```

**分层说明：**
| 分层方式 | 子模块 | 依赖关系 | 适用场景 |
|---------|--------|---------|---------|
| **单体应用** | APP、DOMAIN | APP → DOMAIN | 传统单体项目 |
| **管理应用** | APP、DOMAIN、MAGAPP | APP → DOMAIN, MAGAPP → DOMAIN | 前后端分离项目 |
| **微服务 (DUBBO)** | API、APP、MAGAPP、DOMAIN、DUBBO | 完整依赖链 | 分布式微服务架构 |

#### 3.3 基础包路径

```
📦 基础包路径：

选项 1: com.ucbigdata.wisdomdata（默认）
  - 符合公司规范
  - 推荐：企业内部项目

选项 2: 用户自定义
  - 灵活定制
  - 推荐：开源项目、特殊需求

请选择 [1/2]:
```

**包路径规范：**
- **默认**: `com.ucbigdata.wisdomdata.{项目}.{模块}`
- **自定义**: `{公司}.{业务域}.{项目}.{模块}`
- **示例**: `com.ucbigdata.wisdomdata.user.app`

### 步骤 5: 收集工程参数

**核心数据模型:**

```java
// 1. ProjectMeta - 项目级元数据
ProjectMeta {
    String name;              // 项目名称：indicator-system
    String basePackage;       // 项目基础包路径：com.ucbigdata.wisdomdata.indicator
    String version;           // 项目版本：1.0.0-SNAPSHOT
    List<ModuleMeta> moduleMetas;  // 包含的模块列表
}

// 2. ModuleMeta - 模块级元数据  
ModuleMeta {
    String name;              // 模块名：category
    String moduleName;        // 模块工程名：category-module 或 category-web
    String basePackage;       // 模块包路径：com.ucbigdata.wisdomdata.indicator.category
    String description;       // 模块描述：分类管理模块
    List<SubModuleMeta> subModules;  // 技术分层子模块
}

// 3. SubModuleMeta - 子模块元数据
SubModuleMeta {
    String name;              // 子模块名：category-module-app
    String description;       // 子模块描述：分类管理模块 - 应用接口层
    ModuleMeta moduleMeta;    // 所属父模块
}
```

**包路径规则:**

```
# project.basePackage (项目级)
com.ucbigdata.wisdomdata.{project-name}

# module.basePackage (模块级)  
com.ucbigdata.wisdomdata.{project-name}.{module-name}

# 完整示例:
projectName = "indicator-system"
project.basePackage = "com.ucbigdata.wisdomdata.indicator"

moduleName = "category-module"
module.basePackage = "com.ucbigdata.wisdomdata.indicator.category"

# Web 模块的启动类包路径
package com.ucbigdata.wisdomdata.indicator.category.web;
```

**必需参数:**
```yaml
projectName: indicator-system          # 项目名称 (英文，中划线分隔)
projectVersion: 1.0.0-SNAPSHOT         # 项目版本
templateVersion: v5.0.0                # 模板版本 (根据 Spring Boot 版本自动选择)
frameworkVersion: 5.0.0                # 框架版本
casVersion: 5.0.0                      # CAS 版本
basePackage: com.ucbigdata.wisdomdata.indicator  # project.basePackage
description: 指标管理系统               # 项目描述
modules:                               # 模块列表
  - name: category                     # 模块名 (英文)
    moduleName: category-module        # 模块工程名
    basePackage: com.ucbigdata.wisdomdata.indicator.category  # module.basePackage
    description: 分类管理模块           # 模块描述
```

### 步骤 6: 生成工程结构 (本地文件创建)

**⭐ 独立性保证:**
- ✅ **只使用基础文件操作**: `mkdirs()`, `createNewFile()`, `writeFile()`
- ✅ **不需要 Maven 环境**: 不执行任何 Maven 命令
- ✅ **不需要编译**: 不编译任何 Java 代码
- ✅ **纯本地操作**: 所有操作都在本地工作空间完成

**⚠️ 关键提示:**
- ✅ **必须创建完整的 Maven 目录结构**,包括 `src/main/java`, `src/main/resources`, `src/test/java`, `src/test/resources`
- ❌ **不能只生成 POM 文件**,必须同时创建目录结构
- 📁 **每个子模块都必须有独立且完整的目录结构**

**核心逻辑:**

```java
// 1. 准备项目元数据
ProjectMeta projectMeta = buildProjectMeta(paramBean);

// 2. 在本地工作空间创建目录
File projectDir = new File(workspacePath, projectMeta.getName());
projectDir.mkdirs();

// 3. 生成父工程文件
generateParentProjectFiles(projectDir, projectMeta);

// 4. 遍历模块生成子工程 ⭐ 关键步骤
for (ModuleMeta module : projectMeta.getModuleMetas()) {
    // 4.1 判断是否为 Web 模块
    boolean isWebModule = module.getModuleName().endsWith("-web");
    
    if (isWebModule) {
        // Web 模块：生成完整的 Web 配置 ⭐ 包含部署脚本
        generateWebModule(projectDir, module);
    } else {
        // 非 Web 模块：生成子模块结构 ⭐ 必须包含目录创建
        generateSubModules(projectDir, module);
    }
}
```

**详细步骤:**

```java
/**
 * 生成 Web 模块的完整配置 ⭐ 包含部署脚本和打包配置
 * 
 * ⚠️ 重要说明:
 * 1. 必须生成完整的部署脚本 (start.sh, stop.sh, healthcheck.sh 等)
 * 2. 必须生成 Docker 启动脚本 (start_docker.sh)
 * 3. 必须生成 Maven 打包配置 (package.xml)
 */
private void generateWebModule(File projectDir, ModuleMeta module) {
    File webModuleDir = new File(projectDir, module.getModuleName());
    webModuleDir.mkdirs();
    
    // 1. 生成 Web 模块 POM
    generateWebModulePom(webModuleDir, module);
    
    // 2. 创建 Web 模块的 src 目录结构
    createWebModuleDirectories(webModuleDir, module);
    
    // 3. ⭐ 生成部署脚本和打包配置 (新增)
    generateDeploymentScripts(webModuleDir, module);
}

/**
 * 创建 Web 模块的目录结构 ⭐ 包含 bin 目录
 */
private void createWebModuleDirectories(File webModuleDir, ModuleMeta module) {
    // 主代码目录
    File mainJavaDir = new File(webModuleDir, "src/main/java");
    mainJavaDir.mkdirs();
    
    // 主资源目录
    File mainResourcesDir = new File(webModuleDir, "src/main/resources");
    mainResourcesDir.mkdirs();
    
    // ⭐ bin 目录 (用于存放部署脚本)
    File binDir = new File(webModuleDir, "src/main/bin");
    binDir.mkdirs();
    
    // 测试代码目录
    File testJavaDir = new File(webModuleDir, "src/test/java");
    testJavaDir.mkdirs();
    
    // 测试资源目录
    File testResourcesDir = new File(webModuleDir, "src/test/resources");
    testResourcesDir.mkdirs();
}

/**
 * 生成部署脚本和打包配置 ⭐ 必须生成
 * 
 * 包含以下文件:
 * 1. start.sh - 应用启动脚本
 * 2. stop.sh - 应用停止脚本
 * 3. healthcheck.sh - 健康检查脚本
 * 4. start_docker.sh - Docker 启动脚本
 * 5. package.xml - Maven assembly 打包配置
 */
private void generateDeploymentScripts(File webModuleDir, ModuleMeta module) {
    String basePackage = module.getBasePackage();
    
    // 1. 生成启动脚本 start.sh
    String startShContent = loadTemplate("module-web-start.sh.vm");
    startShContent = startShContent.replace("${project.basePackage}", basePackage);
    writeFile(webModuleDir, "src/main/bin/start.sh", startShContent);
    
    // 2. 生成停止脚本 stop.sh
    String stopShContent = loadTemplate("module-web-stop.sh.vm");
    writeFile(webModuleDir, "src/main/bin/stop.sh", stopShContent);
    
    // 3. 生成健康检查脚本 healthcheck.sh
    String healthcheckShContent = loadTemplate("module-web-healthcheck.sh.vm");
    // 注意：healthcheck.sh 中的类名需要根据实际模块名调整
    healthcheckShContent = healthcheckShContent.replace(
        "ManageApplication", 
        capitalize(module.getName()) + "WebApplication"
    );
    writeFile(webModuleDir, "src/main/bin/healthcheck.sh", healthcheckShContent);
    
    // 4. 生成 Docker 启动脚本 start_docker.sh
    String startDockerShContent = loadTemplate("module-web-start_docker.sh.vm");
    startDockerShContent = startDockerShContent.replace("${project.basePackage}", basePackage);
    writeFile(webModuleDir, "src/main/bin/start_docker.sh", startDockerShContent);
    
    // 5. 生成 Maven 打包配置 package.xml
    String packageXmlContent = loadTemplate("module-web-package.xml.vm");
    writeFile(webModuleDir, "src/main/assembly/package.xml", packageXmlContent);
    
    // ⭐ 设置脚本文件的可执行权限 (Unix 系统)
    setExecutablePermission(webModuleDir, "src/main/bin/start.sh");
    setExecutablePermission(webModuleDir, "src/main/bin/stop.sh");
    setExecutablePermission(webModuleDir, "src/main/bin/healthcheck.sh");
    setExecutablePermission(webModuleDir, "src/main/bin/start_docker.sh");
    
    // ⭐ 生成配置文件
    generateConfigurationFiles(webModuleDir, module);
}

/**
 * 生成 YAML 配置文件 ⭐ 必须生成
 * 
 * 包含以下文件:
 * 1. application.yml - 主配置文件
 * 2. application-dev.yml - 开发环境配置文件
 */
private void generateConfigurationFiles(File webModuleDir, ModuleMeta module) {
    String moduleName = module.getModuleName();
    String moduleDescription = module.getDescription();
    
    // 1. 生成主配置文件 application.yml
    String applicationYmlContent = loadTemplate("module-web-application.yml.vm");
    applicationYmlContent = applicationYmlContent
        .replace("${module.moduleName}", moduleName)
        .replace("${module.description}", moduleDescription);
    writeFile(webModuleDir, "src/main/resources/application.yml", applicationYmlContent);
    
    // 2. 生成开发环境配置文件 application-dev.yml
    String applicationDevYmlContent = loadTemplate("module-web-application-dev.yml.vm");
    applicationDevYmlContent = applicationDevYmlContent
        .replace("${module.moduleName}", moduleName)
        .replace("${module.description}", moduleDescription);
    writeFile(webModuleDir, "src/main/resources/application-dev.yml", applicationDevYmlContent);
    
    // 3. 生成日志配置文件 logback-spring.xml
    String logbackXmlContent = loadTemplate("module-web-logback-spring.xml.vm");
    logbackXmlContent = logbackXmlContent
        .replace("${module.moduleName}", moduleName)
        .replace("${module.description}", moduleDescription);
    writeFile(webModuleDir, "src/main/resources/logback-spring.xml", logbackXmlContent);
}

/**
 * 设置文件可执行权限
 */
private void setExecutablePermission(File baseDir, String relativePath) {
    File file = new File(baseDir, relativePath);
    if (file.exists()) {
        file.setExecutable(true);
    }
}

/**
 * 首字母大写
 */
private String capitalize(String str) {
    if (str == null || str.isEmpty()) {
        return str;
    }
    return Character.toUpperCase(str.charAt(0)) + str.substring(1);
}

**详细步骤:**

```java
/**
 * 生成非 Web 模块的完整目录结构 ⭐ 核心方法，必须执行
 * 
 * ⚠️ 重要说明:
 * 1. 必须为每个子模块创建完整的 Maven 目录结构
 * 2. 目录结构包括：src/main/java, src/main/resources, src/test/java, src/test/resources
 * 3. 不能只生成 POM 文件而不创建目录
 */
private void generateSubModules(File projectDir, ModuleMeta module) {
    // 创建模块根目录
    File moduleDir = new File(projectDir, module.getModuleName());
    moduleDir.mkdirs();
    
    // 生成模块 POM
    generateModulePom(moduleDir, module);
    
    // ⭐ 关键：为每个子模块创建完整的 Maven 目录结构
    for (SubModuleMeta subModule : module.getSubModules()) {
        File subModuleDir = new File(moduleDir, subModule.getName());
        subModuleDir.mkdirs();
        
        // 1. 生成子模块 POM
        generateSubModulePom(subModuleDir, subModule);
        
        // 2. ⭐ 必须创建标准 Maven 目录结构 (不能省略)
        createMavenDirectoryStructure(subModuleDir);
    }
}

/**
 * 创建标准的 Maven 目录结构 ⭐ 必须执行
 * 
 * ⚠️ 这是容易被忽略的关键步骤，请务必执行!
 * 每个子模块都必须包含以下 4 个目录:
 * - src/main/java (主代码)
 * - src/main/resources (主资源)
 * - src/test/java (测试代码)
 * - src/test/resources (测试资源)
 */
private void createMavenDirectoryStructure(File moduleDir) {
    // 主代码目录 ⭐ 必须创建
    File mainJavaDir = new File(moduleDir, "src/main/java");
    mainJavaDir.mkdirs();
    
    // 主资源目录 ⭐ 必须创建
    File mainResourcesDir = new File(moduleDir, "src/main/resources");
    mainResourcesDir.mkdirs();
    
    // 测试代码目录 ⭐ 必须创建
    File testJavaDir = new File(moduleDir, "src/test/java");
    testJavaDir.mkdirs();
    
    // 测试资源目录 ⭐ 必须创建
    File testResourcesDir = new File(moduleDir, "src/test/resources");
    testResourcesDir.mkdirs();
    
    // 可选：创建.gitkeep 文件以保持空目录
    createGitKeepFile(mainJavaDir);
    createGitKeepFile(mainResourcesDir);
    createGitKeepFile(testJavaDir);
    createGitKeepFile(testResourcesDir);
}

/**
 * 创建 .gitkeep 文件 (可选)
 */
private void createGitKeepFile(File dir) {
    File gitKeep = new File(dir, ".gitkeep");
    try {
        gitKeep.createNewFile();
    } catch (IOException e) {
        // 忽略创建失败
    }
}
```

**生成顺序:**
1. 父工程 POM (`proj-pom.xml.vm`)
2. 版本管理脚本 (`proj-changeVersion.bat.vm`)
3. 对于每个模块:
   - **Web 模块**: 生成完整的 Web 应用配置 (POM + Application.java + application.yml 等)
   - **非 Web 模块**: 生成子模块 POM (API/DOMAIN/APP/MAGAPP/DUBBO)

**根据架构类型生成子模块:**

```java
private List<SubModuleMeta> determineSubModulesByArchitecture(String architectureType) {
    List<SubModuleMeta> subModules = new ArrayList<>();
    
    switch (architectureType) {
        case "MONOLITH": // 单体应用
            subModules.add(new SubModuleMeta("domain", "领域层"));
            subModules.add(new SubModuleMeta("app", "应用层"));
            break;
            
        case "SIMPLE_MICROSERVICE": // 管理应用
            subModules.add(new SubModuleMeta("domain", "领域层"));
            subModules.add(new SubModuleMeta("app", "应用层"));
            subModules.add(new SubModuleMeta("magapp", "管理接口层"));
            break;
            
        case "DUBBO_MICROSERVICE": // 微服务 (DUBBO)
            subModules.add(new SubModuleMeta("api", "API 层"));
            subModules.add(new SubModuleMeta("domain", "领域层"));
            subModules.add(new SubModuleMeta("app", "应用层"));
            subModules.add(new SubModuleMeta("magapp", "管理接口层"));
            subModules.add(new SubModuleMeta("dubbo", "DUBBO 层"));
            break;
    }
    
    return subModules;
}
```

### 步骤 7: Web 模块 vs 非 Web 模块

**Web 模块识别:**
- **判断标准**: 模块名以 `-web` 结尾 (如 `category-web`, `config-web`)
- **生成内容**: 完整的 Spring Boot Web 应用配置
  - ✅ POM 文件 (`module-web-pom.xml.vm`)
  - ✅ 启动类 (`module-web-Application.java.vm`)
  - ✅ 主配置文件 (`module-web-application.yml.vm`)
  - ✅ 开发环境配置 (`module-web-application-dev.yml.vm`)
  - ✅ 日志配置 (`module-web-logback-spring.xml.vm`)
  - ✅ ⭐ **部署脚本和打包配置 (新增)**:
    - `start.sh` - 启动脚本 (`module-web-start.sh.vm`)
    - `stop.sh` - 停止脚本 (`module-web-stop.sh.vm`)
    - `healthcheck.sh` - 健康检查脚本 (`module-web-healthcheck.sh.vm`)
    - `start_docker.sh` - Docker 启动脚本 (`module-web-start_docker.sh.vm`)
    - `package.xml` - Maven 打包配置 (`module-web-package.xml.vm`)
  - ✅ 部署脚本 (start.sh, stop.sh, healthcheck.sh 等)

**非 Web 模块:**
- **判断标准**: 模块名不以 `-web` 结尾 (如 `category-module`, `config-module`)
- **生成内容**: 技术分层子模块的 POM 文件 + ⭐ **完整的 Maven 目录结构**
  - ✅ 子模块 POM (`submodule-api-pom.xml.vm` 等)
  - ✅ ⭐ **每个子模块的完整 Maven 目录结构 (必须创建，不能省略)**:
    - `src/main/java/` - 主代码目录 ⭐ **必须创建**
    - `src/main/resources/` - 主资源目录 ⭐ **必须创建**
    - `src/test/java/` - 测试代码目录 ⭐ **必须创建**
    - `src/test/resources/` - 测试资源目录 ⭐ **必须创建**
  - ❌ 不生成 Application.java
  - ❌ 不生成 application.yml

**⚠️ 重要提醒:**
> 根据实际验证，发现 AI 在执行时容易忽略目录创建步骤。
> **请务必确保每个子模块都包含完整的 Maven 目录结构，而不仅仅是 POM 文件!**

**示例对比:**

```
# Web 模块 (category-web)
category-web/
├── pom.xml
└── src/main/
    ├── java/com/ucbigdata/wisdomdata/category/web/
    │   └── CategoryWebApplication.java
    └── resources/
        ├── application.yml
        ├── application-dev.yml
        └── logback-spring.xml

# 非 Web 模块 (category-module)
category-module/
├── pom.xml
├── category-module-api/
│   ├── pom.xml
│   └── src/
│       ├── main/
│       │   ├── java/                    # Java 源代码目录 (空)
│       │   └── resources/               # 主资源目录 (空)
│       └── test/
│           ├── java/                    # 测试代码目录 (空)
│           └── resources/               # 测试资源目录 (空)
├── category-module-domain/
│   ├── pom.xml
│   └── src/
│       ├── main/
│       │   ├── java/
│       │   └── resources/
│       └── test/
│           ├── java/
│           └── resources/
├── category-module-app/
│   ├── pom.xml
│   └── src/
│       ├── main/
│       │   ├── java/
│       │   └── resources/
│       └── test/
│           ├── java/
│           └── resources/
├── category-module-magapp/
│   ├── pom.xml
│   └── src/
│       ├── main/
│       │   ├── java/
│       │   └── resources/
│       └── test/
│           ├── java/
│           └── resources/
└── category-module-dubbo/
    ├── pom.xml
    └── src/
        ├── main/
        │   ├── java/
        │   └── resources/
        └── test/
            ├── java/
            └── resources/
```

---

## POM 文件配置详解

### 1. 父工程 POM (参考 `proj-pom.xml.vm`)

**模板文件:** `proj-pom.xml.vm`

**核心配置:**
```xml
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    <parent>
        <groupId>com.ucbigdata.wisdomdata</groupId>
        <artifactId>data-intelinnovation</artifactId>
        <version>${frameworkVersion}</version>
    </parent>
    <artifactId>${projectName}</artifactId>
    <version>${projectVersion}</version>
    <packaging>pom</packaging>
    <name>${projectDescription}</name>
    <description>${projectDescription}</description>

    <modules>
#foreach ($module in $modules)
        <module>$module.moduleName</module>
#end
    </modules>

    <properties>
        <cas.version>${casVersion}</cas.version>
        <docker-maven-plugin.version>1.2.2</docker-maven-plugin.version>
        <spring-boot-dependencies.version>2.5.4</spring-boot-dependencies.version>
    </properties>

    <dependencies>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-configuration-processor</artifactId>
            <optional>true</optional>
        </dependency>
        <dependency>
            <groupId>org.projectlombok</groupId>
            <artifactId>lombok</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-test</artifactId>
            <scope>test</scope>
        </dependency>
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>common-framework-all</artifactId>
        </dependency>
    </dependencies>

    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>com.ucbigdata.wisdomdata</groupId>
                <artifactId>cas-resource-app</artifactId>
                <version>#[[${cas.version}]]#</version>
            </dependency>
            <dependency>
                <groupId>com.ucbigdata.wisdomdata</groupId>
                <artifactId>cas-dubbo</artifactId>
                <version>#[[${cas.version}]]#</version>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <build>
        <pluginManagement>
            <plugins>
                <plugin>
                    <groupId>org.apache.maven.plugins</groupId>
                    <artifactId>maven-source-plugin</artifactId>
                    <version>2.1</version>
                    <configuration>
                        <attach>true</attach>
                    </configuration>
                    <executions>
                        <execution>
                            <phase>compile</phase>
                            <goals>
                                <goal>jar</goal>
                            </goals>
                        </execution>
                    </executions>
                </plugin>
                <plugin>
                    <groupId>org.springframework.boot</groupId>
                    <artifactId>spring-boot-maven-plugin</artifactId>
                    <version>${spring-boot-dependencies.version}</version>
                </plugin>
            </plugins>
        </pluginManagement>
    </build>
</project>
```

**关键配置说明:**
- ✅ **Parent**: `com.ucbigdata.wisdomdata:data-intelinnovation:${frameworkVersion}`
- ✅ **ArtifactId**: `${projectName}` (项目名称)
- ✅ **Version**: `${projectVersion}` (项目版本)
- ✅ **Modules**: 动态包含所有子模块
- ✅ **Properties**: CAS 版本、Docker 插件版本、Spring Boot 版本
- ✅ **Dependencies**: 基础依赖 (Lombok, Spring Boot Test, Common Framework)
- ✅ **DependencyManagement**: CAS 相关依赖管理
- ✅ **Build Plugins**: Source 插件、Spring Boot Maven 插件

### 2. 子工程 POM (参考 `module-pom.xml.vm`)

**模板文件:** `module-pom.xml.vm`

**核心配置:**
```xml
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    <parent>
        <groupId>com.ucbigdata.wisdomdata</groupId>
        <artifactId>${project.name}</artifactId>
        <version>${projectVersion}</version>
    </parent>
    <artifactId>${module.moduleName}</artifactId>
    <packaging>pom</packaging>
    <name>${module.description}</name>
    <description>${module.description}</description>

    <modules>
#foreach ($subModule in $subModules)
        <module>$subModule.name</module>
#end
    </modules>
</project>
```

**关键配置说明:**
- ✅ **Parent**: 指向父工程 `${project.name}:${projectVersion}`
- ✅ **ArtifactId**: `${module.moduleName}` (模块工程名，如 `category-module`)
- ✅ **Packaging**: `pom` (作为子模块的聚合 POM)
- ✅ **Name/Description**: `${module.description}` (模块描述)
- ✅ **Modules**: 动态包含所有技术分层子模块 (API/DOMAIN/APP/MAGAPP/DUBBO)

**生成示例:**

假设项目名为 `indicator-system`,模块名为 `category-module`,则生成:

```xml
<project>
    <parent>
        <groupId>com.ucbigdata.wisdomdata</groupId>
        <artifactId>indicator-system</artifactId>
        <version>1.0.0-SNAPSHOT</version>
    </parent>
    <artifactId>category-module</artifactId>
    <packaging>pom</packaging>
    <name>分类管理模块</name>
    <description>分类管理模块</description>

    <modules>
        <module>category-module-api</module>
        <module>category-module-domain</module>
        <module>category-module-app</module>
        <module>category-module-magapp</module>
        <module>category-module-dubbo</module>
    </modules>
</project>
```

### 3. Web 模块 POM (参考 `module-web-pom.xml.vm`)

**模板文件:** `module-web-pom.xml.vm`

**核心配置:**
```xml
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    <parent>
        <groupId>com.ucbigdata.wisdomdata</groupId>
        <artifactId>${project.name}</artifactId>
        <version>${projectVersion}</version>
    </parent>
    <artifactId>${module.moduleName}</artifactId>
    <name>${module.description}</name>
    <description>${module.description}</description>

    <dependencies>
        <!-- Web 依赖 -->
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>swagger2-spring-boot-starter</artifactId>
        </dependency>
        <!-- 权限模块：鉴权 -->
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>cas-resource-app</artifactId>
        </dependency>
        <!-- 加密解密 -->
        <dependency>
            <groupId>com.github.ulisesbocchio</groupId>
            <artifactId>jasypt-spring-boot-starter</artifactId>
        </dependency>
        <!-- 许可证 -->
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>licensing</artifactId>
        </dependency>
        
        <!-- 业务模块依赖：自动依赖所有非 Web 模块的 APP 和 MAGAPP 层 -->
#foreach ($module in $modules)
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>${module.moduleName}-app</artifactId>
            <version>#[[${project.version}]]#</version>
        </dependency>
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>${module.moduleName}-magapp</artifactId>
            <version>#[[${project.version}]]#</version>
        </dependency>
#end
    </dependencies>

    <build>
        <plugins>
            <plugin>
                <artifactId>maven-assembly-plugin</artifactId>
                <configuration>
                    <finalName>datameta-magapp-web</finalName>
                    <descriptors>
                        <descriptor>src/main/assembly/package.xml</descriptor>
                    </descriptors>
                </configuration>
            </plugin>
        </plugins>
    </build>

    <profiles>
        <!-- 数据库驱动支持 -->
        <profile>
            <id>mysql</id>
            <dependencies>
                <dependency>
                    <groupId>mysql</groupId>
                    <artifactId>mysql-connector-java</artifactId>
                </dependency>
                <dependency>
                    <groupId>org.flywaydb</groupId>
                    <artifactId>flyway-core</artifactId>
                </dependency>
            </dependencies>
        </profile>
        <profile>
            <id>kingbase</id>
            <activation>
                <activeByDefault>true</activeByDefault>
            </activation>
            <dependencies>
                <dependency>
                    <groupId>com.kingbase8</groupId>
                    <artifactId>kingbase8</artifactId>
                </dependency>
                <dependency>
                    <groupId>com.ucbigdata.wisdomdata.cdrd</groupId>
                    <artifactId>flyway-xc-support</artifactId>
                    <version>1.0.1</version>
                </dependency>
            </dependencies>
        </profile>
        <profile>
            <id>dm</id>
            <dependencies>
                <dependency>
                    <groupId>com.dameng</groupId>
                    <artifactId>DmJdbcDriver18</artifactId>
                </dependency>
                <dependency>
                    <groupId>com.ucbigdata.wisdomdata.cdrd</groupId>
                    <artifactId>flyway-xc-support</artifactId>
                    <version>1.0.1</version>
                </dependency>
            </dependencies>
        </profile>
        <!-- 微服务支持 -->
        <profile>
            <id>cloud-alibaba</id>
            <dependencies>
                <dependency>
                    <groupId>com.ucbigdata.wisdomdata</groupId>
                    <artifactId>cloud-alibaba-starter-dubbo</artifactId>
                </dependency>
                <dependency>
                    <groupId>com.ucbigdata.wisdomdata</groupId>
                    <artifactId>cloud-alibaba-starter-nacos-discovery</artifactId>
                </dependency>
            </dependencies>
        </profile>
    </profiles>
</project>
```

**关键配置说明:**
- ✅ **Parent**: 指向父工程 `${project.name}:${projectVersion}`
- ✅ **ArtifactId**: `${module.moduleName}` (如 `indicator-system-web`)
- ✅ **Dependencies**:
  - spring-boot-starter-web (Web 支持)
  - swagger2-spring-boot-starter (Swagger 文档)
  - cas-resource-app (权限鉴权)
  - jasypt-spring-boot-starter (加密解密)
  - licensing (许可证)
  - **自动依赖所有非 Web 模块的 `-app` 和 `-magapp` 层**
- ✅ **Build**: maven-assembly-plugin (用于打包)
- ✅ **Profiles**:
  - `mysql`: MySQL 数据库支持
  - `kingbase`: 人大金仓数据库支持 (默认)
  - `dm`: 达梦数据库支持
  - `cloud-alibaba`: 微服务支持 (Dubbo + Nacos)

**生成示例:**

假设项目名为 `indicator-system`,包含以下模块:
- `category-module` (非 Web)
- `config-module` (非 Web)
- `indicator-system-web` (Web)

则 `indicator-system-web` 的 POM 会包含:

```xml
<project>
    <parent>
        <groupId>com.ucbigdata.wisdomdata</groupId>
        <artifactId>indicator-system</artifactId>
        <version>1.0.0-SNAPSHOT</version>
    </parent>
    <artifactId>indicator-system-web</artifactId>
    
    <dependencies>
        <!-- 基础依赖 -->
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>cas-resource-app</artifactId>
        </dependency>
        
        <!-- 自动依赖所有非 Web 模块 -->
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>category-module-app</artifactId>
            <version>1.0.0-SNAPSHOT</version>
        </dependency>
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>category-module-magapp</artifactId>
            <version>1.0.0-SNAPSHOT</version>
        </dependency>
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>config-module-app</artifactId>
            <version>1.0.0-SNAPSHOT</version>
        </dependency>
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>config-module-magapp</artifactId>
            <version>1.0.0-SNAPSHOT</version>
        </dependency>
    </dependencies>
</project>
```

**关键特性:**
- ✅ **自动整合**: Web 模块自动依赖所有非 Web 模块的 APP 和 MAGAPP 层
- ✅ **多数据库支持**: 通过 profiles 切换不同数据库
- ✅ **微服务就绪**: 可选 cloud-alibaba profile 支持 Dubbo 和 Nacos
- ✅ **打包配置**: 使用 maven-assembly-plugin 进行打包

### 4. Web 模块配置文件 (参考 `module-web-application.yml.vm` 和 `module-web-application-dev.yml.vm`)

**模板文件:** 
- `module-web-application.yml.vm` - 主配置文件
- `module-web-application-dev.yml.vm` - 开发环境配置文件

**核心配置 (application.yml):**
```yaml
server:
  port: 17318
  max-http-header-size: 10240
  servlet:
    context-path: /${module.moduleName}
  tomcat:
    accept-count: 300

spring:
  main:
    allow-bean-definition-overriding: true
  application:
    name: ${module.moduleName}
  profiles:
    active: dev
  servlet:
    multipart:
      max-request-size: 500MB
      max-file-size: 5MB
      enabled: true
  jackson:
    time-zone: GMT+8
    date-format: yyyy-MM-dd HH:mm:ss

# 数据库配置
spring:
  datasource:
    dynamic:
      primary: master
      strict: false
      datasource:
        master:
          url: jdbc:#[[${db.type}://#[[${db.host}]]#:#[[${db.port}]]#/#[[${db.suffix}]]#
          username: #[[${db.username}]]#
          password: #[[${db.password}]]#
          driver-class-name: #[[${db.driver}]]#
      druid:
        filters: stat
  logging:
    level:
      root: info
      com.baomidou: debug
  flyway:
    enabled: false
    baseline-on-migrate: true
    locations: classpath:db/migration-#[[${db.type}]]#
    baseline-version: 0
    encoding: UTF-8
    validate-on-migrate: false
    placeholder-replacement: false

# Redis 配置
spring:
  redis:
    host: redis.inner.ucbigdata.com
    port: 17002
    database: 1
    password: #[[${redis.config.password}]]#
    pool:
      max-active: 100
      max-idle: 10
      max-wait: 100000

# 数据库类型配置
db:
  type: mysql
  host: mysql.inner.ucbigdata.com
  port: 17001
  username: ENC(bcodRFPmOOZM+oClln2Opw==)
  password: ENC(wzIIJ2ydJAyw0xX5bPPcX4glSs4MVJR+)
  schema: #[[${db.database.data-meta}]]#
  driver: com.mysql.cj.jdbc.Driver
  suffix: #[[${db.schema}]]#?autoReconnect=true&useUnicode=true&characterEncoding=UTF-8&useSSL=false&zeroDateTimeBehavior=convertToNull&serverTimezone=Asia/Shanghai

# MyBatis-Plus 配置
mybatis-plus:
  mapper-locations: classpath*:/mapper/**/*.xml
  global-config:
    db-config:
      id-type: auto
      table-underline: true
  configuration:
    map-underscore-to-camel-case: true
    cache-enabled: true
    lazyLoadingEnabled: true
    multipleResultSetsEnabled: true
    log-impl: org.apache.ibatis.logging.slf4j.Slf4jImpl

# Uniwork Framework 配置
uniwork-framework:
  swagger:
    enabled: true
    title: ${module.description}
    description: ${module.description}
    version: 1.0.0
    docket:
      service-uaa: {title: 认证中心，description: 认证中心，basePackage: com.ucbigdata.security.server}
      service-uc: {title: 授权中心，description: 用户中心，basePackage: com.ucbigdata.cy}    
#foreach ($module in $modules)   
      "[${module.description}-应用接口]": {description: ${module.description}-应用接口，basePackage: ${module.basePackage}.services.${module.name}.app}
      "[${module.description}-管理接口]": {description: ${module.description}-管理接口，basePackage: ${module.basePackage}.services.${module.name}.mag}
#end
  async-task:
    enabled: true

# 加解密配置
jasypt:
  encryptor:
    password: 5{sVZb@]LvvR;N*U|~be39BHJIjO5H;C
    algorithm: PBEWithMD5AndDES
    iv-generator-classname: org.jasypt.iv.NoIvGenerator

# Dubbo 配置
dubbo:
  scan:
    base-packages: com.ucbigdata.**
  protocol:
    name: dubbo
    port: 17537
    payload: 262144000
  provider:
    timeout: 10000
    filter: -exception
  consumer:
    timeout: 10000
    retries: 0
    check: false
  registry:
    address: nacos://nacos.inner.ucbigdata.com:17003?username=#[[${nacos.username}]]#&password=#[[${nacos.password}]]#&namespace=#[[${nacos.namespace}]]#
  application:
    name: #[[${spring.application.name}]]#
  metadata-report:
    retrytimes: 3

# Nacos 配置
nacos:
  ip: nacos.inner.ucbigdata.com
  port: 17003
  server-addr: #[[${nacos.ip}]]#:#[[${nacos.port}]]#
```

**开发环境配置 (application-dev.yml):**
```yaml
db:
  database:
    data-meta: dii_meta
  type: kingbase8
  driver: com.kingbase8.Driver
  host: kingbase.inner.ucbigdata.com
  port: 54321
  suffix: dii_demo?currentSchema=#[[${db.schema}]]#&clientEncoding=UTF8&initParams=ora_input_emptystr_isnull='off'&timezone='Asia/Shanghai'
  username: system
  password: CDuSer@123

redis:
  config:
    password: IOgQoXC7

nacos:
  namespace: dii_demo
  username: nacos
  password: tI0uJIKL1yta!~OCXS`O
```

**关键配置说明:**
- ✅ **Server 配置**: 端口 17318, 上下文路径 `/${module.moduleName}`
- ✅ **Spring 配置**: 应用名称、Active Profile、文件上传限制
- ✅ **数据库配置**: 
  - 支持动态多数据源
  - 支持 MySQL/Kingbase8/Dameng
  - 使用 Jasypt 加密密码
  - Flyway 数据库迁移
- ✅ **Redis 配置**: 连接池配置
- ✅ **MyBatis-Plus**: Mapper 位置、全局配置
- ✅ **Uniwork Framework**: Swagger 文档、异步任务
- ✅ **Jasypt**: 加解密配置
- ✅ **Dubbo**: RPC 配置
- ✅ **Nacos**: 服务注册与配置中心

**生成示例:**

假设项目名为 `tag-management-system`,模块名为 `tag-management-system-web`,则生成:

```yaml
# application.yml
server:
  port: 17318
  servlet:
    context-path: /tag-management-system-web
  max-http-header-size: 10240
  tomcat:
    accept-count: 300

spring:
  application:
    name: tag-management-system-web
  profiles:
    active: dev
  main:
    allow-bean-definition-overriding: true
  servlet:
    multipart:
      max-request-size: 500MB
      max-file-size: 5MB
      enabled: true
  jackson:
    time-zone: GMT+8
    date-format: yyyy-MM-dd HH:mm:ss

# 数据库配置 (需要根据实际情况调整)
spring:
  datasource:
    dynamic:
      primary: master
      strict: false
      datasource:
        master:
          url: jdbc:mysql://localhost:3306/tag_system?useUnicode=true&characterEncoding=UTF-8
          username: root
          password: ENC(加密后的密码)
          driver-class-name: com.mysql.cj.jdbc.Driver

# MyBatis-Plus
mybatis-plus:
  mapper-locations: classpath*:/mapper/**/*.xml
  global-config:
    db-config:
      id-type: auto
      table-underline: true
  configuration:
    map-underscore-to-camel-case: true
    log-impl: org.apache.ibatis.logging.slf4j.Slf4jImpl

# Swagger 配置
uniwork-framework:
  swagger:
    enabled: true
    title: 标签管理系统
    description: 标签管理系统
    version: 1.0.0

# Jasypt 加密配置
jasypt:
  encryptor:
    password: 自定义加密密钥
    algorithm: PBEWithMD5AndDES
    iv-generator-classname: org.jasypt.iv.NoIvGenerator
```

```yaml
# application-dev.yml
db:
  database:
    data-meta: tag_system
  type: mysql
  driver: com.mysql.cj.jdbc.Driver
  host: localhost
  port: 3306
  suffix: tag_system?useUnicode=true&characterEncoding=UTF-8&serverTimezone=Asia/Shanghai
  username: root
  password: 123456

redis:
  config:
    password: redis密码

nacos:
  namespace: dev
  username: nacos
  password: nacos 密码
```

**注意事项:**
- ⚠️ **数据库类型**: 根据实际情况选择 MySQL/Kingbase8/Dameng
- ⚠️ **端口配置**: 默认 17318,可根据需要修改
- ⚠️ **密码加密**: 生产环境必须使用 Jasypt 加密密码
- ⚠️ **环境隔离**: 使用 profiles 区分 dev/test/prod 环境
- ⚠️ **动态数据源**: 支持配置多个数据源，通过 `primary` 指定默认数据源

# 非 Web 模块 (category-module)
category-module/
├── pom.xml
├── category-module-api/
│   └── pom.xml
├── category-module-domain/
│   └── pom.xml
├── category-module-app/
│   └── pom.xml
├── category-module-magapp/
│   └── pom.xml
└── category-module-dubbo/
    └── pom.xml
```

## 模板系统

### 模板文件清单

**⚠️ 重要说明:**
- ✅ 技能**内置**了以下标准模板的内容 (硬编码在 SKILL.md 中)
- ✅ 模板内容**参考** code-generator 项目的模板文件
- ❌ **不需要访问** code-generator 项目的实际文件
- ❌ **不需要编译或运行** code-generator

技能内置了以下标准模板 (版本 v5.0.0):

| 模板文件 | 用途 | 生成文件 | 适用模块类型 |
|---------|------|---------|-------------|
| `proj-pom.xml.vm` | 父工程 POM | `pom.xml` | 所有项目 |
| `proj-changeVersion.bat.vm` | 版本切换脚本 | `changeVersion.bat` | 所有项目 |
| `module-pom.xml.vm` | 子工程 POM | `{module}/pom.xml` | 所有模块 |
| `submodule-api-pom.xml.vm` | API 层 POM | `{module}/{submodule}/pom.xml` | 非 Web 模块 |
| `submodule-domain-pom.xml.vm` | DOMAIN 层 POM | `{module}/{submodule}/pom.xml` | 非 Web 模块 |
| `submodule-app-pom.xml.vm` | APP 层 POM | `{module}/{submodule}/pom.xml` | 非 Web 模块 |
| `submodule-dubbo-pom.xml.vm` | DUBBO 层 POM | `{module}/{submodule}/pom.xml` | 非 Web 模块 |
| **`module-web-pom.xml.vm`** | Web 模块 POM | `{module-web}/pom.xml` | **Web 模块** |
| **`module-web-Application.java.vm`** | Web 启动类 | `{module-web}/Application.java` | **Web 模块** |
| `module-web-application.yml.vm` | Web 主配置 | `{module-web}/application.yml` | **Web 模块** |
| `module-web-application-dev.yml.vm` | Web 开发环境 | `{module-web}/application-dev.yml` | **Web 模块** |
| `module-web-logback-spring.xml.vm` | Web 日志配置 | `{module-web}/logback-spring.xml` | **Web 模块** |
| `module-web-start.sh.vm` | Web 启动脚本 | `{module-web}/start.sh` | **Web 模块** |
| `module-web-stop.sh.vm` | Web 停止脚本 | `{module-web}/stop.sh` | **Web 模块** |
| `module-web-healthcheck.sh.vm` | Web 健康检查 | `{module-web}/healthcheck.sh` | **Web 模块** |
| `module-web-start_docker.sh.vm` | Web Docker 启动 | `{module-web}/start_docker.sh` | **Web 模块** |
| **`module-web-package.xml.vm`** | Web 打包配置 | `{module-web}/package.xml` | **Web 模块** |

### Velocity 模板语法

**示例 1: proj-pom.xml.vm**
```velocity
<project>
    <modelVersion>4.0.0</modelVersion>
    <parent>
        <groupId>com.ucbigdata.wisdomdata</groupId>
        <artifactId>data-intelinnovation</artifactId>
        <version>${frameworkVersion}</version>
    </parent>
    <artifactId>${projectName}</artifactId>
    <version>${projectVersion}</version>
    
    <modules>
#foreach ($module in $modules)
        <module>$module.moduleName</module>
#end
    </modules>
</project>
```

**示例 2: module-web-Application.java.vm**
```velocity
package ${project.basePackage};  // ⚠️ 注意：所有 Web 模块共享同一包路径

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Configuration;

import com.ucbigdata.wisdomdata.api.annotation.EnableUniworkFrame;

@Configuration
@SpringBootApplication
@EnableUniworkFrame
public class Application {  // ⚠️ 注意：所有 Web 模块都叫 Application
	private static Logger logger = LoggerFactory.getLogger(Application.class);

	public static void main(String[] args) {
		SpringApplication.run(Application.class, args);
		logger.info("(^-^)启动成功");
	}
}
```

**⚠️ 重要说明:**

当前模板使用 `${project.basePackage}` 作为所有 Web 模块的包路径，这会导致:
- 多个 Web 模块的 Application 类在同一个包下
- 如果同时运行多个 Web 模块，会产生类冲突

**解决方案:**
1. **推荐**: 一个项目只保留一个 Web 模块
2. **或者**: 手动修改模板为 `${module.basePackage}.web`
3. **或者**: 使用不同的 `project.basePackage` 生成不同项目

**未来优化方向:**
- 修改模板使用 `${module.basePackage}.app`
- 类名改为 `{Module}WebApplication` (如 `CategoryWebApplication`)

## 工程生成器实现

### ⭐ 独立性保证

**技能完全独立运行:**
- ✅ **纯文件操作**: 只使用文件创建、目录创建等基础操作
- ✅ **不依赖外部代码**: 不调用 code-generator 的任何 Java 类或方法
- ✅ **不执行编译命令**: 不运行 `mvn compile` 或其他 Maven 命令
- ✅ **不访问外部资源**: 不读取 code-generator 项目的实际文件
- ✅ **模板内容内置**: 所有模板内容都硬编码在 SKILL.md 中
- ✅ **参考而非依赖**: 只是参考 code-generator 的模板格式，不依赖其实现

### 核心逻辑

技能通过以下步骤独立生成工程:

**1. 解析功能模块描述**
```python
# 解析用户输入
# -- 指标管理系统
# ---- 分类管理模块
# ---- 配置管理模块
# ---- 调度执行模块

modules = [
    {"name": "category", "moduleName": "category-module"},
    {"name": "config", "moduleName": "config-module"},
    {"name": "scheduler", "moduleName": "scheduler-module"}
]
```

**2. 确认技术选型**
- Spring Boot 版本
- 架构类型 (单体/微服务)
- 基础包路径

**3. 生成工程结构**
```python
# 直接在本地创建文件
for file in files:
    create_file(workspace_path + "/" + file.path, file.content)
```

**4. 验证生成结果**
- 检查所有必需文件已创建
- 确认目录结构正确
- 提示用户生成完成

## 添加功能模块

### 输入

用户输入模块名称:
```
模块名称：订单管理模块
英文名称：order
包路径：com.ucbigdata.wisdomdata.order
```

### 输出

在现有工程中添加:

```
existing-project/
└── order/                              # 新增模块目录
    ├── pom.xml                         # 模块 POM
    ├── order-api/                      # API 层
    │   └── pom.xml
    ├── order-domain/                   # 领域层
    │   └── pom.xml
    ├── order-app/                      # 应用层
    │   └── pom.xml
    │   └── src/main/
    │       ├── java/
    │       │   └── com/ucbigdata/order/
    │       │       ├── OrderApplication.java
    │       │       └── ...
    │       └── resources/
    │           ├── application.yml
    │           └── ...
    └── order-dubbo/                    # Dubbo 层
        └── pom.xml
```

### 实现步骤

**1. 解析模块信息**
```java
ModuleMeta moduleMeta = new ModuleMeta();
moduleMeta.setName("order");
moduleMeta.setModuleName("order-module");
moduleMeta.setBasePackage("com.ucbigdata.wisdomdata.order");
moduleMeta.setDescription("订单管理模块");
moduleMeta.setSubModules(SubModuleTypeEnums.getSubModuleBeans(moduleMeta));
```

**2. 生成模块文件**
```java
ProjGenerateContext context = new ProjGenerateContext();
context.putProp(CONTEXT_META_PROJECT_KEY, existingProjectMeta);
context.putProp(CONTEXT_META_MODULE_KEY, moduleMeta);

// 生成模块 POM
generateModulePom(zip, context);

// 生成子模块 POM
for (SubModuleMeta subModule : moduleMeta.getSubModules()) {
    context.putProp(CONTEXT_META_SUB_MODULE_KEY, subModule);
    generateSubModulePom(zip, context);
}

// 生成配置文件 (如果是 Web 模块)
if (isWebModule(moduleMeta)) {
    generateWebConfigs(zip, context);
}
```

**3. 更新父 POM**
```xml
<!-- 在父 POM 的 modules 节点添加新模块 -->
<modules>
    <module>existing-module</module>
    <module>order-module</module>  <!-- 新增 -->
</modules>
```

## 示例

### 示例 1: 生成指标管理系统 (含 Web 模块)

**用户输入:**
```
-- 指标管理系统
---- 分类管理模块
------ 指标分类管理
------ 分类树形结构维护
---- 配置管理模块
------ 系统配置项管理
------ 配置版本控制
---- 调度执行模块
------ 定时任务配置
------ 任务执行监控
```

**系统解析并提示确认:**

```
📋 项目名称确认

从功能描述解析出以下项目：
- 指标管理系统 → indicator-system

请确认项目名称是否合适？
[✓] 确认使用上述项目名称
```

```
📋 模块名称确认

从功能描述解析出以下业务模块，并已自动添加 Web 应用模块：

业务模块 (非 Web):
1. 分类管理模块 → category-module
2. 配置管理模块 → config-module
3. 调度执行模块 → scheduler-module

Web 应用模块:
4. 指标管理系统 Web 应用 → indicator-system-web

请确认以上模块名称是否合适？
[✓] 确认使用上述模块名称
[✎] 修改模块名称
```

**技术选型确认后，生成以下结构:**

```
indicator-system/
├── pom.xml                                    # 父工程 POM
├── changeVersion.bat                          # 版本切换脚本
├── category-module/                           # 分类管理子工程 (非 Web)
│   ├── pom.xml
│   ├── category-module-api/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/                    # Java 源代码目录
│   │       │   └── resources/               # 主资源目录
│   │       └── test/
│   │           ├── java/                    # 测试代码目录
│   │           └── resources/               # 测试资源目录
│   ├── category-module-domain/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/
│   │       │   └── resources/
│   │       └── test/
│   │           ├── java/
│   │           └── resources/
│   ├── category-module-app/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/
│   │       │   └── resources/
│   │       └── test/
│   │           ├── java/
│   │           └── resources/
│   ├── category-module-magapp/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/
│   │       │   └── resources/
│   │       └── test/
│   │           ├── java/
│   │           └── resources/
│   └── category-module-dubbo/
│       ├── pom.xml
│       └── src/
│           ├── main/
│           │   ├── java/
│           │   └── resources/
│           └── test/
│               ├── java/
│               └── resources/
├── config-module/                             # 配置管理子工程 (非 Web)
│   ├── pom.xml
│   ├── config-module-api/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/
│   │       │   └── resources/
│   │       └── test/
│   │           ├── java/
│   │           └── resources/
│   ├── config-module-domain/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/
│   │       │   └── resources/
│   │       └── test/
│   │           ├── java/
│   │           └── resources/
│   ├── config-module-app/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/
│   │       │   └── resources/
│   │       └── test/
│   │           ├── java/
│   │           └── resources/
│   ├── config-module-magapp/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/
│   │       │   └── resources/
│   │       └── test/
│   │           ├── java/
│   │           └── resources/
│   └── config-module-dubbo/
│       ├── pom.xml
│       └── src/
│           ├── main/
│           │   ├── java/
│           │   └── resources/
│           └── test/
│               ├── java/
│               └── resources/
├── scheduler-module/                          # 调度执行子工程 (非 Web)
│   ├── pom.xml
│   ├── scheduler-module-api/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/
│   │       │   └── resources/
│   │       └── test/
│   │           ├── java/
│   │           └── resources/
│   ├── scheduler-module-domain/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/
│   │       │   └── resources/
│   │       └── test/
│   │           ├── java/
│   │           └── resources/
│   ├── scheduler-module-app/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/
│   │       │   └── resources/
│   │       └── test/
│   │           ├── java/
│   │           └── resources/
│   ├── scheduler-module-magapp/
│   │   ├── pom.xml
│   │   └── src/
│   │       ├── main/
│   │       │   ├── java/
│   │       │   └── resources/
│   │       └── test/
│   │           ├── java/
│   │           └── resources/
│   └── scheduler-module-dubbo/
│       ├── pom.xml
│       └── src/
│           ├── main/
│           │   ├── java/
│           │   └── resources/
│           └── test/
│               ├── java/
│               └── resources/
└── indicator-system-web/                      # Web 应用模块 ⭐
    ├── pom.xml
    └── src/
        ├── main/
        │   ├── java/com/ucbigdata/wisdomdata/indicator/app/web/
        │   │   └── IndicatorSystemWebApplication.java  # 启动类
        │   ├── bin/                           # ⭐ 部署脚本目录
        │   │   ├── start.sh                   # 启动脚本
        │   │   ├── stop.sh                    # 停止脚本
        │   │   ├── healthcheck.sh             # 健康检查脚本
        │   │   └── start_docker.sh            # Docker 启动脚本
        │   ├── assembly/                      # ⭐ 打包配置目录
        │   │   └── package.xml                # Maven assembly 配置
        │   └── resources/
        │       ├── application.yml            # 主配置
        │       ├── application-dev.yml        # 开发环境配置
        │       └── logback-spring.xml         # 日志配置
        └── test/
            ├── java/
            └── resources/
```

**关键说明:**
- ✅ **自动生成 Web 模块**: `indicator-system-web`
- ✅ **非 Web 模块**: 作为依赖库被 Web 模块引用
- ✅ **Web 模块**: 整合所有业务模块，提供统一的 REST API
- ✅ **完整的 Maven 目录结构**: 每个子模块都包含 `src/main/java`, `src/main/resources`, `src/test/java`, `src/test/resources`
- ⭐ **部署脚本**: Web 模块包含完整的部署脚本 (start.sh, stop.sh, healthcheck.sh, start_docker.sh)
- ⭐ **打包配置**: Web 模块包含 Maven assembly 打包配置 (package.xml)
- 📦 **独立运行**: Web 模块可以直接 `mvn spring-boot:run` 启动

### 示例 2: 生成分类管理 Web 应用 (Web 模块)

**用户输入:**
```
-- 分类管理系统
---- 分类管理模块
------ 分类树形结构
------ 分类 CRUD 操作
```

**系统解析并提示确认:**

```
📋 项目名称确认

从功能描述解析出以下项目：
- 分类管理系统 → category-system

请确认项目名称是否合适？
[✓] 确认使用上述项目名称
```

```
📋 模块名称确认

从功能描述解析出以下业务模块，并已自动添加 Web 应用模块：

业务模块 (非 Web):
1. 分类管理模块 → category-module

Web 应用模块:
2. 分类管理系统 Web 应用 → category-system-web

请确认以上模块名称是否合适？
[✓] 确认使用上述模块名称
[✎] 修改模块名称
```

**生成结构:**

```
category-system/
├── pom.xml
├── changeVersion.bat
├── category-module/                           # 非 Web 模块
│   ├── pom.xml
│   ├── category-module-api/
│   ├── category-module-domain/
│   ├── category-module-app/
│   ├── category-module-magapp/
│   └── category-module-dubbo/
└── category-system-web/                       # Web 应用模块 ⭐
    ├── pom.xml
    └── src/main/
        ├── java/com/ucbigdata/wisdomdata/category/app/web/
        │   └── CategorySystemWebApplication.java
        └── resources/
            ├── application.yml
            ├── application-dev.yml
            └── logback-spring.xml
```

**关键说明:**
- ✅ **Web 模块**: 完整的 Spring Boot 应用
- ✅ **启动类**: `CategorySystemWebApplication.java`
- ✅ **配置文件**: application.yml, application-dev.yml, logback-spring.xml
- 📦 **独立运行**: 可以直接启动

---

### 示例 3: 混合模式 (非 Web 模块 + Web 模块)

**用户输入:**
```
-- 指标管理系统
---- 分类管理模块
------ 分类树形结构
------ 分类 CRUD 操作
---- 配置管理模块
------ 系统配置项管理
---- 指标应用模块
------ 指标数据查询
------ 指标分析统计
```

**系统解析并提示确认:**

```
📋 项目名称确认

从功能描述解析出以下项目：
- 指标管理系统 → indicator-system

请确认项目名称是否合适？
[✓] 确认使用上述项目名称
```

```
📋 模块名称确认

从功能描述解析出以下业务模块，并已自动添加 Web 应用模块：

业务模块 (非 Web):
1. 分类管理模块 → category-module
2. 配置管理模块 → config-module
3. 指标应用模块 → indicator-app-module

Web 应用模块:
4. 指标管理系统 Web 应用 → indicator-system-web

请确认以上模块名称是否合适？
[✓] 确认使用上述模块名称
[✎] 修改模块名称
```

**生成结构:**
```
indicator-system/
├── pom.xml
├── category-module/           # 非 Web 模块
│   ├── pom.xml
│   ├── category-module-api/
│   ├── category-module-domain/
│   ├── category-module-app/
│   ├── category-module-magapp/
│   └── category-module-dubbo/
├── config-module/             # 非 Web 模块
│   ├── pom.xml
│   ├── config-module-api/
│   ├── config-module-domain/
│   ├── config-module-app/
│   ├── config-module-magapp/
│   └── config-module-dubbo/
├── indicator-app-module/      # 非 Web 模块
│   ├── pom.xml
│   ├── indicator-app-module-api/
│   ├── indicator-app-module-domain/
│   ├── indicator-app-module-app/
│   ├── indicator-app-module-magapp/
│   └── indicator-app-module-dubbo/
└── indicator-system-web/      # Web 应用模块 ⭐
    ├── pom.xml
    └── src/main/
        ├── java/com/ucbigdata/wisdomdata/indicator/app/web/
        │   └── IndicatorSystemWebApplication.java
        └── resources/
            ├── application.yml
            ├── application-dev.yml
            └── logback-spring.xml
```

**使用场景:**
- **非 Web 模块**: 作为依赖库被 Web 模块引用
- **Web 模块**: 整合所有业务模块，提供统一的 REST API
- 📦 **独立运行**: Web 模块可以直接启动
- **Web 模块**: 整合所有非 Web 模块，提供统一的 REST API

例如 `indicator-app-web/pom.xml` 会依赖:
```xml
<dependency>
    <groupId>com.ucbigdata.wisdomdata.indicator</groupId>
    <artifactId>category-module-app</artifactId>
    <version>${project.version}</version>
</dependency>
<dependency>
    <groupId>com.ucbigdata.wisdomdata.indicator</groupId>
    <artifactId>config-module-app</artifactId>
    <version>${project.version}</version>
</dependency>
```

**输入:**
```
模块名称：订单管理模块
英文名称：order
包路径：com.ucbigdata.wisdomdata.order
```

**生成步骤:**

系统会直接在现有工程中添加订单模块：

```
existing-project/
└── order-module/                       # 新增模块目录
    ├── pom.xml                         # 模块 POM
    ├── order-module-api/               # API 层
    │   └── pom.xml
    ├── order-module-domain/            # 领域层
    │   └── pom.xml
    ├── order-module-app/               # 应用层
    │   ├── pom.xml
    │   ├── src/main/
    │   │   ├── java/com/ucbigdata/wisdomdata/order/app/
    │   │   │   └── OrderModuleApplication.java
    │   │   └── resources/
    │   │       ├── application.yml
    │   │       ├── application-dev.yml
    │   │       └── logback-spring.xml
    └── order-module-dubbo/             # Dubbo 层
        └── pom.xml
```

**实现步骤:**

**1. 解析模块信息**
```java
ModuleMeta moduleMeta = new ModuleMeta();
moduleMeta.setName("order");
moduleMeta.setModuleName("order-module");
moduleMeta.setBasePackage("com.ucbigdata.wisdomdata.order");
moduleMeta.setDescription("订单管理模块");
moduleMeta.setSubModules(SubModuleTypeEnums.getSubModuleBeans(moduleMeta));
```

**2. 生成模块文件**
```java
ProjGenerateContext context = new ProjGenerateContext();
context.putProp(CONTEXT_META_PROJECT_KEY, existingProjectMeta);
context.putProp(CONTEXT_META_MODULE_KEY, moduleMeta);

// 生成模块 POM
generateModulePom(context);

// 生成子模块 POM
for (SubModuleMeta subModule : moduleMeta.getSubModules()) {
    context.putProp(CONTEXT_META_SUB_MODULE_KEY, subModule);
    generateSubModulePom(context);
}

// 生成配置文件
if (isWebModule(moduleMeta)) {
    generateWebConfigs(context);
}
```

**3. 更新父 POM**
```xml
<!-- 在父 POM 的 modules 节点添加新模块 -->
<modules>
    <module>existing-module</module>
    <module>order-module</module>  <!-- 新增 -->
</modules>
```

## 最佳实践

### 1. 命名规范

**项目名称:**
- 使用小写字母和中划线
- 格式：`{业务域}-{系统名}`
- 示例：`user-center`, `order-system`

**模块名称:**
- 使用小写字母和中划线
- 格式：`{模块名}-module`
- 示例：`user-module`, `order-module`

**包路径:**
- 全小写，使用点分隔
- 格式：`com.{公司}.{业务域}.{模块}`
- 示例：`com.ucbigdata.wisdomdata.user.module`

### 2. 版本管理

**版本号规范:**
```
主版本。次版本.修订版本 - 里程碑版本
示例：1.0.0-SNAPSHOT
```

**版本切换脚本:**
```batch
:: changeVersion.bat
@echo off
setlocal enabledelayedexpansion

set "OLD_VERSION=1.0.0-SNAPSHOT"
set "NEW_VERSION=1.0.1-SNAPSHOT"

for /r %%f in (pom.xml) do (
    (for /l "tokens=*" %%a in (%%f) do (
        set "line=%%a"
        setlocal enabledelayedexpansion
        echo !line:%OLD_VERSION%=%NEW_VERSION%!
        endlocal
    )) > %%f.tmp
    move /y %%f.tmp %%f
)
```

### 3. 依赖管理

**父 POM 统一管理:**
```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>common-framework-bom</artifactId>
            <version>${framework.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>
```

**子模块依赖原则:**
- API 层：无内部依赖
- DOMAIN 层：仅依赖 API 层
- APP 层：依赖 API + DOMAIN
- DUBBO 层：依赖 API + DOMAIN

### 4. 配置文件管理

**多环境配置:**
```
src/main/resources/
├── application.yml          # 通用配置
├── application-dev.yml      # 开发环境
├── application-test.yml     # 测试环境
├── application-uat.yml      # UAT 环境
└── application-prod.yml     # 生产环境
```

**配置优先级:**
```
命令行参数 > 环境变量 > application-{profile}.yml > application.yml
```

## 常见问题

### Q0: 为什么要确认项目名称和模块名称？

**A:** 
- ✅ **项目名称**是工程的根目录名和父 POM 的 artifactId
- ✅ **模块名称**直接影响子工程目录名和 POM 配置
- ✅ **避免自动生成不符合团队规范**的名称
- ✅ **减少后期修改成本**，一次性确认所有关键信息
- ✅ **自动添加 Web 模块**，确保项目可以独立运行

**确认流程:**
```
1. 解析功能描述 → 提取项目名称和模块列表
2. 提示确认项目名称 → [✓] 确认 / [✎] 修改
3. 提示确认模块名称 → 自动添加 Web 模块 → [✓] 确认 / [✎] 修改
4. 技术选型确认 → Spring Boot 版本、架构类型、包路径
5. 开始生成工程
```

### Q1: Web 模块和非 Web 模块有什么区别？

**A:** 
- **Web 模块** (`xxx-web`): 生成完整的 Spring Boot Web 应用
  - ✅ 包含 Application.java 启动类
  - ✅ 包含 application.yml, application-dev.yml, logback-spring.xml
  - ✅ 可以直接运行：`mvn spring-boot:run`
  - 📦 示例：`category-web`, `config-web`

- **非 Web 模块** (`xxx-module`): 生成技术分层子模块
  - ✅ 只生成 POM 文件和基础目录结构
  - ❌ 不包含 Java 代码和配置文件
  - 📚 作为依赖库被 Web 模块引用
  - 📦 示例：`category-module`, `config-module`

### Q2: 如何选择使用 Web 模块还是非 Web 模块？

**A:** 根据项目架构决定:

**方案一：单体架构** (推荐小型项目)
```yaml
modules:
  - name: indicator-app
    moduleName: indicator-app-web  # 一个 Web 模块整合所有功能
```
**说明**: 所有业务逻辑都在一个 Web 模块中，简单直接

**方案二：模块化架构** (推荐中型项目)
```yaml
modules:
  - name: category
    moduleName: category-module    # 业务模块 (非 Web)
  - name: config
    moduleName: config-module      # 业务模块 (非 Web)
  - name: app
    moduleName: indicator-app-web  # Web 应用，依赖上述模块
```
**说明**: 业务模块 + Web 模块的组合，技能会自动添加 Web 模块

**方案三：微服务架构** (推荐大型项目)
```yaml
modules:
  - name: category
    moduleName: category-web       # 独立部署的微服务
  - name: config
    moduleName: config-web         # 独立部署的微服务
  - name: scheduler
    moduleName: scheduler-web      # 独立部署的微服务
```
**说明**: 每个模块都是独立的 Web 应用，可以独立部署

### Q3: project.basePackage 和 module.basePackage 有什么区别？

**A:**
- **project.basePackage**: 项目级基础包路径
  - 格式：`com.ucbigdata.wisdomdata.{project-name}`
  - 示例：`com.ucbigdata.wisdomdata.indicator`

- **module.basePackage**: 模块级包路径
  - 格式：`{project.basePackage}.{module-name}`
  - 示例：`com.ucbigdata.wisdomdata.indicator.category`

**使用场景:**
- `project.basePackage`: 用于父 POM 和整体包管理
- `module.basePackage`: 用于模块内的类、接口、配置

### Q4: 为什么非 Web 模块不生成 Application.java?

**A:** 
- 非 Web 模块是**纯库项目**,不提供独立运行的服务
- 它们的作用是封装业务逻辑，供 Web 模块调用
- 只有 Web 模块才需要 Application.java 来启动 Spring Boot 应用

**典型依赖关系:**
```
indicator-app-web (Web 模块)
├── 依赖 category-module-app (非 Web 模块)
├── 依赖 config-module-app (非 Web 模块)
└── 依赖 scheduler-module-app (非 Web 模块)
```

### Q5: 如何自定义技术分层？

**A:** 修改 `SubModuleTypeEnums.java`

```java
public enum SubModuleTypeEnums {
    API("api", "编程接口", false),
    DOMAIN("domain", "领域层", true),
    APP("app", "应用接口层", true),
    MAGAPP("magapp", "管理接口层", true),
    DUBBO("dubbo", "服务实现", false),
    // 添加新的分层
    INFRA("infra", "基础设施层", true),
    ;
}
```

然后创建对应的 POM 模板：`submodule-infra-pom.xml.vm`

### Q6: 如何集成到 CI/CD?

**A:** 将工程生成集成到 Maven 构建

```xml
<plugin>
    <groupId>org.codehaus.mojo</groupId>
    <artifactId>exec-maven-plugin</artifactId>
    <executions>
        <execution>
            <id>generate-project</id>
            <phase>initialize</phase>
            <goals>
                <goal>java</goal>
            </goals>
            <configuration>
                <mainClass>com.ucbigdata.ProjectGenerator</mainClass>
            </configuration>
        </execution>
    </executions>
</plugin>
```

### Q7: 如何支持 Spring Boot 3?

**A:** 创建 SB3 专用模板目录

```
proj-template/
├── v5.0.0/           # Spring Boot 2.x
└── v6.0.0-sb3/       # Spring Boot 3.x
```

在模板中使用 `jakarta.*` 包替代 `javax.*`

## 相关技能

- **代码生成技能**: 生成具体业务代码 (Entity/Mapper/Service/Controller)
- **数据库设计审查**: 确保表结构符合工程规范
- **单元测试生成**: 为生成的工程编写测试用例
