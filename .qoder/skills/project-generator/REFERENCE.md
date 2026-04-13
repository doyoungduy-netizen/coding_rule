# 项目生成器参考文档

## 目录结构

```
code-generator/src/main/java/com/ucbigdata/wisdomdata/fin/services/projgen/
├── domain/
│   ├── beans/
│   │   ├── ProjGenerateContext.java      # 工程生成上下文
│   │   ├── ProjectGenParamBean.java      # 生成参数对象
│   │   ├── ProjectMeta.java              # 项目元数据
│   │   ├── ModuleMeta.java               # 模块元数据
│   │   └── SubModuleMeta.java            # 子模块元数据
│   └── service/
│       ├── ProjectGeneratorService.java       # 生成服务接口
│       ├── ProjectGeneratorServiceImpl.java   # 生成服务实现
│       └── ProjGenerateManager.java           # 生成管理器
├── velocity/
│   ├── VelocityProjGenerateManager.java  # Velocity 生成管理器
│   ├── ProjGenerateProvider.java         # 生成提供者接口
│   └── provider/
│       ├── AbsVelocityProjGenerateProvider.java  # 抽象基类
│       ├── ProjPomGenerateProvider.java          # 父 POM 生成器
│       ├── ModulePomGenerateProvider.java        # 模块 POM 生成器
│       ├── SubModuleApiPomGenerateProvider.java  # API 层生成器
│       ├── SubModuleDomainPomGenerateProvider.java # DOMAIN 层生成器
│       ├── SubModuleAppPomGenerateProvider.java  # APP 层生成器
│       └── ... (其他生成器)
└── config/
    └── ProjGenerateConfig.java           # 生成器配置
```

## 核心类详解

### 1. ProjectMeta (项目元数据)

```java
@Data
public class ProjectMeta implements Meta {
    private String id;                              // 项目主键
    private Map<String, String> artifactsVersion;   // 版本信息
    private String name;                            // 项目名称
    private String description;                     // 项目描述
    private String basePackage;                     // 基础包路径
    private ProjectMeta projectMeta;                // 父项目元数据
    private List<ModuleMeta> moduleMetas;           // 模块列表
}
```

**用途:** 封装项目级别的元数据信息，用于模板渲染

**关键字段:**
- `artifactsVersion`: 包含 `templateVersion`, `projectVersion`, `casVersion`, `frameworkVersion`
- `basePackage`: Java 包的基础路径，如 `com.ucbigdata.wisdomdata.user`
- `moduleMetas`: 所有子模块的元数据列表

### 2. ModuleMeta (模块元数据)

```java
@Data
public class ModuleMeta implements Meta {
    private String name;                            // 模块名称
    private String moduleName;                      // 模块工程名
    private String[] tablePrefix;                   // 表前缀
    private String basePackage;                     // 基础包路径
    private String description;                     // 模块描述
    private ProjectMeta projectMeta;                // 所属项目
    private List<SubModuleMeta> subModules;         // 技术分层子模块
}
```

**用途:** 封装业务模块级别的元数据

**示例:**
```java
ModuleMeta moduleMeta = new ModuleMeta();
moduleMeta.setName("user");
moduleMeta.setModuleName("user-module");
moduleMeta.setBasePackage("com.ucbigdata.wisdomdata.user");
moduleMeta.setDescription("用户管理模块");
moduleMeta.setSubModules(SubModuleTypeEnums.getSubModuleBeans(moduleMeta));
```

### 3. SubModuleMeta (子模块元数据)

```java
@Data
public class SubModuleMeta implements Meta {
    private String name;                            // 子模块名称
    private String description;                     // 子模块描述
    private ModuleMeta parentModule;                // 父模块
}
```

**用途:** 封装技术分层子模块 (API/DOMAIN/APP/DUBBO)

**生成规则:**
```java
// 由 SubModuleTypeEnums 自动生成
public static List<SubModuleMeta> getSubModuleBeans(ModuleMeta moduleMeta) {
    List<SubModuleMeta> result = new ArrayList<>();
    for (SubModuleTypeEnums type : SubModuleTypeEnums.values()) {
        SubModuleMeta subModule = new SubModuleMeta(moduleMeta);
        subModule.setName(moduleMeta.getModuleName() + "-" + type.getName());
        subModule.setDescription(moduleMeta.getDescription() + "-" + type.getDescription());
        result.add(subModule);
    }
    return result;
}
```

