# 项目生成示例

## 示例 1: 生成用户中心系统

### 需求描述

创建一个用户中心系统，包含以下模块:
- 用户管理模块
- 角色管理模块

### 输入参数

```yaml
projectName: user-center
projectVersion: 1.0.0-SNAPSHOT
templateVersion: v5.0.0
frameworkVersion: 5.0.0
casVersion: 5.0.0
basePackage: com.ucbigdata.wisdomdata.user
description: 用户中心系统
```

### 功能模块描述

```
-- 用户中心系统

---- 用户管理模块

------ 用户信息管理

------ 用户权限管理

---- 角色管理模块

------ 角色配置

------ 权限分配
```

### 调用生成

```bash
curl -X POST http://localhost:8080/code-generator/api/project/generate \
  -H "Content-Type: application/json" \
  -d '{
    "projectName": "user-center",
    "projectVersion": "1.0.0-SNAPSHOT",
    "templateVersion": "v5.0.0",
    "frameworkVersion": "5.0.0",
    "casVersion": "5.0.0",
    "basePackage": "com.ucbigdata.wisdomdata.user",
    "description": "用户中心系统"
  }' \
  --output user-center.zip
```

### 生成的工程结构

```
user-center/
├── pom.xml                                    # 父工程 POM
├── changeVersion.bat                          # 版本切换脚本
├── user-module/                               # 用户管理子工程
│   ├── pom.xml                                # 子工程 POM
│   ├── user-module-api/                       # API 层
│   │   └── pom.xml
│   │   └── src/main/java/com/ucbigdata/user/api/
│   │       ├── dto/                           # 数据传输对象
│   │       │   ├── UserReq.java
│   │       │   └── UserRsp.java
│   │       ├── constant/                      # 常量
│   │       │   └── UserConstant.java
│   │       └── api/                           # 接口定义
│   │           └── IUserApi.java
│   ├── user-module-domain/                    # 领域层
│   │   └── pom.xml
│   │   └── src/main/java/com/ucbigdata/user/domain/
│   │       ├── entity/                        # 实体类
│   │       │   └── User.java
│   │       ├── mapper/                        # Mapper 接口
│   │       │   └── UserMapper.java
│   │       ├── service/                       # 服务层
│   │       │   ├── UserService.java
│   │       │   └── impl/
│   │       │       └── UserServiceImpl.java
│   │       └── repository/                    # 仓储层
│   │           └── UserRepository.java
│   ├── user-module-app/                       # 应用层
│   │   └── pom.xml
│   │   └── src/main/
│   │       ├── java/com/ucbigdata/user/app/
│   │       │   ├── UserModuleApplication.java # 启动类
│   │       │   ├── controller/                # Controller
│   │       │   │   └── UserController.java
│   │       │   └── config/                    # 配置类
│   │       │       └── WebConfig.java
│   │       └── resources/
│   │           ├── application.yml            # 应用配置
│   │           ├── application-dev.yml        # 开发环境配置
│   │           └── logback-spring.xml         # 日志配置
│   └── user-module-dubbo/                     # Dubbo 层
│       └── pom.xml
│       └── src/main/java/com/ucbigdata/user/dubbo/
│           └── service/
│               └── UserDubboServiceImpl.java
└── role-module/                               # 角色管理子工程
    ├── pom.xml
    ├── role-module-api/
    ├── role-module-domain/
    ├── role-module-app/
    └── role-module-dubbo/
```

### 生成的关键文件

**1. 父工程 pom.xml**
```xml
<project>
    <modelVersion>4.0.0</modelVersion>
    <parent>
        <groupId>com.ucbigdata.wisdomdata</groupId>
        <artifactId>data-intelinnovation</artifactId>
        <version>5.0.0</version>
    </parent>
    <artifactId>user-center</artifactId>
    <version>1.0.0-SNAPSHOT</version>
    <packaging>pom</packaging>
    <name>用户中心系统</name>
    <description>用户中心系统</description>
    
    <modules>
        <module>user-module</module>
        <module>role-module</module>
    </modules>
    
    <properties>
        <cas.version>5.0.0</cas.version>
        <spring-boot-dependencies.version>2.5.4</spring-boot-dependencies.version>
    </properties>
</project>
```

