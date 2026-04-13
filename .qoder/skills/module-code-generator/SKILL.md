---
name: module-code-generator
description: 根据表结构信息在现有项目工程中生成完整的业务功能代码（Entity/Bean/Mapper/Service/Controller等）。使用场景：用户描述表结构需要生成对应代码、在已有项目中添加新功能模块、根据数据库表生成 CRUD 接口。
---

# 功能模块代码生成技能

## 技能概述

本技能用于在**现有项目工程**中生成完整的业务功能代码，支持：
- **智能表类型识别**：根据字段自动推断继承基类
- **完整代码生成**：Entity/Bean/Mapper/Mapper.xml/Service/ServiceImpl/Controller/DTO
- **技术分层对应**：domain/app/magapp/api/dubbo 各层代码
- **Spring Boot 版本适配**：2.x (javax) 与 3.x (jakarta) 自动切换
- **主键类型智能识别**：字符型 (String) 或数值型 (Long)
- **用户确认机制**：项目/模块/表信息确认后再生成

**关键特性：**
- ✅ **独立实现**：所有模板内置，不依赖 code-generator 项目
- ✅ **按需生成**：根据模块实际技术分层生成对应代码
- ✅ **命名规范**：符合项目既定的命名转换规则
- ✅ **五步确认**：系统→模块→功能→实体类型→汇总，依次确认
- ✅ **实体类型识别**：自动匹配 + 用户确认，支持 9 种实体类型
- ✅ **主键识别**：自动分析项目代码，无法识别时提示用户选择

## 使用流程

### 步骤 1：解析输入信息

从会话上下文及自然语言描述中提取：

```yaml
# 项目级信息
project_name: {项目名称（中文）}
project_name_en: {项目名称（英文）}
base_package: {项目基础包路径}

# 模块级信息  
module_name: {模块名称（中文）}
module_name_en: {模块名称（英文）}
module_base_package: {模块包路径}
table_prefix: {表前缀列表}

# 数据源类型
datasource_type: mysql | kingbase | dm | postgresql

# 表结构信息
table_name: {表名}
table_comment: {表注释}
columns: [{字段列表}]
```

**字段结构：**
```yaml
columns:
  - name: {字段名}
    comment: {字段注释}
    data_type: {数据库类型}
    length: {长度}
    scale: {精度}
    is_pk: {是否主键}
    nullable: {是否可空}
```

### 步骤 2：⭐ 项目/模块/功能确认（必需，分步确认）

**⚠️ 重要：必须分三步依次确认，不可跳过！**

#### 2.1 系统名称确认

**使用 `ask_user_question` 工具展示：**

```
📋 系统名称确认

从会话上下文解析到以下系统信息：

中文名称：{project_name}
英文名称：{project_name_en}

请确认系统名称是否正确？
[✓] 确认使用上述系统名称
[✎] 修改系统名称
```

**如果用户选择修改，提示输入：**
```
请输入系统信息：
- 中文名称：
- 英文名称：
```

#### 2.2 模块名称确认

**系统确认后，展示模块信息：**

```
📋 模块名称确认

从会话上下文解析到以下模块信息：

所属系统：{project_name} ({project_name_en})
模块中文名称：{module_name}
模块英文名称：{module_name_en}
模块包路径：{module_base_package}

请确认模块名称是否正确？
[✓] 确认使用上述模块名称
[✎] 修改模块名称
```

**如果用户选择修改，提示输入：**
```
请输入模块信息：
- 中文名称：
- 英文名称：
```

#### 2.3 功能名称确认

**模块确认后，展示功能（表）信息：**

```
📋 功能名称确认

从会话上下文解析到以下功能信息：

所属系统：{project_name} ({project_name_en})
所属模块：{module_name} ({module_name_en})

表名：{table_name}
表注释：{table_comment}

生成的类名：{ClassName}  （由表名转换）
生成的实例名：{classname}  （由表名转换）

字段数量：{columns.length}

请确认功能名称是否正确？
[✓] 确认使用上述功能名称
[✎] 修改功能名称
```

**如果用户选择修改，提示输入：**
```
请输入功能信息：
- 表名：
- 表注释：
- 生成的类名（可自定义）：
```

#### 2.4 实体类型确认

**功能确认后，展示实体类型识别结果：**

**⚠️ 实体类型匹配规则（内置，独立运行）：**

