# 功能模块代码生成 - 参考文档

## 代码生成架构

### Provider 模式（参考 code-generator，独立实现）

代码生成采用 **Provider 模式**，每种代码类型由独立的 Provider 负责：

```
VelocityCodeGenerateManager
├── EntityCodeGenerateProvider        → Entity.java
├── BeanCodeGenerateProvider          → Bean.java
├── MapperCodeGenerateProvider        → Mapper.java（普通表）
├── MapperAclAndLinkCodeGenerateProvider → Mapper.java（ACL/LINK表）
├── MapperXmlCodeGenerateProvider     → Mapper.xml
├── ServiceGenerateProvider           → Service.java
├── ServiceImplGenerateProvider       → ServiceImpl.java
├── AppControllerGenerateProvider     → Controller.java（App层）
├── AppReqDtoGenerateProvider         → Req.java（App层）
├── AppRspDtoGenerateProvider         → Rsp.java（App层）
├── MagControllerGenerateProvider     → MagController.java
├── MagReqDtoGenerateProvider         → Req.java（Mag层）
└── MagRspDtoGenerateProvider         → Rsp.java（Mag层）
```

### Spring Boot 3.x 版本（VelocityCodeGenerateSb3Manager）

使用 `providersb3` 目录下的 Provider，模板后缀为 `.sb3.vm`：
- 使用 `jakarta.validation.constraints.*` 替代 `javax.validation.constraints.*`
- 使用 `io.swagger.v3.oas.annotations.*` 替代 `io.swagger.annotations.*`

### Provider 核心方法

```java
public interface CodeGenerateProvider {
    // 判断是否支持当前上下文
    boolean supports(CodeGenerateContext context);
    
    // 生成代码元数据
    CodeMeta generate(CodeGenerateContext context);
}

public abstract class AbsVelocityCodeGenerateProvider {
    // 获取模板名称
    abstract String getTemplateName();
    
    // 获取模板参数
    abstract Map<String, Object> getTemplateParams(ModuleMeta moduleMeta, TableMeta tableMeta);
    
    // 获取文件名
    abstract String getFileName(ModuleMeta moduleMeta, TableMeta tableMeta);
    
    // 获取文件路径
    abstract String getFilePath(ModuleMeta moduleMeta, TableMeta tableMeta);
    
    // 获取子模块名称
    abstract String getSubModuleName();
}
```

### 子模块名称常量

```java
SUB_MODULE_TYPE_FIX_DOMAIN = "-domain"   // Domain 层
SUB_MODULE_TYPE_FIX_APP = "-app"         // App 层
SUB_MODULE_TYPE_FIX_SYSMAG = "-magapp"   // Mag 层
```

## 表类型映射详解

### String 主键类型映射 (TableMappingEnums)

| 表类型 | 继承基类 | 对应 Bean | 对应 Mapper | 对应 Service | 匹配字段 |
|--------|---------|----------|------------|-------------|---------|
| INTERFACE | Entity | Dto | EntityMapper | EntityMapperService | id |
| BASE | BaseEntity | BaseDto | EntityMapper | EntityMapperService | id, create_time, update_time |
| COMMON | CommonEntity | CommonDto | EntityMapper | EntityMapperService | id, create_time, update_time, creator, updator |
| COMMON_DETAIL | CommonDetailEntity | CommonDetailDto | EntityMapper | EntityMapperService | id, create_time, update_time, creator, updator, creator_name, updator_name |
| TREE | TreeEntity | TreeDto | TreeMapper | TreeService | id, parent_id |
| BASE_TREE | TreeBaseEntity | TreeBaseDto | TreeMapper | TreeService | id, parent_id, create_time, update_time |
| COMMON_TREE | TreeCommonEntity | TreeCommonDto | TreeMapper | TreeService | id, parent_id, create_time, update_time, creator, updator |
| LINK | LinkEntity | Dto | LinkEntityMapper | LinkEntityComnService | id, from_id, to_id, create_time, update_time |
| ACL | AbstractAclEntity | AclDto | AclMapper | AclService | id, principal_id, resource_id, create_time, update_time |

### Long 主键类型映射 (TableMappingLongKeyEnums)

| 表类型 | 继承基类 | 对应 Bean | 对应 Mapper | 对应 Service |
|--------|---------|----------|------------|-------------|
| INTERFACE | Entity (lang包) | Dto | EntityMapper | EntityMapperService |
| BASE | BaseEntity (lang包) | BaseDto | EntityMapper | EntityMapperService |
| COMMON | CommonEntity (lang包) | CommonDto | EntityMapper | EntityMapperService |
| COMMON_DETAIL | CommonDetailEntity (lang包) | CommonDetailDto | EntityMapper | EntityMapperService |
| TREE | TreeEntity | TreeDto | TreeMapper | TreeService |
| BASE_TREE | TreeBaseEntity (lang包) | TreeBaseDto | TreeMapper | TreeService |
| COMMON_TREE | TreeCommonEntity (lang包) | TreeCommonDto | TreeMapper | TreeService |
| LINK | LinkEntity (lang包) | Dto | LinkEntityMapper | LinkEntityComnService |
| ACL | AbstractAclEntity (lang包) | AclDto | AclMapper | AclService |