**2. user-module/pom.xml**
```xml
<project>
    <parent>
        <groupId>com.ucbigdata.wisdomdata</groupId>
        <artifactId>user-center</artifactId>
        <version>1.0.0-SNAPSHOT</version>
    </parent>
    <artifactId>user-module</artifactId>
    <packaging>pom</packaging>
    <name>用户管理模块</name>
    <description>用户管理模块</description>
    
    <modules>
        <module>user-module-api</module>
        <module>user-module-domain</module>
        <module>user-module-app</module>
        <module>user-module-dubbo</module>
    </modules>
</project>
```

**3. user-module-domain/pom.xml**
```xml
<project>
    <parent>
        <groupId>com.ucbigdata.wisdomdata</groupId>
        <artifactId>user-module</artifactId>
        <version>1.0.0-SNAPSHOT</version>
    </parent>
    <artifactId>user-module-domain</artifactId>
    <name>用户管理模块 - 领域层</name>
    
    <dependencies>
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>user-module-api</artifactId>
            <version>${project.version}</version>
        </dependency>
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>pattern-spring-boot-starter</artifactId>
        </dependency>
    </dependencies>
</project>
```

**4. Application 启动类**
```java
package com.ucbigdata.wisdomdata.user.app;

import org.mybatis.spring.annotation.MapperScan;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.ComponentScan;

@SpringBootApplication
@MapperScan(basePackages = {"com.ucbigdata.wisdomdata.user.**.mapper"})
@ComponentScan(basePackages = {"com.ucbigdata.wisdomdata.user"})
public class UserModuleApplication {
    public static void main(String[] args) {
        SpringApplication.run(UserModuleApplication.class, args);
    }
}
```

**5. application.yml**
```yaml
spring:
  application:
    name: user-module
  
  datasource:
    driver-class-name: com.mysql.cj.jdbc.Driver
    url: jdbc:mysql://localhost:3306/user_center?useUnicode=true&characterEncoding=utf8
    username: root
    password: root

server:
  port: 8080
  servlet:
    context-path: /user-module

logging:
  config: classpath:logback-spring.xml
```

## 示例 2: 添加订单模块到现有工程

### 需求

在已有的 `user-center` 工程中添加订单管理模块

### 输入

```
模块名称：订单管理模块
英文名称：order
包路径：com.ucbigdata.order
```

### 生成步骤

**步骤 1: 准备元数据**
```java
ModuleMeta moduleMeta = new ModuleMeta();
moduleMeta.setName("order");
moduleMeta.setModuleName("order-module");
moduleMeta.setBasePackage("com.ucbigdata.order");
moduleMeta.setDescription("订单管理模块");
moduleMeta.setSubModules(SubModuleTypeEnums.getSubModuleBeans(moduleMeta));
```

**步骤 2: 生成模块文件**
```bash
# 解压现有工程
unzip user-center.zip -d temp/

# 使用代码生成器生成订单模块
curl -X POST http://localhost:8080/code-generator/api/module/add \
  -H "Content-Type: application/json" \
  -d '{
    "projectName": "user-center",
    "moduleName": "order",
    "basePackage": "com.ucbigdata.order",
    "description": "订单管理模块"
  }' \
  --output order-module.zip

# 解压并合并
unzip order-module.zip -d temp/
```

**步骤 3: 更新父 POM**

编辑 `temp/pom.xml`,添加新模块:
```xml
<modules>
    <module>user-module</module>
    <module>order-module</module>  <!-- 新增 -->
</modules>
```

**步骤 4: 重新打包**
```bash
cd temp/
zip -r ../user-center-with-order.zip ./*
```

### 生成的订单模块结构

```
order-module/
├── pom.xml
├── order-module-api/
│   └── pom.xml
│   └── src/main/java/com/ucbigdata/order/api/
│       ├── dto/
│       │   ├── OrderReq.java
│       │   ├── OrderRsp.java
│       │   ├── OrderItemReq.java
│       │   └── OrderItemRsp.java
│       └── api/
│           └── IOrderApi.java
├── order-module-domain/
│   └── pom.xml
│   └── src/main/java/com/ucbigdata/order/domain/
│       ├── entity/
│       │   ├── Order.java
│       │   └── OrderItem.java
│       ├── mapper/
│       │   └── OrderMapper.java
│       └── service/
│           ├── OrderService.java
│           └── impl/
│               └── OrderServiceImpl.java
├── order-module-app/
│   └── pom.xml
│   └── src/main/
│       ├── java/com/ucbigdata/order/app/
│       │   ├── controller/
│       │   │   └── OrderController.java
│       │   └── config/
│       │       └── OrderConfig.java
│       └── resources/
│           ├── application.yml
│           └── logback-spring.xml
└── order-module-dubbo/
    └── pom.xml
    └── src/main/java/com/ucbigdata/order/dubbo/
        └── service/
            └── OrderDubboServiceImpl.java
```