| 实体类型 | 继承基类 | 匹配字段（必须全部包含） | 权重 |
|---------|---------|------------------------|------|
| COMMON_DETAIL | CommonDetailEntity | id, create_time, update_time, creator, updator, creator_name, updator_name | 7 |
| COMMON_TREE | TreeCommonEntity | id, parent_id, create_time, update_time, creator, updator | 6 |
| ACL | AbstractAclEntity | id, principal_id, resource_id, create_time, update_time | 5 |
| COMMON | CommonEntity | id, create_time, update_time, creator, updator | 5 |
| BASE_TREE | TreeBaseEntity | id, parent_id, create_time, update_time | 4 |
| LINK | LinkEntity | id, from_id, to_id, create_time, update_time | 5 |
| TREE | TreeEntity | id, parent_id | 2 |
| BASE | BaseEntity | id, create_time, update_time | 3 |
| INTERFACE | Entity | id | 1 |

**匹配算法：**
1. 检查表的字段列表
2. 按权重从高到低匹配
3. 选择权重最高且字段完全匹配的类型
4. 无匹配时默认返回 INTERFACE

**使用 `ask_user_question` 工具展示：**

```
📋 实体类型确认

根据表字段自动识别实体类型：

表名：{table_name}
表字段：{列出所有字段名}

自动匹配结果：
- 实体类型：{matched_type}
- 继承基类：{base_class}
- 匹配原因：包含字段 {matched_fields}

可选实体类型：
1. INTERFACE（仅 id 字段）
2. BASE（id + 时间字段）
3. COMMON（BASE + 操作人字段）
4. COMMON_DETAIL（COMMON + 操作人姓名字段）
5. TREE（id + parent_id）
6. BASE_TREE（TREE + 时间字段）
7. COMMON_TREE（BASE_TREE + 操作人字段）
8. LINK（关联表，from_id/to_id）
9. ACL（权限表，principal_id/resource_id）

请确认实体类型：
[✓] 确认使用自动匹配的类型：{matched_type}
[✎] 手动选择其他实体类型
```

**如果用户选择手动选择，展示选项：**
```
请选择实体类型：
[1] INTERFACE - 最简实体，仅包含 id
[2] BASE - 基础实体，包含 id、create_time、update_time
[3] COMMON - 通用实体，包含操作人信息
[4] COMMON_DETAIL - 详细实体，包含操作人姓名
[5] TREE - 树形实体，仅 id、parent_id
[6] BASE_TREE - 基础树形，含时间字段
[7] COMMON_TREE - 通用树形，含操作人字段
[8] LINK - 关联关系表
[9] ACL - 权限控制表
```

**实体类型对代码生成的影响：**
- 决定 Entity 类继承的基类
- 决定 Bean 类继承的基类
- 决定 Mapper 接口继承的接口
- 决定 Service 接口继承的接口
- 过滤父类已有字段，不在子类中重复生成

#### 2.5 最终信息汇总确认

**四步确认完成后，展示汇总信息：**

```
📋 功能代码生成信息汇总

✅ 系统信息：
   - 中文名称：{project_name}
   - 英文名称：{project_name_en}
   - 基础包路径：{base_package}

✅ 模块信息：
   - 中文名称：{module_name}
   - 英文名称：{module_name_en}
   - 模块包路径：{module_base_package}

✅ 功能信息：
   - 表名：{table_name}
   - 表注释：{table_comment}
   - 生成类名：{ClassName}
   - 生成实例名：{classname}
   - 字段数量：{columns.length}

✅ 实体类型：
   - 类型名称：{entity_type}
   - 继承基类：{base_class}
   - Bean 基类：{bean_class}
   - Mapper 接口：{mapper_class}
   - Service 接口：{service_class}

技术模块识别：
- domain 层：✅（必须生成）
- app 层：✅（必须生成）
- magapp 层：✅（如果模块存在）
- api 层：{根据模块结构判断}
- dubbo 层：{根据模块结构判断}

是否开始生成代码？
[✓] 开始生成
[✗] 取消
```

**⚠️ 必须等待用户点击「开始生成」后才能继续执行！**

### 步骤 3：⭐ 主键类型识别与确认

**识别逻辑：**

1. **从工作空间代码分析**：
   - 搜索现有 Entity 类的主键字段类型
   - 检查 `@TableId` 注解的类型配置
   - 分析继承基类的主键类型

2. **从会话上下文提取**：
   - 检查用户描述中是否明确主键类型
   - 分析表结构中主键字段的数据类型

3. **无法识别时提示确认**：

使用 `ask_user_question` 工具：

```
📦 主键类型确认

无法从项目代码或上下文中识别主键数据类型。

请选择主键类型：
[✓] String（字符型，如 UUID、32位字符串）
[✓] Long（数值型，如自增 ID）
```

**主键类型影响：**
- String 类型 → 使用 `TableMappingEnums`
- Long 类型 → 使用 `TableMappingLongKeyEnums`