**区别说明：**
- Long 类型使用 `com.ucbigdata.wisdomdata.api.entity.lang` 包下的实体类
- String 类型使用 `com.ucbigdata.wisdomdata.api.entity` 包下的实体类

## 数据库类型完整映射

### MySQL 类型映射

| MySQL 类型 | Java 类型 | 需导入包 | 备注 |
|-----------|----------|---------|------|
| TINYINT | Integer | - | 微整型 |
| SMALLINT | Integer | - | 小整型 |
| MEDIUMINT | Integer | - | 中整型 |
| INT, INTEGER | Integer | - | 整型 |
| BIGINT | Long | - | 大整型 |
| FLOAT | Float | - | 单精度浮点 |
| DOUBLE | Double | - | 双精度浮点 |
| DECIMAL | BigDecimal | java.math.BigDecimal | 精确数值 |
| BIT | Boolean | - | 位类型 |
| CHAR | String | - | 定长字符 |
| VARCHAR | String | - | 变长字符 |
| TINYTEXT | String | - | 小文本 |
| TEXT | String | - | 文本 |
| MEDIUMTEXT | String | - | 中文本 |
| LONGTEXT | String | - | 长文本 |
| DATE | Date | java.util.Date | 日期 |
| DATETIME | Date | java.util.Date | 日期时间 |
| TIMESTAMP | Date | java.util.Date | 时间戳 |

### 国产数据库兼容

| 数据库 | 特殊类型 | Java 类型 |
|-------|---------|----------|
| 人大金仓 (Kingbase8) | VARCHAR2, NUMBER | 同 Oracle |
| 达梦 (DM) | VARCHAR2, NUMBER, CLOB | 同 Oracle |
| PostgreSQL | SERIAL, BIGSERIAL | Integer, Long |

## 名称转换工具类

```java
/**
 * 数据库命名到Java命名的转换工具
 */
public abstract class DbToJavaNameUtils {

    /**
     * 列名转换成Java属性名（首字母大写）
     * 例: category_name → CategoryName
     */
    public static String columnToJavaName(String columnName) {
        return WordUtils.capitalizeFully(columnName, new char[] { '_' }).replace("_", "");
    }

    /**
     * 列名转换成Java属性名（首字母小写）
     * 例: category_name → categoryName
     */
    public static String columnToJavaPropName(String columnName) {
        return StringUtils.uncapitalize(
            WordUtils.capitalizeFully(columnName, new char[] { '_' }).replace("_", "")
        );
    }

    /**
     * 表名转换成Java类名（去掉前缀）
     * 例: t_indicator_category (前缀 t_) → IndicatorCategory
     */
    public static String tableToJava(String tableName, String[] tablePrefixs) {
        if (tablePrefixs != null && tablePrefixs.length > 0) {
            for (String tablePrefix : tablePrefixs) {
                if (StringUtils.isNotBlank(tablePrefix) && tableName.indexOf(tablePrefix) == 0) {
                    tableName = tableName.substring(tablePrefix.length());
                    break;
                }
            }
        }
        return columnToJavaName(tableName);
    }

    /**
     * 表名转换成Java实例名（首字母小写）
     * 例: t_indicator_category → indicatorCategory
     */
    public static String tableToJavaname(String tableName, String[] tablePrefixs) {
        // 先去掉前缀，再转小写驼峰
        return StringUtils.uncapitalize(tableToJava(tableName, tablePrefixs));
    }
}
```

## 包路径结构详解

### 完整包路径组成

```
{basePackage}.services.{moduleName}.{subModulePackage}
```

**示例：**
```
com.ucbigdata.wisdomdata.indicator.services.category.domain.entity
├── com.ucbigdata.wisdomdata.indicator  → 项目基础包
├── services                             → 固定层级
├── category                             → 模块名
└── domain.entity                        → 子模块包
```

### 各层包路径

| 层级 | 包路径 | 示例 |
|-----|--------|------|
| **Domain-Entity** | `domain.entity` | `com.xxx.services.module.domain.entity` |
| **Domain-Bean** | `domain.beans` | `com.xxx.services.module.domain.beans` |
| **Domain-Mapper** | `domain.mapper` | `com.xxx.services.module.domain.mapper` |
| **Domain-Service** | `domain.service` | `com.xxx.services.module.domain.service` |
| **App-Controller** | `app.controller` | `com.xxx.services.module.app.controller` |
| **App-DTO** | `app.dto` | `com.xxx.services.module.app.dto` |
| **Mag-Controller** | `mag.controller` | `com.xxx.services.module.mag.controller` |
| **Mag-DTO** | `mag.dto` | `com.xxx.services.module.mag.dto` |
| **Dubbo-Service** | `dubbo.service` | `com.xxx.services.module.dubbo.service` |
| **API-DTO** | `api.dto` | `com.xxx.services.module.api.dto` |

## 文件路径生成规则

### Java 文件路径

```
{workspace}/{project}/{module}/{module}-{subModule}/src/main/java/{packagePath}/{fileName}.java
```