### 4. ProjGenerateContext (生成上下文)

```java
public class ProjGenerateContext {
    private Map<String, Object> props = new HashMap<>();
    
    public void putProp(String key, Object value) {
        props.put(key, value);
    }
    
    public Object getProp(String key) {
        return props.get(key);
    }
    
    public boolean containsKey(String key) {
        return props.containsKey(key);
    }
}
```

**用途:** 在生成过程中传递上下文信息

**关键常量:**
```java
// AbsVelocityProjGenerateProvider 中定义
public static final String CONTEXT_META_KEY = "metaType";
public static final String CONTEXT_META_PROJECT_KEY = "projectMeta";
public static final String CONTEXT_META_MODULE_KEY = "moduleMeta";
public static final String CONTEXT_META_SUB_MODULE_KEY = "subModuleMeta";
```

**使用示例:**
```java
ProjGenerateContext context = new ProjGenerateContext();
context.putProp(CONTEXT_META_KEY, ProjectMeta.class);
context.putProp(CONTEXT_META_PROJECT_KEY, projectMeta);
context.putProp(CONTEXT_META_MODULE_KEY, moduleMeta);
```

### 5. ProjGenerateProvider (生成提供者接口)

```java
public interface ProjGenerateProvider {
    /**
     * 生成工程文件
     */
    SourceCodeFileMeta generate(ProjGenerateContext context);
    
    /**
     * 是否支持当前上下文
     */
    boolean supports(ProjGenerateContext context);
}
```

**抽象基类实现:**
```java
public abstract class AbsVelocityProjGenerateProvider implements ProjGenerateProvider {
    
    @Override
    public SourceCodeFileMeta generate(ProjGenerateContext context) {
        // 1. 提取元数据
        ProjectMeta projectMeta = (ProjectMeta) context.getProp(CONTEXT_META_PROJECT_KEY);
        ModuleMeta moduleMeta = (ModuleMeta) context.getProp(CONTEXT_META_MODULE_KEY);
        SubModuleMeta subModuleMeta = (SubModuleMeta) context.getProp(CONTEXT_META_SUB_MODULE_KEY);
        
        // 2. 准备模板参数
        Map<String, Object> params = getTemplateParams(context);
        
        // 3. 渲染模板
        String templateContent = loadTemplate(getTemplateName());
        String content = renderTemplate(templateContent, params);
        
        // 4. 构建文件元数据
        SourceCodeFileMeta fileMeta = new SourceCodeFileMeta();
        fileMeta.setFileName(getFileName(context));
        fileMeta.setPath(getFilePath(context));
        fileMeta.setContent(content);
        
        return fileMeta;
    }
    
    protected abstract String getTemplateName();
    protected abstract Map<String, Object> getTemplateParams(ProjGenerateContext context);
    protected abstract String getFileName(ProjGenerateContext context);
    protected abstract String getFilePath(ProjGenerateContext context);
}
```

## 生成器提供者实现

### 1. ProjPomGenerateProvider (父工程 POM 生成器)

```java
public class ProjPomGenerateProvider extends AbsVelocityProjGenerateProvider {
    
    @Override
    public String getTemplateName() {
        return "proj-pom.xml.vm";
    }
    
    @Override
    Map<String, Object> getTemplateParams(ProjGenerateContext context) {
        Map<String, Object> params = new HashMap<>();
        ProjectMeta projectMeta = (ProjectMeta) context.getProp(CONTEXT_META_PROJECT_KEY);
        
        params.put("projectName", projectMeta.getName());
        params.put("projectDescription", projectMeta.getDescription());
        params.put("projectVersion", projectMeta.getArtifactsVersion().get("projectVersion"));
        params.put("frameworkVersion", projectMeta.getArtifactsVersion().get("frameworkVersion"));
        params.put("casVersion", projectMeta.getArtifactsVersion().get("casVersion"));
        params.put("modules", projectMeta.getModuleMetas());
        
        return params;
    }
    
    @Override
    String getFileName(ProjGenerateContext context) {
        return "pom.xml";
    }
    
    @Override
    String getFilePath(ProjGenerateContext context) {
        return "";  // 根目录
    }
    
    @Override
    public boolean supports(ProjGenerateContext context) {
        Class<? extends Meta> metaType = (Class<? extends Meta>) context.getProp(CONTEXT_META_KEY);
        return metaType.isAssignableFrom(ProjectMeta.class);
    }
}
```