### 步骤 4：数据库类型到 Java 类型映射

| 数据库类型 | Java 类型 | 需导入包 |
|-----------|----------|---------|
| tinyint, smallint, mediumint, int, integer | Integer | - |
| bigint | Long | - |
| float | Float | - |
| double | Double | - |
| decimal | BigDecimal | java.math.BigDecimal |
| bit | Boolean | - |
| char, varchar, tinytext, text, mediumtext, longtext | String | - |
| date, datetime, timestamp | Date | java.util.Date |

### 步骤 5：名称转换规则

```java
// 表名转类名（去掉前缀，首字母大写驼峰）
t_indicator_category → IndicatorCategory
tbl_user_info → UserInfo

// 列名转属性名（首字母小写驼峰）
category_name → categoryName
create_time → createTime
is_active → isActive

// 类名转实例名（首字母小写）
IndicatorCategory → indicatorCategory
```

### 步骤 6：判断技术分层并生成代码

**检查模块结构：**
```
{module_name}/
├── {module_name}-domain/  → domain 层代码（必须生成）
├── {module_name}-app/     → app 层代码（必须生成）
├── {module_name}-magapp/  → magapp 层代码（如果存在）
├── {module_name}-api/     → api 层代码（如果存在）
└── {module_name}-dubbo/   → dubbo 层代码（如果存在）
```

**按需生成：**
- ✅ **domain 层**：所有模块必须生成
- ✅ **app 层**：所有模块必须生成
- ⚠️ **magapp 层**：检查目录是否存在，存在则生成
- ⚠️ **api 层**：检查目录是否存在，存在则生成
- ⚠️ **dubbo 层**：检查目录是否存在，存在则生成

### 步骤 7：生成代码文件

## 代码生成清单

**⚠️ 代码生成架构说明（参考 code-generator，独立实现）：**

代码生成采用 **Provider 模式**，每种代码类型由一个独立的 Provider 负责：
- 每个 Provider 决定：模板名称、模板参数、文件名、文件路径
- 通过 `supports()` 方法判断是否需要生成该类型代码
- ACL/LINK 类型使用特殊的 Mapper 模板

### Domain 层代码（必须生成）

| 代码类型 | 包路径 | 文件命名 | 模板文件 | 特殊处理 |
|---------|--------|---------|---------|---------|
| Entity.java | `domain.entity` | `{ClassName}.java` | `Entity.java.vm` / `Entity.sb3.vm` | 过滤父类字段 |
| Bean.java | `domain.beans` | `{ClassName}Bean.java` | `Bean.java.vm` / `Bean.sb3.vm` | 过滤父类字段 |
| Mapper.java | `domain.mapper` | `{ClassName}Mapper.java` | `Mapper.java.vm` | ACL/LINK 用 `MapperAclAndLink.java.vm` |
| **Mapper.xml** | `mapper` (resources) | `{ClassName}Mapper.xml` | `Mapper.xml.vm` | **⚠️ 强制生成** |
| Service.java | `domain.service` | `{ClassName}Service.java` | `Service.java.vm` | - |
| ServiceImpl.java | `domain.service` | `{ClassName}ServiceImpl.java` | `ServiceImpl.java.vm` | - |

**Mapper.java 生成规则：**
- **普通表**：使用 `Mapper.java.vm`，包含 `findXxxs()` 分页查询方法
- **ACL/LINK 表**：使用 `MapperAclAndLink.java.vm`，不包含分页查询方法

**Mapper.xml 路径：**
```
{module}-domain/src/main/resources/mapper/{ClassName}Mapper.xml
```

### App 层代码（必须生成）

| 代码类型 | 包路径 | 文件命名 | 模板文件 |
|---------|--------|---------|---------|
| Controller.java | `app.controller` | `{ClassName}Controller.java` | `AppController.java.vm` / `AppController.sb3.vm` |
| ReqDto.java | `app.dto` | `{ClassName}Req.java` | `ReqDto.java.vm` |
| RspDto.java | `app.dto` | `{ClassName}Rsp.java` | `RspDto.java.vm` |

**App Controller 方法：**
- `createXxx()` - 新增
- `updateXxx()` - 更新
- `getXxxById()` - 根据ID获取
- `deleteXxxById()` - 根据ID删除
- `findXxxPage()` - 分页查询
- `getXxxTree()` - 获取树形结构（仅 TREE 类型）

### Magapp 层代码（如果存在）

