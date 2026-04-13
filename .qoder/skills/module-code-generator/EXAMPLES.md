# 功能模块代码生成 - 使用示例

## 示例 1：简单分类表生成

### 输入描述

```
请为指标管理系统的分类管理模块生成指标分类表的代码：

表名：t_indicator_category
表注释：指标分类表
字段：
- id: 主键ID, varchar(32), 主键
- category_name: 分类名称, varchar(100), 非空
- category_code: 分类编码, varchar(50), 非空
- parent_id: 父分类ID, varchar(32)
- sort_order: 排序号, int
- create_time: 创建时间, datetime, 非空
- update_time: 更新时间, datetime, 非空
```

### 技能执行过程

**步骤 1：系统名称确认**

使用 `ask_user_question` 工具展示：

```
📋 系统名称确认

从会话上下文解析到以下系统信息：

中文名称：指标管理系统
英文名称：indicator-system

请确认系统名称是否正确？
[✓] 确认使用上述系统名称
[✎] 修改系统名称
```

**步骤 2：模块名称确认**

用户确认系统后，展示模块信息：

```
📋 模块名称确认

从会话上下文解析到以下模块信息：

所属系统：指标管理系统 (indicator-system)
模块中文名称：分类管理模块
模块英文名称：category
模块包路径：com.ucbigdata.wisdomdata.indicator.category

请确认模块名称是否正确？
[✓] 确认使用上述模块名称
[✎] 修改模块名称
```

**步骤 3：功能名称确认**

用户确认模块后，展示功能（表）信息：

```
📋 功能名称确认

从会话上下文解析到以下功能信息：

所属系统：指标管理系统 (indicator-system)
所属模块：分类管理模块 (category)

表名：t_indicator_category
表注释：指标分类表

生成的类名：IndicatorCategory  （由表名转换）
生成的实例名：indicatorCategory  （由表名转换）

字段数量：7

请确认功能名称是否正确？
[✓] 确认使用上述功能名称
[✎] 修改功能名称
```

**步骤 4：实体类型确认**

用户确认功能后，展示实体类型识别结果：

```
📋 实体类型确认

根据表字段自动识别实体类型：

表名：t_indicator_category
表字段：id, category_name, category_code, parent_id, sort_order, create_time, update_time

自动匹配结果：
- 实体类型：BASE_TREE
- 继承基类：TreeBaseEntity
- 匹配原因：包含字段 id, parent_id, create_time, update_time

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
[✓] 确认使用自动匹配的类型：BASE_TREE
[✎] 手动选择其他实体类型
```

**步骤 5：最终信息汇总确认**

四步确认完成后，展示汇总信息：

```
📋 功能代码生成信息汇总

✅ 系统信息：
   - 中文名称：指标管理系统
   - 英文名称：indicator-system
   - 基础包路径：com.ucbigdata.wisdomdata.indicator

✅ 模块信息：
   - 中文名称：分类管理模块
   - 英文名称：category
   - 模块包路径：com.ucbigdata.wisdomdata.indicator.category

✅ 功能信息：
   - 表名：t_indicator_category
   - 表注释：指标分类表
   - 生成类名：IndicatorCategory
   - 生成实例名：indicatorCategory
   - 字段数量：7

✅ 实体类型：
   - 类型名称：BASE_TREE
   - 继承基类：TreeBaseEntity
   - Bean 基类：TreeBaseDto
   - Mapper 接口：TreeMapper
   - Service 接口：TreeService

技术模块识别：
- domain 层：✅（必须生成）
- app 层：✅（必须生成）
- magapp 层：✅（模块存在）
- api 层：❌（模块不存在）
- dubbo 层：❌（模块不存在）

是否开始生成代码？
[✓] 开始生成
[✗] 取消
```

**步骤 6：主键类型识别**
```
📦 主键类型识别

从项目代码分析到：
- 现有 Entity 使用 String 类型主键
- 基类路径：com.ucbigdata.wisdomdata.api.entity

已自动识别为：String 类型
```

**步骤 3：生成文件**

```
indicator-system/category-module/
├── category-module-domain/src/main/java/
│   └── com/ucbigdata/wisdomdata/indicator/category/domain/
│       ├── entity/
│       │   └── IndicatorCategory.java          ✅ 已生成
│       ├── beans/
│       │   └── IndicatorCategoryBean.java      ✅ 已生成
│       ├── mapper/
│       │   └── IndicatorCategoryMapper.java    ✅ 已生成
│       └── service/
│           ├── IndicatorCategoryService.java   ✅ 已生成
│           └── IndicatorCategoryServiceImpl.java ✅ 已生成
│   └── resources/mapper/
│       └── IndicatorCategoryMapper.xml         ✅ 已生成
├── category-module-app/src/main/java/
│   └── com/ucbigdata/wisdomdata/indicator/category/app/
│       ├── controller/
│       │   └── IndicatorCategoryController.java ✅ 已生成
│       └── dto/
│           ├── IndicatorCategoryReq.java       ✅ 已生成
│           └── IndicatorCategoryRsp.java       ✅ 已生成
└── category-module-magapp/src/main/java/
    └── com/ucbigdata/wisdomdata/indicator/category/mag/
        ├── controller/
        │   └── IndicatorCategoryMagController.java ✅ 已生成
        └── dto/
            ├── IndicatorCategoryReq.java       ✅ 已生成
            └── IndicatorCategoryRsp.java       ✅ 已生成

✅ 共生成 12 个文件
```