### 2. ModulePomGenerateProvider (子工程 POM 生成器)

```java
public class ModulePomGenerateProvider extends AbsVelocityProjGenerateProvider {
    
    @Override
    public String getTemplateName() {
        return "module-pom.xml.vm";
    }
    
    @Override
    Map<String, Object> getTemplateParams(ProjGenerateContext context) {
        Map<String, Object> params = new HashMap<>();
        ProjectMeta projectMeta = (ProjectMeta) context.getProp(CONTEXT_META_PROJECT_KEY);
        ModuleMeta moduleMeta = (ModuleMeta) context.getProp(CONTEXT_META_MODULE_KEY);
        
        params.put("project", projectMeta);
        params.put("module", moduleMeta);
        params.put("subModules", moduleMeta.getSubModules());
        params.put("projectVersion", projectMeta.getArtifactsVersion().get("projectVersion"));
        
        return params;
    }
    
    @Override
    String getFileName(ProjGenerateContext context) {
        ModuleMeta moduleMeta = (ModuleMeta) context.getProp(CONTEXT_META_MODULE_KEY);
        return "pom.xml";
    }
    
    @Override
    String getFilePath(ProjGenerateContext context) {
        ModuleMeta moduleMeta = (ModuleMeta) context.getProp(CONTEXT_META_MODULE_KEY);
        return moduleMeta.getModuleName();
    }
    
    @Override
    public boolean supports(ProjGenerateContext context) {
        if (!context.containsKey(CONTEXT_META_MODULE_KEY))
            return false;
        Class<? extends Meta> metaType = (Class<? extends Meta>) context.getProp(CONTEXT_META_KEY);
        return metaType.isAssignableFrom(ModuleMeta.class);
    }
}
```

### 3. SubModuleDomainPomGenerateProvider (领域层 POM 生成器)

```java
public class SubModuleDomainPomGenerateProvider extends AbsVelocityProjGenerateProvider {
    
    @Override
    public String getTemplateName() {
        return "submodule-domain-pom.xml.vm";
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
        return "domain".equals(subModule.getName().split("-")[1]);
    }
}
```

### 4. WebApplicationCodeGenerateProvider (启动类生成器)

```java
public class WebApplicationCodeGenerateProvider extends AbsWebConfGenerateProvider {
    
    @Override
    public String getTemplateName() {
        return "module-web-Application.java.vm";
    }
    
    @Override
    Map<String, Object> getTemplateParams(ProjGenerateContext context) {
        Map<String, Object> params = new HashMap<>();
        ModuleMeta moduleMeta = (ModuleMeta) context.getProp(CONTEXT_META_MODULE_KEY);
        
        params.put("basePackage", moduleMeta.getBasePackage());
        params.put("moduleName", moduleMeta.getName());
        
        return params;
    }
    
    @Override
    String getFileName(ProjGenerateContext context) {
        ModuleMeta moduleMeta = (ModuleMeta) context.getProp(CONTEXT_META_MODULE_KEY);
        String className = toClassName(moduleMeta.getName()) + "Application.java";
        return className;
    }
    
    @Override
    String getFilePath(ProjGenerateContext context) {
        ModuleMeta moduleMeta = (ModuleMeta) context.getProp(CONTEXT_META_MODULE_KEY);
        return moduleMeta.getModuleName() + File.separator + 
               "src" + File.separator + "main" + File.separator + "java" + File.separator +
               moduleMeta.getBasePackage().replace(".", File.separator);
    }
}
```

## VelocityProjGenerateManager

### 核心实现