| 代码类型 | 包路径 | 文件命名 | 模板文件 |
|---------|--------|---------|---------|
| MagController.java | `mag.controller` | `{ClassName}MagController.java` | `MagController.java.vm` / `MagController.sb3.vm` |
| ReqDto.java | `mag.dto` | `{ClassName}Req.java` | `ReqDto.java.vm` |
| RspDto.java | `mag.dto` | `{ClassName}Rsp.java` | `RspDto.java.vm` |

**Mag Controller 特点：**
- 请求路径前缀：`/mag/{tableName}`
- 方法与 App Controller 相同，用于管理端接口

### Dubbo 层代码（如果存在）

| 代码类型 | 包路径 | 文件命名 |
|---------|--------|---------|
| DubboServiceImpl.java | `dubbo.service` | `{ClassName}DubboServiceImpl.java` |

### API 层代码（如果存在）

| 代码类型 | 包路径 | 文件命名 |
|---------|--------|---------|
| DTO.java | `api.dto` | `{ClassName}DTO.java` |

## 文件路径规则

**完整路径格式：**
```
{workspace}/{project_name}/{module_name}/{module_name}-{sub_module}/src/main/java/{package_path}/{file_name}.java
```

**包路径转换：**
```
com.ucbigdata.wisdomdata.indicator.category.domain.entity
→ com/ucbigdata/wisdomdata/indicator/category/domain/entity
```

**示例：**
```
indicator-system/category-module/category-module-domain/src/main/java/com/ucbigdata/wisdomdata/indicator/category/domain/entity/IndicatorCategory.java
```

## Spring Boot 版本适配

| 特性 | Spring Boot 2.x | Spring Boot 3.x |
|-----|----------------|----------------|
| 校验注解包 | `javax.validation.constraints.*` | `jakarta.validation.constraints.*` |
| Swagger 注解包 | `io.swagger.annotations.*` | `io.swagger.v3.oas.annotations.*` |
| Controller 类注解 | `@Api(tags = "xxx")` | `@Tag(name = "xxx")` |
| 方法注解 | `@ApiOperation(value = "xxx")` | `@Operation(summary = "xxx")` |

**识别方式：**
- 检查项目 POM 中 `spring-boot-dependencies.version`
- 检查现有代码使用的注解包

## 内置模板

### Entity.java 模板

```java
package ${basePackage}.services.${moduleName}.domain.entity;

#foreach ($import in $imports)
import ${import};
#end
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;
import lombok.EqualsAndHashCode;

/**
 * ${entityComment} 实体
 */
@Data
@EqualsAndHashCode(callSuper = false)
@TableName("${tableName}")
public class ${entityName} extends ${extendEntity} {
    private static final long serialVersionUID = 1L;

#foreach ($prop in $props)
    /** ${prop.comments} */
#foreach ($annotation in $prop.annotations)
    ${annotation}
#end
    private ${prop.type} ${prop.name};

#end
}
```

### Bean.java 模板

```java
package ${basePackage}.services.${moduleName}.domain.beans;

#foreach ($import in $imports)
import ${import};
#end
import io.swagger.annotations.ApiModel;
import io.swagger.annotations.ApiModelProperty;
import lombok.Getter;
import lombok.Setter;

@ApiModel("${classComment}通用对象")
@Getter
@Setter
public class ${className}Bean extends ${extendClass} {

#foreach ($prop in $props)
    @ApiModelProperty(value = "${prop.comments}", required = ${prop.required}, example = "${prop.defaultValue}")
    private ${prop.type} ${prop.name};

#end
}
```

### Mapper.java 模板

**普通表使用：**

```java
package ${basePackage}.services.${moduleName}.domain.mapper;

import ${basePackage}.services.${moduleName}.domain.entity.${className};
import ${basePackage}.services.${moduleName}.domain.beans.${className}Bean;
import org.apache.ibatis.annotations.Mapper;
import com.ucbigdata.wisdomdata.api.beans.PageReq;
import com.ucbigdata.wisdomdata.api.beans.PageResp;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import cn.hutool.core.util.StrUtil;
#foreach ($import in $imports)
import ${import};
#end

/**
 * ${classComment}Mapper 接口
 */
@Mapper
public interface ${className}Mapper extends ${extendClass}<${className}> {

    default PageResp<${className}> find${className}s(PageReq pageReq, ${className}Bean ${classname}Bean) {
        LambdaQueryWrapper<${className}> queryWrapper = new LambdaQueryWrapper<>(${className}.class);
#foreach ($prop in $props)
  #if ($prop.type == "String")
        queryWrapper.like(StrUtil.isNotEmpty(${classname}Bean.get${prop.name}()), ${className}::get${prop.name}, ${classname}Bean.get${prop.name}());
  #else
        queryWrapper.eq(${classname}Bean.get${prop.name}() != null, ${className}::get${prop.name}, ${classname}Bean.get${prop.name}());
  #end
#end
        return page(pageReq, queryWrapper);
    }
}
```