## 示例 3: 自定义子模块类型

### 需求

在标准分层基础上增加基础设施层 (INFRA)

### 实现步骤

**步骤 1: 扩展枚举类**
```java
public enum SubModuleTypeEnums {
    API("api", "编程接口", false),
    DOMAIN("domain", "领域层", true),
    APP("app", "应用接口层", true),
    DUBBO("dubbo", "服务实现", false),
    // 新增基础设施层
    INFRA("infra", "基础设施层", true),
    ;
    
    // ... 其他代码
}
```

**步骤 2: 创建 POM 模板**

创建 `submodule-infra-pom.xml.vm`:
```xml
<project>
    <parent>
        <artifactId>${module.moduleName}</artifactId>
        <version>${projectVersion}</version>
    </parent>
    <artifactId>${subModule.name}</artifactId>
    <name>${subModule.description}</name>
    
    <dependencies>
        <dependency>
            <groupId>com.ucbigdata.wisdomdata</groupId>
            <artifactId>common-tools</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-integration</artifactId>
        </dependency>
    </dependencies>
</project>
```

**步骤 3: 创建生成器**

创建 `SubModuleInfraPomGenerateProvider.java`:
```java
public class SubModuleInfraPomGenerateProvider extends AbsVelocityProjGenerateProvider {
    
    @Override
    public String getTemplateName() {
        return "submodule-infra-pom.xml.vm";
    }
    
    @Override
    Map<String, Object> getTemplateParams(ProjGenerateContext context) {
        Map<String, Object> params = new HashMap<>();
        ProjectMeta projectMeta = (ProjectMeta) context.getProp(CONTEXT_META_PROJECT_KEY);
        ModuleMeta moduleMeta = (ModuleMeta) context.getProp(CONTEXT_META_MODULE_KEY);
        SubModuleMeta subModuleMeta = (SubModuleMeta) context.getProp(CONTEXT_META_SUB_MODULE_KEY);
        
        params.put("project", projectMeta);
        params.put("module", moduleMeta);
        params.put("subModule", subModuleMeta);
        params.put("projectVersion", projectMeta.getArtifactsVersion().get("projectVersion"));
        
        return params;
    }
    
    @Override
    String getFileName(ProjGenerateContext context) {
        return "pom.xml";
    }
    
    @Override
    String getFilePath(ProjGenerateContext context) {
        ModuleMeta moduleMeta = (ModuleMeta) context.getProp(CONTEXT_META_MODULE_KEY);
        SubModuleMeta subModuleMeta = (SubModuleMeta) context.getProp(CONTEXT_META_SUB_MODULE_KEY);
        return moduleMeta.getModuleName() + File.separator + subModuleMeta.getName();
    }
    
    @Override
    public boolean supports(ProjGenerateContext context) {
        if (!context.containsKey(CONTEXT_META_SUB_MODULE_KEY))
            return false;
        SubModuleMeta subModule = (SubModuleMeta) context.getProp(CONTEXT_META_SUB_MODULE_KEY);
        return "infra".equals(subModule.getName().split("-")[1]);
    }
}
```

**步骤 4: 注册生成器**

在 `ProjGenerateConfig.java` 中添加:
```java
@Bean
public ProjGenerateManager getProjGenerateManager() {
    List<ProjGenerateProvider> providers = new ArrayList<>();
    // ... 现有生成器
    providers.add(new SubModuleInfraPomGenerateProvider()); // 新增
    return new VelocityProjGenerateManager(providers);
}
```

### 生成结果

```
order-module/
├── order-module-api/
├── order-module-domain/
├── order-module-app/
├── order-module-dubbo/
└── order-module-infra/          # 新增基础设施层
    └── pom.xml
    └── src/main/java/com/ucbigdata/order/infra/
        ├── adapter/             # 适配器
        │   ├── MessageQueueAdapter.java
        │   └── FileSystemAdapter.java
        ├── component/           # 组件
        │   ├── EmailComponent.java
        │   └── SmsComponent.java
        └── config/              # 配置
            └── InfraConfig.java
```

## 示例 4: 生成非 Web 模块

### 需求

生成一个纯工具模块，不需要 Web 配置和启动脚本