```java
public class VelocityProjGenerateManager implements ProjGenerateManager {
    
    private List<ProjGenerateProvider> providers;
    
    public VelocityProjGenerateManager(List<ProjGenerateProvider> providers) {
        this.providers = providers;
    }
    
    @Override
    public List<SourceCodeFileMeta> generate(ProjGenerateContext context) {
        List<SourceCodeFileMeta> result = new ArrayList<>();
        
        for (ProjGenerateProvider provider : providers) {
            if (provider.supports(context)) {
                try {
                    SourceCodeFileMeta file = provider.generate(context);
                    result.add(file);
                } catch (Exception e) {
                    log.error("生成文件失败：{}", file, e);
                }
            }
        }
        
        return result;
    }
}
```

### 工作流程

1. **遍历所有提供者**: 按顺序检查每个 `ProjGenerateProvider`
2. **条件判断**: 调用 `supports()` 判断是否应该生成
3. **生成文件**: 调用 `generate()` 生成文件内容
4. **收集结果**: 将所有生成的文件收集到列表中
5. **返回结果**: 返回所有文件的元数据列表

## 模板引擎

### Velocity 模板渲染

**核心工具类:**
```java
public class VelocityTemplateUtil {
    
    private static VelocityEngine velocityEngine;
    
    static {
        velocityEngine = new VelocityEngine();
        Properties props = new Properties();
        props.setProperty("resource.loader", "class");
        props.setProperty("class.resource.loader.class", 
            "org.apache.velocity.runtime.resource.loader.ClasspathResourceLoader");
        velocityEngine.init(props);
    }
    
    public static String renderTemplate(String templateName, Map<String, Object> context) {
        VelocityContext velocityContext = new VelocityContext(context);
        StringWriter writer = new StringWriter();
        velocityEngine.merge(templateName, velocityContext, writer);
        return writer.toString();
    }
}
```

### 模板变量映射

**模板中的变量来源:**
```java
// 在 getTemplateParams() 中设置的参数
params.put("projectName", projectMeta.getName());
params.put("modules", projectMeta.getModuleMetas());
params.put("module", moduleMeta);
params.put("subModule", subModuleMeta);
params.put("projectVersion", "1.0.0-SNAPSHOT");
```

**在模板中使用:**
```velocity
<!-- 父 POM 模板 -->
<artifactId>${projectName}</artifactId>
<version>${projectVersion}</version>

#foreach ($module in $modules)
    <module>$module.moduleName</module>
#end

<!-- 子模块 POM 模板 -->
<artifactId>${subModule.name}</artifactId>
<name>${subModule.description}</name>
```

## 工程生成流程

### 完整流程

```java
@Service
public class ProjectGeneratorServiceImpl implements ProjectGeneratorService {
    
    @Autowired
    private ProjGenerateManager projGenerateManager;
    
    @Override
    public byte[] generatorProject(ProjectGenParamBean paramBean) {
        // 1. 准备版本信息
        Map<String, String> artifactsVersion = getArtifactsVersion(paramBean);
        
        // 2. 加载项目元数据
        ProjectMeta projectMeta = getProjectMeta(paramBean.getProjectName());
        projectMeta.setArtifactsVersion(artifactsVersion);
        
        // 3. 加载模块元数据
        List<ModuleMeta> moduleMetaList = getModulesMeta(projectMeta);
        projectMeta.setModuleMetas(moduleMetaList);
        
        // 4. 生成工程文件
        ByteArrayOutputStream outputStream = new ByteArrayOutputStream();
        try (ZipOutputStream zip = new ZipOutputStream(outputStream)) {
            
            // 4.1 生成项目级文件 (父 POM 等)
            ProjGenerateContext projContext = new ProjGenerateContext();
            projContext.putProp(CONTEXT_META_KEY, ProjectMeta.class);
            projContext.putProp(CONTEXT_META_PROJECT_KEY, projectMeta);
            generateCode(zip, projContext);
            
            // 4.2 生成模块级文件
            if (CollUtil.isNotEmpty(moduleMetaList)) {
                for (ModuleMeta moduleMeta : moduleMetaList) {
                    // 生成模块 POM 和子模块
                    ProjGenerateContext moduleContext = new ProjGenerateContext();
                    moduleContext.putProp(CONTEXT_META_KEY, ProjectMeta.class);
                    moduleContext.putProp(CONTEXT_META_PROJECT_KEY, projectMeta);
                    moduleContext.putProp(CONTEXT_META_MODULE_KEY, moduleMeta);
                    generateCode(zip, moduleContext);
                    
                    // 生成子模块文件
                    if (!isWebModule(moduleMeta)) {
                        for (SubModuleMeta subModule : moduleMeta.getSubModules()) {
                            ProjGenerateContext subContext = new ProjGenerateContext();
                            subContext.putProp(CONTEXT_META_KEY, ProjectMeta.class);
                            subContext.putProp(CONTEXT_META_PROJECT_KEY, projectMeta);
                            subContext.putProp(CONTEXT_META_MODULE_KEY, moduleMeta);
                            subContext.putProp(CONTEXT_META_SUB_MODULE_KEY, subModule);
                            generateCode(zip, subContext);
                        }
                    }
                }
            }
        }
        
        return outputStream.toByteArray();
    }
    
    private void generateCode(ZipOutputStream zip, ProjGenerateContext context) {
        List<SourceCodeFileMeta> files = projGenerateManager.generate(context);
        
        for (SourceCodeFileMeta file : files) {
            zip.putNextEntry(new ZipEntry(file.getPath() + "/" + file.getFileName()));
            IOUtils.write(file.getContent(), zip, StandardCharsets.UTF_8);
            zip.closeEntry();
        }
    }
}
```