### MapperAclAndLink.java 模板

**ACL/LINK 表使用（不包含分页查询方法）：**

```java
package ${basePackage}.services.${moduleName}.domain.mapper;

import ${basePackage}.services.${moduleName}.domain.entity.${className};
import org.apache.ibatis.annotations.Mapper;
#foreach ($import in $imports)
import ${import};
#end

/**
 * ${classComment}Mapper 接口
 */
@Mapper
public interface ${className}Mapper extends ${extendClass}<${className}> {

}
```

**⚠️ 判断规则：**
- 实体类型为 `ACL` 或 `LINK` 时，使用 `MapperAclAndLink.java.vm`
- 其他实体类型使用 `Mapper.java.vm`

### Mapper.xml 模板

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE mapper PUBLIC "-//mybatis.org//DTD Mapper 3.0//EN" "http://mybatis.org/dtd/mybatis-3-mapper.dtd">

<mapper namespace="${basePackage}.services.${moduleName}.domain.mapper.${className}Mapper">

</mapper>
```

### Service.java 模板

```java
package ${basePackage}.services.${moduleName}.domain.service;

import ${basePackage}.services.${moduleName}.domain.entity.${className};
import ${basePackage}.services.${moduleName}.domain.beans.${className}Bean;
import com.ucbigdata.wisdomdata.api.beans.PageReq;
import com.ucbigdata.wisdomdata.api.beans.PageResp;
#foreach ($import in $imports)
import ${import};
#end

/**
 * ${classComment}服务接口
 */
public interface ${className}Service extends ${extendClass}<${className}> {

    /**
     * ${classComment}信息翻页查询
     * @param pageReq 翻页信息
     * @param ${classname}Bean 条件参数对象
     * @return ${classComment}翻页对象
     */
    PageResp<${className}> find${className}s(PageReq pageReq, ${className}Bean ${classname}Bean);

}
```

### ServiceImpl.java 模板

```java
package ${basePackage}.services.${moduleName}.domain.service;

import lombok.extern.slf4j.Slf4j;
import com.ucbigdata.wisdomdata.api.beans.PageReq;
import com.ucbigdata.wisdomdata.api.beans.PageResp;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import ${basePackage}.services.${moduleName}.domain.entity.${className};
import ${basePackage}.services.${moduleName}.domain.beans.${className}Bean;
import ${basePackage}.services.${moduleName}.domain.mapper.${className}Mapper;
#foreach ($import in $imports)
import ${import};
#end

@Slf4j
@Service
@Transactional
public class ${className}ServiceImpl extends ${extendClass}<${className}Mapper, ${className}> implements ${className}Service {

    @Override
    public PageResp<${className}> find${className}s(PageReq pageReq, ${className}Bean ${classname}Bean) {
        return baseMapper.find${className}s(pageReq, ${classname}Bean);
    }

}
```

### AppController.java 模板 (Spring Boot 2.x)

```java
package ${basePackage}.services.${moduleName}.app.controller;

import com.ucbigdata.wisdomdata.api.annotation.Request;
import com.ucbigdata.wisdomdata.api.annotation.Response;
import com.ucbigdata.wisdomdata.api.beans.PageReq;
import com.ucbigdata.wisdomdata.api.beans.PageResp;
import com.ucbigdata.wisdomdata.api.utils.DataUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import ${basePackage}.services.${moduleName}.app.dto.${className}Req;
import ${basePackage}.services.${moduleName}.app.dto.${className}Rsp;
import ${basePackage}.services.${moduleName}.domain.beans.${className}Bean;
import ${basePackage}.services.${moduleName}.domain.entity.${className};
import ${basePackage}.services.${moduleName}.domain.service.${className}Service;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
#if ($isTree == "true")
import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
#end

@Controller
@Api(tags = "${classComment}应用接口")
@RequestMapping("/${tableName}")
@SuppressWarnings("rawtypes")
public class ${className}Controller {

    @Autowired
    private ${className}Service ${classname}Service;

    @ApiOperation(value = "新增${classComment}")
    @PostMapping("/create")
    @Response
    public void create${className}(@Request ${className}Req ${classname}Req) {
        ${className} ${classname} = DataUtil.toEntity(${classname}Req, ${className}.class);
        ${classname}Service.save(${classname});
    }

    @ApiOperation(value = "更新${classComment}")
    @PostMapping("/update")
    @Response
    public void update${className}(@Request ${className}Req ${classname}Req) {
        ${className} ${classname} = DataUtil.toEntity(${classname}Req, ${className}.class);
        ${classname}Service.updateById(${classname});
    }