### 实现

**步骤 1: 标记为非 Web 模块**
```java
ModuleMeta moduleMeta = new ModuleMeta();
moduleMeta.setName("common-utils");
moduleMeta.setModuleName("common-utils");
moduleMeta.setBasePackage("com.ucbigdata.common");
moduleMeta.setDescription("通用工具模块");
moduleMeta.setWebModule(false);  // 标记为非 Web 模块
```

**步骤 2: 生成时跳过 Web 配置**
```java
private void generateCode(ZipOutputStream zip, ProjGenerateContext context) {
    ModuleMeta moduleMeta = (ModuleMeta) context.getProp(CONTEXT_META_MODULE_KEY);
    
    // 生成基础 POM
    List<SourceCodeFileMeta> files = projGenerateManager.generate(context);
    for (SourceCodeFileMeta file : files) {
        zip.putNextEntry(new ZipEntry(file.getPath() + "/" + file.getFileName()));
        IOUtils.write(file.getContent(), zip, StandardCharsets.UTF_8);
    }
    
    // 如果是 Web 模块，生成额外配置
    if (moduleMeta.isWebModule()) {
        generateWebConfigs(zip, context);
    }
}
```

### 生成结果

```
common-utils/
├── pom.xml
├── common-utils-api/
│   └── pom.xml
│   └── src/main/java/com/ucbigdata/common/api/
│       └── utils/
│           ├── StringUtils.java
│           └── DateUtils.java
└── common-utils-domain/
    └── pom.xml
    └── src/main/java/com/ucbigdata/common/domain/
        └── helper/
            └── ValidationHelper.java
```

**不包含:**
- ❌ application.yml
- ❌ logback-spring.xml
- ❌ start.sh / stop.sh
- ❌ Application 启动类

## 示例 5: 批量生成多个系统

### 脚本 (PowerShell)

```powershell
# 定义要生成的系统列表
$systems = @(
    @{
        projectName = "user-center"
        description = "用户中心系统"
        basePackage = "com.ucbigdata.wisdomdata.user"
        modules = @("user", "role", "permission")
    },
    @{
        projectName = "order-system"
        description = "订单中心系统"
        basePackage = "com.ucbigdata.order"
        modules = @("order", "order-item", "cart")
    },
    @{
        projectName = "product-system"
        description = "商品中心系统"
        basePackage = "com.ucbigdata.product"
        modules = @("product", "category", "brand")
    }
)

# 批量生成
foreach ($system in $systems) {
    Write-Host "Generating $($system.projectName)..."
    
    $body = @{
        projectName = $system.projectName
        projectVersion = "1.0.0-SNAPSHOT"
        templateVersion = "v5.0.0"
        frameworkVersion = "5.0.0"
        casVersion = "5.0.0"
        basePackage = $system.basePackage
        description = $system.description
    } | ConvertTo-Json
    
    $response = Invoke-RestMethod `
        -Uri "http://localhost:8080/code-generator/api/project/generate" `
        -Method POST `
        -ContentType "application/json" `
        -Body $body
    
    # 保存 ZIP 文件
    $zipPath = ".\generated\$($system.projectName).zip"
    [System.IO.File]::WriteAllBytes($zipPath, $response)
    
    Write-Host "Generated $($system.projectName) successfully"
}
```

### 生成结果

```
generated/
├── user-center.zip
├── order-system.zip
└── product-system.zip
```

## 示例 6: 集成到 Maven 构建

### pom.xml 配置

```xml
<project>
    <build>
        <plugins>
            <plugin>
                <groupId>org.codehaus.mojo</groupId>
                <artifactId>exec-maven-plugin</artifactId>
                <version>3.1.0</version>
                <executions>
                    <execution>
                        <id>generate-project-structure</id>
                        <phase>initialize</phase>
                        <goals>
                            <goal>java</goal>
                        </goals>
                        <configuration>
                            <mainClass>com.ucbigdata.wisdomdata.fin.GeneratorApp</mainClass>
                            <arguments>
                                <argument>--generate-project</argument>
                                <argument>--projectName=my-project</argument>
                                <argument>--modules=user,order,product</argument>
                                <argument>--output=${project.build.directory}/generated-project</argument>
                            </arguments>
                        </configuration>
                    </execution>
                </executions>
            </plugin>
        </plugins>
    </build>
</project>
```

### 运行生成

```bash
mvn clean initialize

# 生成的项目将在 target/generated-project 目录下
```