### 生成顺序

1. **项目级文件**: 父 POM、版本脚本
2. **模块级文件**: 子工程 POM
3. **子模块级文件**: API/DOMAIN/APP/DUBBO 的 POM
4. **配置文件**: application.yml、logback.xml 等
5. **脚本文件**: start.sh、stop.sh 等
6. **Java 源代码**: Application 启动类

## 子模块类型枚举

### SubModuleTypeEnums

```java
public enum SubModuleTypeEnums {
    API("api", "编程接口", false),          // API 层
    APP("app", "应用接口层", true),         // 应用层
    DOMAIN("domain", "领域层", true),       // 领域层
    MAGAPP("magapp", "管理接口层", true),   // 管理层
    DUBBO("dubbo", "编程接口 dubbo 实现", false), // Dubbo 层
    ;
    
    private String name;            // 子模块名称
    private String description;     // 子模块描述
    private Boolean baseSubModule;  // 是否基础子模块
    
    // Getters...
    
    /**
     * 根据模块元数据生成子模块列表
     */
    public static List<SubModuleMeta> getSubModuleBeans(ModuleMeta moduleMeta) {
        List<SubModuleMeta> result = new ArrayList<>();
        for (SubModuleTypeEnums type : values()) {
            SubModuleMeta subModule = new SubModuleMeta(moduleMeta);
            subModule.setName(moduleMeta.getModuleName() + "-" + type.getName());
            subModule.setDescription(moduleMeta.getDescription() + "-" + type.getDescription());
            result.add(subModule);
        }
        return result;
    }
}
```

### 子模块依赖关系

```
order-module/
├── order-api/           # 无内部依赖
├── order-domain/        # 依赖 order-api
├── order-app/           # 依赖 order-api + order-domain
└── order-dubbo/         # 依赖 order-api + order-domain
```

**POM 中的依赖配置:**
```xml
<!-- order-domain/pom.xml -->
<dependencies>
    <dependency>
        <groupId>com.ucbigdata.wisdomdata</groupId>
        <artifactId>order-api</artifactId>
        <version>${project.version}</version>
    </dependency>
</dependencies>
```

## 配置文件生成

### application.yml 模板

```velocity
spring:
  application:
    name: ${module.moduleName}
  
  datasource:
    driver-class-name: com.mysql.cj.jdbc.Driver
    url: jdbc:mysql://${db.host}:${db.port}/${db.name}?useUnicode=true&characterEncoding=utf8
    username: ${db.username}
    password: ${db.password}

server:
  port: 8080
  servlet:
    context-path: /${module.moduleName}

logging:
  config: classpath:logback-spring.xml
```

### logback-spring.xml 模板