    @ApiOperation(value = "根据主键获取${classComment}")
    @PostMapping("/get/{id}")
    @Response
    public ${className}Rsp get${className}ById(@PathVariable String id) {
        ${className} ${classname} = ${classname}Service.getById(id);
        return DataUtil.toDto(${classname}, ${className}Rsp.class);
    }

    @ApiOperation(value = "根据主键删除${classComment}")
    @PostMapping("/delete/{id}")
    @Response
    public boolean delete${className}ById(@PathVariable String id) {
        return ${classname}Service.removeById(id);
    }

    @ApiOperation(value = "查询${classComment}翻页信息")
    @PostMapping("/page")
    @Response
    public PageResp<${className}Rsp> find${className}Page(@Request(Request.PAGE) PageReq page,
            @Request(Request.CONDITIONS) ${className}Bean ${classname}Bean) {
        PageResp<${className}> sPageResp = ${classname}Service.find${className}s(page, ${classname}Bean);
        return DataUtil.toDtoPageResp(sPageResp, ${className}Rsp.class);
    }

#if ($isTree == "true")
    @ApiOperation(value = "获取${classComment}树型结构")
    @GetMapping("/tree")
    @Response
    public List<${className}Rsp> get${className}Tree() {
        List<${className}> allRoles = ${classname}Service.getChildren(${className}.class, null, true);
        return DataUtil.toDtos(${classname}Service.buildTree(allRoles), ${className}Rsp.class);
    }
#end
}
```

### AppController.java 模板 (Spring Boot 3.x)

```java
package ${basePackage}.services.${moduleName}.app.controller;

import com.ucbigdata.wisdomdata.api.annotation.Request;
import com.ucbigdata.wisdomdata.api.annotation.Response;
import com.ucbigdata.wisdomdata.api.beans.PageReq;
import com.ucbigdata.wisdomdata.api.beans.PageResp;
import com.ucbigdata.wisdomdata.api.utils.DataUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import ${basePackage}.services.${moduleName}.app.dto.${className}Req;
import ${basePackage}.services.${moduleName}.app.dto.${className}Rsp;
import ${basePackage}.services.${moduleName}.domain.beans.${className}Bean;
import ${basePackage}.services.${moduleName}.domain.entity.${className};
import ${basePackage}.services.${moduleName}.domain.service.${className}Service;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
#if ($isTree == "true")
import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
#end

@Controller
@Tag(name = "${classComment}应用接口")
@RequestMapping("/${tableName}")
@SuppressWarnings("rawtypes")
public class ${className}Controller {

    @Autowired
    private ${className}Service ${classname}Service;

    @Operation(summary = "新增${classComment}")
    @PostMapping("/create")
    @Response
    public void create${className}(@Request ${className}Req ${classname}Req) {
        ${className} ${classname} = DataUtil.toEntity(${classname}Req, ${className}.class);
        ${classname}Service.save(${classname});
    }

    @Operation(summary = "更新${classComment}")
    @PostMapping("/update")
    @Response
    public void update${className}(@Request ${className}Req ${classname}Req) {
        ${className} ${classname} = DataUtil.toEntity(${classname}Req, ${className}.class);
        ${classname}Service.updateById(${classname});
    }

    @Operation(summary = "根据主键获取${classComment}")
    @PostMapping("/get/{id}")
    @Response
    public ${className}Rsp get${className}ById(@PathVariable String id) {
        ${className} ${classname} = ${classname}Service.getById(id);
        return DataUtil.toDto(${classname}, ${className}Rsp.class);
    }

    @Operation(summary = "根据主键删除${classComment}")
    @PostMapping("/delete/{id}")
    @Response
    public boolean delete${className}ById(@PathVariable String id) {
        return ${classname}Service.removeById(id);
    }

    @Operation(summary = "查询${classComment}翻页信息")
    @PostMapping("/page")
    @Response
    public PageResp<${className}Rsp> find${className}Page(@Request(Request.PAGE) PageReq page,
            @Request(Request.CONDITIONS) ${className}Bean ${classname}Bean) {
        PageResp<${className}> sPageResp = ${classname}Service.find${className}s(page, ${classname}Bean);
        return DataUtil.toDtoPageResp(sPageResp, ${className}Rsp.class);
    }

#if ($isTree == "true")
    @Operation(summary = "获取${classComment}树型结构")
    @GetMapping("/tree")
    @Response
    public List<${className}Rsp> get${className}Tree() {
        List<${className}> allRoles = ${classname}Service.getChildren(${className}.class, null, true);
        return DataUtil.toDtos(${classname}Service.buildTree(allRoles), ${className}Rsp.class);
    }
#end
}
```

### MagController.java 模板 (Spring Boot 2.x)

```java
package ${basePackage}.services.${moduleName}.mag.controller;