## 示例 7: 从功能描述解析模块

### 解析器实现

```java
public class ModuleDescriptionParser {
    
    /**
     * 解析功能模块描述
     * @param description 功能描述文本
     * @return 项目元数据
     */
    public ProjectMeta parse(String description) {
        ProjectMeta projectMeta = new ProjectMeta();
        List<ModuleMeta> modules = new ArrayList<>();
        
        String[] lines = description.split("\n");
        ModuleMeta currentModule = null;
        
        for (String line : lines) {
            line = line.trim();
            
            if (line.startsWith("-- ")) {
                // 系统名称
                String projectName = line.substring(3).trim();
                projectMeta.setName(toCamelCase(projectName));
                projectMeta.setDescription(projectName);
                
            } else if (line.startsWith("---- ")) {
                // 模块名称
                String moduleName = line.substring(5).trim();
                currentModule = new ModuleMeta();
                currentModule.setName(toCamelCase(moduleName));
                currentModule.setModuleName(currentModule.getName() + "-module");
                currentModule.setDescription(moduleName);
                modules.add(currentModule);
                
            } else if (line.startsWith("------ ") && currentModule != null) {
                // 功能描述
                String featureName = line.substring(7).trim();
                // 可以将功能描述收集起来，用于生成文档或注释
                currentModule.addFeature(featureName);
            }
        }
        
        projectMeta.setModuleMetas(modules);
        return projectMeta;
    }
    
    private String toCamelCase(String text) {
        // 中文转拼音，或使用英文映射
        // 这里简化处理
        return text.toLowerCase().replaceAll("\\s+", "-");
    }
}
```

### 使用示例

```java
String description = """
-- 用户中心系统

---- 用户管理模块

------ 用户信息管理

------ 用户权限管理

---- 角色管理模块

------ 角色配置

------ 权限分配
""";

ModuleDescriptionParser parser = new ModuleDescriptionParser();
ProjectMeta projectMeta = parser.parse(description);

// 设置其他参数
projectMeta.setBasePackage("com.ucbigdata.wisdomdata.user");
projectMeta.setArtifactsVersion(buildArtifactsVersion());

// 调用生成器
ProjectGenParamBean paramBean = new ProjectGenParamBean();
paramBean.setProjectName(projectMeta.getName());
paramBean.setProjectVersion("1.0.0-SNAPSHOT");
// ... 其他参数

byte[] zipData = projectGeneratorService.generatorProject(paramBean);
```

## 示例 8: 版本切换脚本

### changeVersion.bat

```batch
@echo off
setlocal enabledelayedexpansion

echo 当前版本切换工具
echo.

set /p OLD_VERSION=请输入旧版本号 (默认：1.0.0-SNAPSHOT): 
set /p NEW_VERSION=请输入新版本号 (默认：1.0.1-SNAPSHOT): 

if "%OLD_VERSION%"=="" set OLD_VERSION=1.0.0-SNAPSHOT
if "%NEW_VERSION%"=="" set NEW_VERSION=1.0.1-SNAPSHOT

echo.
echo 开始替换版本：%OLD_VERSION% -> %NEW_VERSION%
echo.

set count=0

for /r %%f in (*.xml) do (
    findstr /c:"%OLD_VERSION%" "%%f" >nul
    if not errorlevel 1 (
        echo 处理：%%f
        
        (for /f "tokens=*" %%a in ('type "%%f"') do (
            set "line=%%a"
            setlocal enabledelayedexpansion
            echo !line:%OLD_VERSION%=%NEW_VERSION%!
            endlocal
        )) > "%%f.tmp"
        
        move /y "%%f.tmp" "%%f" >nul
        set /a count+=1
    )
)

echo.
echo 版本切换完成！共处理 %count% 个文件
echo.
pause
```

### 使用方式

```batch
changeVersion.bat
# 按提示输入旧版本号和新版本号
# 自动替换所有 POM 文件中的版本号
```

## 总结

以上示例展示了项目生成器的典型使用场景:

1. **基础项目生成**: 单系统多模块
2. **添加模块**: 在现有工程中扩展
3. **自定义分层**: 扩展技术分层
4. **非 Web 模块**: 生成纯工具模块
5. **批量生成**: 脚本自动化
6. **Maven 集成**: 集成到构建流程
7. **描述解析**: 从文字描述解析结构
8. **版本管理**: 版本切换工具

实际使用时应根据项目需求灵活调整。