```xml
<configuration>
    <include resource="org/springframework/boot/logging/logback/defaults.xml"/>
    
    <appender name="CONSOLE" class="ch.qos.logback.core.ConsoleAppender">
        <encoder>
            <pattern>%d{yyyy-MM-dd HH:mm:ss} [%thread] %-5level %logger{36} - %msg%n</pattern>
        </encoder>
    </appender>
    
    <appender name="FILE" class="ch.qos.logback.core.rolling.RollingFileAppender">
        <file>logs/${module.moduleName}.log</file>
        <rollingPolicy class="ch.qos.logback.core.rolling.TimeBasedRollingPolicy">
            <fileNamePattern>logs/${module.moduleName}.%d{yyyy-MM-dd}.log</fileNamePattern>
            <maxHistory>30</maxHistory>
        </rollingPolicy>
        <encoder>
            <pattern>%d{yyyy-MM-dd HH:mm:ss} [%thread] %-5level %logger{36} - %msg%n</pattern>
        </encoder>
    </appender>
    
    <root level="INFO">
        <appender-ref ref="CONSOLE"/>
        <appender-ref ref="FILE"/>
    </root>
</configuration>
```

## 部署脚本

### start.sh 模板

```bash
#!/bin/bash

APP_NAME=${module.moduleName}
APP_PORT=8080

echo "Starting $APP_NAME..."

# 检查是否已经运行
PID=$(ps -ef | grep $APP_NAME | grep -v grep | awk '{print $2}')
if [ -n "$PID" ]; then
    echo "$APP_NAME is already running (PID: $PID)"
    exit 1
fi

# 启动应用
nohup java -jar -Dserver.port=$APP_PORT \
    target/${module.moduleName}.jar \
    > logs/startup.log 2>&1 &

echo "$APP_NAME started successfully"
```

### healthcheck.sh 模板

```bash
#!/bin/bash

APP_HOST=localhost
APP_PORT=8080
APP_PATH=/actuator/health

URL="http://${APP_HOST}:${APP_PORT}${APP_PATH}"

response=$(curl -s -o /dev/null -w "%{http_code}" $URL)

if [ "$response" == "200" ]; then
    echo "Health check passed"
    exit 0
else
    echo "Health check failed (HTTP $response)"
    exit 1
fi
```

## 最佳实践

### 1. 模板设计原则

- **单一职责**: 每个模板只负责生成一种类型的文件
- **参数清晰**: 模板变量命名要语义化
- **易于扩展**: 使用条件判断支持不同场景
- **可测试性**: 模板可以独立测试

### 2. 代码组织

**按功能分组:**
```java
// 项目级生成器
providers.add(new ProjPomGenerateProvider());
providers.add(new ProjVertionBatGenerateProvider());

// 模块级生成器
providers.add(new ModulePomGenerateProvider());
providers.add(new SubModuleApiPomGenerateProvider());
providers.add(new SubModuleDomainPomGenerateProvider());
providers.add(new SubModuleAppPomGenerateProvider());
providers.add(new SubModuleDubboPomGenerateProvider());

// Web 配置生成器
providers.add(new WebModulePomGenerateProvider());
providers.add(new WebApplicationYmlConfGenerateProvider());
providers.add(new WebLogbackConfGenerateProvider());

// Web 脚本生成器
providers.add(new WebStartShConfGenerateProvider());
providers.add(new WebStopShConfGenerateProvider());
providers.add(new WebHealthCheckConfGenerateProvider());
```

### 3. 错误处理

```java
@Override
public SourceCodeFileMeta generate(ProjGenerateContext context) {
    try {
        // 准备参数
        Map<String, Object> params = getTemplateParams(context);
        
        // 渲染模板
        String content = renderTemplate(getTemplateName(), params);
        
        // 构建元数据
        SourceCodeFileMeta meta = new SourceCodeFileMeta();
        meta.setFileName(getFileName(context));
        meta.setPath(getFilePath(context));
        meta.setContent(content);
        
        return meta;
    } catch (Exception e) {
        log.error("生成文件失败：fileName={}", getFileName(context), e);
        throw new RuntimeException("生成文件失败", e);
    }
}
```