import com.ucbigdata.wisdomdata.api.annotation.Request;
import com.ucbigdata.wisdomdata.api.annotation.Response;
import com.ucbigdata.wisdomdata.api.beans.PageReq;
import com.ucbigdata.wisdomdata.api.beans.PageResp;
import com.ucbigdata.wisdomdata.api.utils.DataUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import ${basePackage}.services.${moduleName}.mag.dto.${className}Req;
import ${basePackage}.services.${moduleName}.mag.dto.${className}Rsp;
import ${basePackage}.services.${moduleName}.domain.beans.${className}Bean;
import ${basePackage}.services.${moduleName}.domain.entity.${className};
import ${basePackage}.services.${moduleName}.domain.service.${className}Service;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
#if ($isTree == "true")
import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
#end

@Controller
@Api(tags = "${classComment}管理接口")
@RequestMapping("/mag/${tableName}")
@SuppressWarnings("rawtypes")
public class ${className}MagController {

    @Autowired
    private ${className}Service ${classname}Service;

    @ApiOperation(value = "新增${classComment}")
    @PostMapping("/create")
    @Response
    public void create${className}(@Request ${className}Req ${classname}Req) {
        ${className} ${classname} = DataUtil.toEntity(${classname}Req, ${className}.class);
        ${classname}Service.save(${classname});
    }

    @ApiOperation(value = "更新${classComment}")
    @PostMapping("/update")
    @Response
    public void update${className}(@Request ${className}Req ${classname}Req) {
        ${className} ${classname} = DataUtil.toEntity(${classname}Req, ${className}.class);
        ${classname}Service.updateById(${classname});
    }

    @ApiOperation(value = "根据主键获取${classComment}")
    @PostMapping("/get/{id}")
    @Response
    public ${className}Rsp get${className}ById(@PathVariable String id) {
        ${className} ${classname} = ${classname}Service.getById(id);
        return DataUtil.toDto(${classname}, ${className}Rsp.class);
    }

    @ApiOperation(value = "根据主键删除${classComment}")
    @PostMapping("/delete/{id}")
    @Response
    public boolean delete${className}ById(@PathVariable String id) {
        return ${classname}Service.removeById(id);
    }

    @ApiOperation(value = "查询${classComment}翻页信息")
    @PostMapping("/page")
    @Response
    public PageResp<${className}Rsp> find${className}Page(@Request(Request.PAGE) PageReq page,
            @Request(Request.CONDITIONS) ${className}Bean ${classname}Bean) {
        PageResp<${className}> sPageResp = ${classname}Service.find${className}s(page, ${classname}Bean);
        return DataUtil.toDtoPageResp(sPageResp, ${className}Rsp.class);
    }

#if ($isTree == "true")
    @ApiOperation(value = "获取${classComment}树型结构")
    @GetMapping("/tree")
    @Response
    public List<${className}Rsp> get${className}Tree() {
        List<${className}> allRoles = ${classname}Service.getChildren(${className}.class, null, true);
        return DataUtil.toDtos(${classname}Service.buildTree(allRoles), ${className}Rsp.class);
    }
#end
}
```

### ReqDto.java 模板

```java
package ${basePackage}.services.${moduleName}.${subModuleName}.dto;

import ${basePackage}.services.${moduleName}.domain.beans.${className}Bean;
import io.swagger.annotations.ApiModel;
import lombok.Data;
import lombok.EqualsAndHashCode;

@ApiModel("${classComment}请求对象")
@Data
@EqualsAndHashCode(callSuper = false)
public class ${className}Req extends ${className}Bean {
    private static final long serialVersionUID = 1L;

}
```

### RspDto.java 模板

```java
package ${basePackage}.services.${moduleName}.${subModuleName}.dto;

import ${basePackage}.services.${moduleName}.domain.beans.${className}Bean;
import io.swagger.annotations.ApiModel;
import lombok.Data;
import lombok.EqualsAndHashCode;