**转换示例：**
```
项目: indicator-system
模块: category-module
子模块: domain
包: com.ucbigdata.wisdomdata.indicator.category.domain.entity
文件: IndicatorCategory.java

结果: indicator-system/category-module/category-module-domain/src/main/java/com/ucbigdata/wisdomdata/indicator/category/domain/entity/IndicatorCategory.java
```

### 资源文件路径

```
{workspace}/{project}/{module}/{module}-{subModule}/src/main/resources/{resourcePath}/{fileName}
```

**Mapper.xml 示例：**
```
结果: indicator-system/category-module/category-module-domain/src/main/resources/mapper/IndicatorCategoryMapper.xml
```

## 字段属性元数据结构

```java
/**
 * Java属性元数据
 */
@Data
public class JavaPropMeta {
    
    /** 属性名称（小写驼峰） */
    private String name;
    
    /** 注释信息 */
    private String comments;
    
    /** 类型名称 */
    private String type;
    
    /** 属性上的注解集合 */
    private Set<String> annotations;
    
    /** 默认值（用于Swagger example） */
    private String defaultValue;
    
    /** 是否为必输项 */
    private boolean required;
    
    public void addAnnotation(String annotation) {
        if(annotations == null) {
            annotations = new HashSet<String>();
        }
        annotations.add(annotation);
    }
}
```

## 表元数据结构

```java
/**
 * 表元数据
 */
@Data
public class TableMeta {
    
    /** 表的名称 */
    private String name;
    
    /** 表的备注 */
    private String comments;
    
    /** 表的主键 */
    private TableColumnMeta pk;
    
    /** 表的列名(不包含主键) */
    private List<TableColumnMeta> columns;
}

/**
 * 表列元数据
 */
@Data
public class TableColumnMeta {
    
    /** 列名 */
    private String name;
    
    /** 备注 */
    private String comments;
    
    /** 数据类型 */
    private String dataType;
    
    /** 数据类型扩展 */
    private String dataTypeExtra;
    
    /** 是否为主键 */
    private boolean pk;
    
    /** 是否为空 */
    private boolean nullable;
}
```

## 主键类型识别策略

### 1. 从项目代码分析

**检查位置：**
1. 现有 Entity 类的主键字段
2. `@TableId` 注解的 type 属性
3. 继承基类的主键类型

**示例代码分析：**
```java
// String 类型主键示例
@Data
@TableName("t_user")
public class User extends CommonEntity {
    // CommonEntity 中 id 为 String
}

// Long 类型主键示例  
@Data
@TableName("t_order")
public class Order extends CommonEntity {  // lang包
    // lang包的 CommonEntity 中 id 为 Long
}
```

### 2. 从上下文提取

**描述中的关键信息：**
- "UUID主键" → String
- "32位字符串主键" → String
- "自增ID" → Long
- "雪花ID" → Long

### 3. 默认策略

如果无法识别，默认使用 **String** 类型（更通用）。

## Spring Boot 版本识别

### 从 POM 文件识别

```xml
<parent>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-parent</artifactId>
    <version>2.7.18</version>  <!-- 2.x 版本 -->
</parent>
```

或

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-dependencies</artifactId>
    <version>3.2.0</version>  <!-- 3.x 版本 -->
</dependency>
```

### 从现有代码识别

**检查 Controller 注解：**
```java
// Spring Boot 2.x
@Api(tags = "xxx")
@ApiOperation(value = "xxx")

// Spring Boot 3.x
@Tag(name = "xxx")
@Operation(summary = "xxx")
```

## 注意事项

### 1. 模板参数过滤

生成 Entity/Bean/Mapper 时，需要**过滤掉父类已有的字段**：

```java
// 过滤父类已有表字段
if(ArrayUtil.contains(tableMapping.getMatchColumns(), tblColMeta.getName())) {
    continue;
}
```

### 2. 字段注解生成

非空字段需要添加校验注解：

```java
if(!tblColMeta.isNullable()) {
    javaPropMeta.addAnnotation("@NotNull(message = \""+ tblColMeta.getComments()+"不能为空!\")");
    dynamicImports.add("javax.validation.constraints.NotNull");  // 2.x
    // 或 jakarta.validation.constraints.NotNull  // 3.x
}
```

### 3. 树形表特殊处理

如果表类型包含 `TREE`，Controller 需要生成额外的树操作接口：
- `getTree()` - 获取树形结构
- 继承的 Service 需要有 `getChildren()` 和 `buildTree()` 方法

### 4. 关联表 (LINK) 处理

LINK 类型表不生成普通的 CRUD 接口，而是生成关联关系维护接口。

### 5. ACL 权限表处理

ACL 类型表用于权限控制，生成特定的权限管理接口。

## 扩展配置

### 自定义表前缀

```yaml
table_prefix:
  - t_
  - tbl_
  - tb_
```

### 自定义字段过滤

```yaml
ignore_columns:
  - version
  - deleted
  - tenant_id
```

### 自定义导入包

```yaml
additional_imports:
  - com.ucbigdata.wisdomdata.api.annotation.*
  - com.ucbigdata.wisdomdata.mybatis.annotation.*
```