### 4. 单元测试

```java
@SpringBootTest
class ProjectGeneratorServiceImplTest {
    
    @Autowired
    private ProjectGeneratorService projectGeneratorService;
    
    @Test
    void testGeneratorProject() {
        // 准备参数
        ProjectGenParamBean paramBean = new ProjectGenParamBean();
        paramBean.setProjectName("test-project");
        paramBean.setProjectVersion("1.0.0-SNAPSHOT");
        paramBean.setTemplateVersion("v5.0.0");
        
        // 执行生成
        byte[] zipData = projectGeneratorService.generatorProject(paramBean);
        
        // 验证结果
        assertNotNull(zipData);
        assertTrue(zipData.length > 0);
        
        // 解压验证
        try (ZipInputStream zip = new ZipInputStream(new ByteArrayInputStream(zipData))) {
            int fileCount = 0;
            ZipEntry entry;
            while ((entry = zip.getNextEntry()) != null) {
                fileCount++;
                System.out.println("Generated: " + entry.getName());
            }
            assertTrue(fileCount > 10);  // 至少生成 10 个文件
        }
    }
}
```

## 调试技巧

### 1. 启用详细日志

```properties
# application.properties
logging.level.com.ucbigdata.wisdomdata.fin.services.projgen=DEBUG
logging.level.org.apache.velocity=INFO
```

### 2. 查看生成的参数

```java
@Override
Map<String, Object> getTemplateParams(ProjGenerateContext context) {
    Map<String, Object> params = new HashMap<>();
    // ... 设置参数
    
    log.debug("Template params: {}", params);
    return params;
}
```

### 3. 保存生成的文件

```java
private void generateCode(ZipOutputStream zip, ProjGenerateContext context) {
    List<SourceCodeFileMeta> files = projGenerateManager.generate(context);
    
    for (SourceCodeFileMeta file : files) {
        // 保存到临时目录
        File tempFile = new File("/tmp/generated/" + file.getPath() + "/" + file.getFileName());
        tempFile.getParentFile().mkdirs();
        Files.write(tempFile.toPath(), file.getContent().getBytes(StandardCharsets.UTF_8));
        
        // 添加到 ZIP
        zip.putNextEntry(new ZipEntry(file.getPath() + "/" + file.getFileName()));
        IOUtils.write(file.getContent(), zip, StandardCharsets.UTF_8);
    }
}
```

## 性能优化

### 1. 模板缓存

```java
@Component
public class TemplateCache {
    
    private Map<String, String> templateCache = new ConcurrentHashMap<>();
    
    public String getTemplate(String templateName) {
        return templateCache.computeIfAbsent(templateName, key -> {
            return loadTemplateFromClasspath(key);
        });
    }
}
```

### 2. 并行生成

```java
public List<SourceCodeFileMeta> generate(ProjGenerateContext context) {
    List<SourceCodeFileMeta> result = Collections.synchronizedList(new ArrayList<>());
    
    providers.parallelStream().forEach(provider -> {
        if (provider.supports(context)) {
            SourceCodeFileMeta file = provider.generate(context);
            result.add(file);
        }
    });
    
    return result;
}
```

## 版本兼容性

### 模板版本管理

```
proj-template/
├── v5.0.0/           # 框架版本 5.0.0
├── v5.1.0/           # 框架版本 5.1.0
└── v6.0.0-sb3/       # Spring Boot 3 版本
```

### 版本参数传递

```java
Map<String, String> artifactsVersion = new HashMap<>();
artifactsVersion.put("templateVersion", "v5.0.0");
artifactsVersion.put("projectVersion", "1.0.0-SNAPSHOT");
artifactsVersion.put("frameworkVersion", "5.0.0");
artifactsVersion.put("casVersion", "5.0.0");

projectMeta.setArtifactsVersion(artifactsVersion);
```

## 参考资料

- **Velocity 用户指南**: https://velocity.apache.org/engine/2.3/user-guide.html
- **Maven POM 参考**: https://maven.apache.org/guides/introduction/introduction-to-the-pom.html
- **Spring Boot 配置**: https://docs.spring.io/spring-boot/docs/current/reference/htmlsingle/