@ApiModel("${classComment}返回对象")
@Data
@EqualsAndHashCode(callSuper = false)
public class ${className}Rsp extends ${className}Bean {
    private static final long serialVersionUID = 1L;

}
```

## 模板变量说明

| 变量名 | 说明 | 示例 |
|-------|------|------|
| `${basePackage}` | 项目基础包路径 | `com.ucbigdata.wisdomdata.indicator` |
| `${moduleName}` | 模块名称（英文） | `category` |
| `${tableName}` | 表名（小写） | `t_indicator_category` |
| `${entityComment}` | 实体注释 | `指标分类` |
| `${entityName}` | 类名 | `IndicatorCategory` |
| `${className}` | 类名 | `IndicatorCategory` |
| `${classname}` | 实例名 | `indicatorCategory` |
| `${classComment}` | 类注释 | `指标分类` |
| `${extendEntity}` | 继承基类名 | `CommonEntity` |
| `${extendClass}` | Mapper/Service 继承类 | `EntityMapperService` |
| `${subModuleName}` | 子模块名 | `app` 或 `mag` |
| `${isTree}` | 是否树形结构 | `true` 或 `false` |
| `${imports}` | 动态导入包列表 | `Set<String>` |
| `${props}` | 属性列表 | `List<JavaPropMeta>` |

## 生成执行流程

```
1. 解析输入 → 提取项目/模块/表信息

2. 用户确认（分步进行，不可跳过）：
   2.1 系统名称确认 → 展示中英文系统名称，等待用户确认或修改
   2.2 模块名称确认 → 展示中英文模块名称，等待用户确认或修改
   2.3 功能名称确认 → 展示表名/类名，等待用户确认或修改
   2.4 实体类型确认 → 展示自动匹配的实体类型，等待用户确认或选择其他类型
   2.5 最终汇总确认 → 展示完整信息（含实体类型），等待用户点击「开始生成」

3. 主键类型识别 → 分析代码或提示确认
4. Spring Boot 版本识别 → 检查项目配置
5. 检查模块结构 → 确定需要生成的技术层
6. 构建模板参数 → 组装所有变量
7. 渲染模板 → 替换变量生成代码内容
8. 创建文件 → 在正确路径创建代码文件
9. 验证结果 → 检查所有文件已创建
```

**⚠️ 关键提示：**
- 步骤 2 的五个确认环节必须**依次执行**，用户确认后才能进入下一步
- 如果用户选择「修改」，需要重新收集信息并再次确认
- 实体类型确认环节：自动匹配结果 + 用户确认/选择
- 只有用户点击「开始生成」后才能执行步骤 3-9

## 示例用法

### 示例 1：简单表生成

**输入描述：**
```
项目：指标管理系统 (indicator-system)
模块：分类管理模块 (category)
表：t_indicator_category（指标分类表）
字段：
  - id: 主键ID, varchar(32), 主键
  - category_name: 分类名称, varchar(100), 非空
  - parent_id: 父分类ID, varchar(32)
  - create_time: 创建时间, datetime, 非空
  - update_time: 更新时间, datetime, 非空
```

**识别结果：**
- 表类型：BASE_TREE（包含 id, parent_id, create_time, update_time）
- 继承基类：TreeBaseEntity
- 技术模块：domain + app（模块结构决定）

**生成文件：**
```
indicator-system/category-module/
├── category-module-domain/src/main/java/
│   └── com/ucbigdata/wisdomdata/indicator/category/domain/
│       ├── entity/IndicatorCategory.java
│       ├── beans/IndicatorCategoryBean.java
│       ├── mapper/IndicatorCategoryMapper.java
│       └── service/IndicatorCategoryService.java
│       └── service/IndicatorCategoryServiceImpl.java
│   └── resources/mapper/IndicatorCategoryMapper.xml
├── category-module-app/src/main/java/
│   └── com/ucbigdata/wisdomdata/indicator/category/app/
│       ├── controller/IndicatorCategoryController.java
│       └ dto/IndicatorCategoryReq.java
│       └ dto/IndicatorCategoryRsp.java
```

### 示例 2：完整表生成（含 magapp/dubbo）

**输入描述：**
```
项目：血缘管理系统 (lineage-system)
模块：血缘配置模块 (lineage-config)
表：t_lineage_config（血缘配置表）
字段：
  - id: 主键ID, varchar(32), 主键
  - config_name: 配置名称, varchar(200), 非空
  - config_value: 配置值, text
  - creator: 创建人, varchar(32)
  - updator: 更新人, varchar(32)
  - create_time: 创建时间, datetime, 非空
  - update_time: 更新时间, datetime, 非空
```

**识别结果：**
- 表类型：COMMON（包含 id, create_time, update_time, creator, updator）
- 继承基类：CommonEntity
- 技术模块：domain + app + magapp（检查模块结构）

## 相关技能

- **project-generator**：创建项目工程结构
- **后端编码规则**：代码风格规范检查

---

## 参考文档

详细参考信息请查看 [REFERENCE.md](REFERENCE.md)