### 生成的代码示例

**IndicatorCategory.java:**
```java
package com.ucbigdata.wisdomdata.indicator.category.domain.entity;

import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;
import lombok.EqualsAndHashCode;
import com.ucbigdata.wisdomdata.api.entity.TreeBaseEntity;
import javax.validation.constraints.NotNull;

/**
 * 指标分类 实体
 */
@Data
@EqualsAndHashCode(callSuper = false)
@TableName("t_indicator_category")
public class IndicatorCategory extends TreeBaseEntity {
    private static final long serialVersionUID = 1L;

    /** 分类名称 */
    @NotNull(message = "分类名称不能为空!")
    private String categoryName;

    /** 分类编码 */
    @NotNull(message = "分类编码不能为空!")
    private String categoryCode;

    /** 排序号 */
    private Integer sortOrder;

}
```

**IndicatorCategoryController.java (部分):**
```java
@Controller
@Api(tags = "指标分类应用接口")
@RequestMapping("/t_indicator_category")
@SuppressWarnings("rawtypes")
public class IndicatorCategoryController {

    @Autowired
    private IndicatorCategoryService indicatorCategoryService;

    @ApiOperation(value = "新增指标分类")
    @PostMapping("/create")
    @Response
    public void createIndicatorCategory(@Request IndicatorCategoryReq indicatorCategoryReq) {
        IndicatorCategory indicatorCategory = DataUtil.toEntity(indicatorCategoryReq, IndicatorCategory.class);
        indicatorCategoryService.save(indicatorCategory);
    }

    // ... 其他 CRUD 方法

    @ApiOperation(value = "获取指标分类树型结构")
    @GetMapping("/tree")
    @Response
    public List<IndicatorCategoryRsp> getIndicatorCategoryTree() {
        List<IndicatorCategory> allRoles = indicatorCategoryService.getChildren(IndicatorCategory.class, null, true);
        return DataUtil.toDtos(indicatorCategoryService.buildTree(allRoles), IndicatorCategoryRsp.class);
    }
}
```

---

## 示例 2：带审核字段的配置表

### 输入描述

```
项目：血缘管理系统 (lineage-system)
模块：血缘配置模块 (lineage-config)
表：t_lineage_config（血缘配置表）
字段：
- id: 主键ID, varchar(32), 主键
- config_name: 配置名称, varchar(200), 非空
- config_value: 配置值, text
- config_type: 配置类型, varchar(50)
- status: 状态, int, 默认1
- creator: 创建人, varchar(32)
- creator_name: 创建人姓名, varchar(100)
- updator: 更新人, varchar(32)
- updator_name: 更新人姓名, varchar(100)
- create_time: 创建时间, datetime, 非空
- update_time: 更新时间, datetime, 非空
```

### 识别结果

```
📋 功能代码生成信息确认

表类型识别：
- 识别为：COMMON_DETAIL
- 继承基类：CommonDetailEntity
- 原因：包含 id, create_time, update_time, creator, updator, creator_name, updator_name 字段

字段过滤（父类已有字段不生成）：
- id → 父类已有
- creator → 父类已有
- creator_name → 父类已有
- updator → 父类已有
- updator_name → 父类已有
- create_time → 父类已有
- update_time → 父类已有

实际生成字段：
- configName
- configValue
- configType
- status
```

---

## 示例 3：Long 主键类型表

### 输入描述

```
项目：订单管理系统 (order-system)
模块：订单模块 (order)
表：t_order_info（订单信息表）
字段：
- id: 主键ID, bigint, 主键, 自增
- order_no: 订单号, varchar(50), 非空
- user_id: 用户ID, bigint, 非空
- total_amount: 总金额, decimal(10,2)
- status: 订单状态, int
- create_time: 创建时间, datetime
- update_time: 更新时间, datetime
```

### 主键类型识别与确认

```
📦 主键类型确认

无法从项目代码或上下文中识别主键数据类型。

请选择主键类型：
[✓] String（字符型，如 UUID、32位字符串）
[✓] Long（数值型，如自增 ID）  ← 用户选择

已选择：Long 类型
将使用 TableMappingLongKeyEnums 进行映射
```

### 生成的代码差异

**OrderInfo.java (Long 主键版本):**
```java
package com.ucbigdata.wisdomdata.order.order.domain.entity;

import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;
import lombok.EqualsAndHashCode;
// 注意：使用 lang 包
import com.ucbigdata.wisdomdata.api.entity.lang.BaseEntity;
import javax.validation.constraints.NotNull;
import java.math.BigDecimal;

/**
 * 订单信息 实体
 */
@Data
@EqualsAndHashCode(callSuper = false)
@TableName("t_order_info")
public class OrderInfo extends BaseEntity {  // lang 包的 BaseEntity
    private static final long serialVersionUID = 1L;

    /** 订单号 */
    @NotNull(message = "订单号不能为空!")
    private String orderNo;

    /** 用户ID */
    @NotNull(message = "用户ID不能为空!")
    private Long userId;

    /** 总金额 */
    private BigDecimal totalAmount;

    /** 订单状态 */
    private Integer status;

}
```

---

## 示例 4：关联关系表

### 输入描述

```
项目：用户权限系统 (user-permission)
模块：权限模块 (permission)
表：t_user_role（用户角色关联表）
字段：
- id: 主键ID, varchar(32), 主键
- user_id: 用户ID, varchar(32), 非空
- role_id: 角色ID, varchar(32), 非空
- create_time: 创建时间, datetime
- update_time: 更新时间, datetime
```

### 识别结果

```
表类型识别：
- 识别为：LINK
- 继承基类：LinkEntity
- 原因：包含 id, from_id, to_id, create_time, update_time
  - user_id 映射为 from_id
  - role_id 映射为 to_id
```

---

## 示例 5：Spring Boot 3.x 项目

### 输入描述

```
项目使用 Spring Boot 3.x
表：t_product（商品表）
字段：id, product_name, price, stock, create_time, update_time
```

### 版本识别

```
Spring Boot 版本识别：
- 从 POM 检测到：spring-boot-dependencies.version = 3.2.0
- 从现有代码检测到：使用 @Tag, @Operation 注解
- 使用 jakarta.* 包
```

### 生成的代码差异

**ProductController.java (Spring Boot 3.x):**
```java
@Controller
@Tag(name = "商品应用接口")  // 注意：使用 @Tag 而非 @Api
@RequestMapping("/t_product")
@SuppressWarnings("rawtypes")
public class ProductController {

    @Autowired
    private ProductService productService;

    @Operation(summary = "新增商品")  // 注意：使用 @Operation 而非 @ApiOperation
    @PostMapping("/create")
    @Response
    public void createProduct(@Request ProductReq productReq) {
        Product product = DataUtil.toEntity(productReq, Product.class);
        productService.save(product);
    }

    // ...
}
```

**Product.java (Spring Boot 3.x):**
```java
package com.ucbigdata.wisdomdata.product.product.domain.entity;

import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;
import lombok.EqualsAndHashCode;
import com.ucbigdata.wisdomdata.api.entity.BaseEntity;
import jakarta.validation.constraints.NotNull;  // 注意：使用 jakarta 包
import java.math.BigDecimal;

@Data
@EqualsAndHashCode(callSuper = false)
@TableName("t_product")
public class Product extends BaseEntity {
    private static final long serialVersionUID = 1L;

    @NotNull(message = "商品名称不能为空!")
    private String productName;

    private BigDecimal price;

    private Integer stock;

}
```

---

## 示例 6：包含 Dubbo 层的模块

### 模块结构检查

```
permission-module/
├── permission-module-domain/   ✅ 存在
├── permission-module-app/      ✅ 存在
├── permission-module-magapp/   ✅ 存在
├── permission-module-api/      ✅ 存在
└── permission-module-dubbo/    ✅ 存在

所有技术模块都将生成代码
```

### 生成文件列表

```
permission-module/
├── permission-module-domain/
│   └── ... (Entity, Bean, Mapper, Service)
├── permission-module-app/
│   └── ... (Controller, DTO)
├── permission-module-magapp/
│   └── ... (MagController, DTO)
├── permission-module-api/
│   └── src/main/java/.../api/dto/
│       └── PermissionDTO.java              ✅ 额外生成
└── permission-module-dubbo/
    └── src/main/java/.../dubbo/service/
        └── PermissionDubboServiceImpl.java ✅ 额外生成
```

---

## 常见问题处理

### 问题 1：表前缀识别错误

**现象：** 表名 `t_user_info` 生成的类名为 `TUserInfo`

**解决：** 在输入中明确指定表前缀
```
表前缀：["t_", "tbl_"]
```

### 问题 2：字段类型映射错误

**现象：** 数据库 `NUMBER` 类型映射为 `Object`

**解决：** 使用标准 MySQL 类型或明确指定 Java 类型
```
字段：amount
类型：decimal  # 而非 NUMBER
```

### 问题 3：缺少必要字段导致类型识别错误

**现象：** 表只有 `id` 字段，但期望使用 `CommonEntity`

**解决：** 确保表包含所有必要字段
```
必要字段：id, create_time, update_time, creator, updator
```