# {ComponentName} 组件设计文档

## {项目名称}

**组件名称**: {ComponentName}  
**组件类型**: <!-- 在此填写: 如 通用组件/业务组件 -->  
**版本**: {版本号}  
**作者**: {作者}

---

> **模板使用说明**
> 
> 本文档为前端组件设计文档模板，用于定义组件的 Props、事件、使用示例等。
> 
> - 将 `{ComponentName}`、`{项目名称}`、`{版本号}`、`{作者}` 替换为实际信息
> - 根据实际组件需求填写各章节内容
> - Props 定义保留 TypeScript interface 结构
> - 使用示例使用 JSX/TSX 语法

---

## 1. 组件概述

### 1.1 组件说明

<!-- 在此填写: 描述组件的功能和用途 -->

{ComponentName} 是一个 <!-- 在此填写: 描述组件类型，如 增强的数据表格组件 -->，基于 <!-- 在此填写: 如 Ant Design Table --> 封装，集成了 <!-- 在此填写: 列举主要功能 --> 等功能，适用于 <!-- 在此填写: 适用场景 -->。

### 1.2 设计目标

- <!-- 在此填写: 设计目标1，如 提供统一的交互体验 -->
- <!-- 在此填写: 设计目标2，如 内置常用功能 -->
- <!-- 在此填写: 设计目标3，如 支持自定义扩展 -->
- <!-- 在此填写: 设计目标4 -->

### 1.3 应用场景

- <!-- 在此填写: 场景1，如 用户管理列表 -->
- <!-- 在此填写: 场景2，如 数据展示页面 -->
- <!-- 在此填写: 场景3 -->
- <!-- 在此填写: 场景4 -->

---

## 2. Props 定义

### 2.1 Props 接口

```typescript
interface {ComponentName}Props {
  /** <!-- 在此填写: 属性说明 --> */
  prop1: string;
  /** <!-- 在此填写: 属性说明 --> */
  prop2?: number;
  /** <!-- 在此填写: 属性说明 --> */
  prop3?: boolean;
  /** <!-- 在此填写: 属性说明 --> */
  onEvent?: (value: string) => void;
  /** 自定义类名 */
  className?: string;
  /** 自定义样式 */
  style?: React.CSSProperties;
}

<!-- 在此填写: 如果有子接口，继续定义 -->
interface SubConfig {
  /** <!-- 在此填写: 属性说明 --> */
  key: string;
  /** <!-- 在此填写: 属性说明 --> */
  label: string;
  /** <!-- 在此填写: 属性说明 --> */
  disabled?: boolean;
}
```

### 2.2 Props 详细说明

| 属性名 | 类型 | 必填 | 默认值 | 说明 |
|--------|------|------|--------|------|
| prop1 | `string` | 是 | - | <!-- 在此填写: 详细说明 --> |
| prop2 | `number` | 否 | `0` | <!-- 在此填写: 详细说明 --> |
| prop3 | `boolean` | 否 | `false` | <!-- 在此填写: 详细说明 --> |
| onEvent | `function` | 否 | - | <!-- 在此填写: 详细说明 --> |
| className | `string` | 否 | - | 自定义类名 |
| style | `React.CSSProperties` | 否 | - | 自定义样式 |

---

## 3. Events 定义

| 事件名 | 回调类型 | 触发时机 | 参数说明 |
|--------|----------|----------|----------|
| onEvent | `(value: string) => void` | <!-- 在此填写: 触发时机 --> | value: <!-- 在此填写: 参数说明 --> |
| onChange | `(value: string) => void` | <!-- 在此填写: 触发时机 --> | value: <!-- 在此填写: 参数说明 --> |
| onClick | `(event: React.MouseEvent) => void` | <!-- 在此填写: 触发时机 --> | event: 鼠标事件对象 |

---

## 4. Slots/Children

<!-- 在此填写: 描述组件支持的插槽或 children -->

本组件通过以下属性支持自定义渲染：

| 属性名 | 类型 | 说明 |
|--------|------|------|
| header | `React.ReactNode` | <!-- 在此填写: 如 自定义头部内容 --> |
| footer | `React.ReactNode` | <!-- 在此填写: 如 自定义底部内容 --> |
| renderItem | `(item: T, index: number) => React.ReactNode` | <!-- 在此填写: 如 自定义列表项渲染 --> |

---

## 5. TypeScript 类型定义

```typescript
// types/components/{componentName}.ts

import type { ReactNode, CSSProperties, MouseEvent } from 'react';

<!-- 在此填写: 主 Props 接口 -->
export interface {ComponentName}Props {
  /** <!-- 在此填写: 属性说明 --> */
  prop1: string;
  /** <!-- 在此填写: 属性说明 --> */
  prop2?: number;
  /** <!-- 在此填写: 属性说明 --> */
  prop3?: boolean;
  /** <!-- 在此填写: 事件说明 --> */
  onEvent?: (value: string) => void;
  /** 自定义类名 */
  className?: string;
  /** 自定义样式 */
  style?: CSSProperties;
}

<!-- 在此填写: 子配置接口 -->
export interface SubConfig {
  key: string;
  label: string;
  disabled?: boolean;
  render?: (item: SubConfig) => ReactNode;
}

<!-- 在此填写: 其他相关类型 -->
export type {ComponentName}Size = 'small' | 'default' | 'large';

export type {ComponentName}Type = 'primary' | 'secondary' | 'danger';
```

---

## 6. 使用示例

### 6.1 基础用法

```tsx
import { {ComponentName} } from '@/components/common/{ComponentName}';

function Example() {
  return (
    <{ComponentName}
      prop1="value1"
      prop2={100}
      onEvent={(value) => console.log(value)}
    />
  );
}
```

### 6.2 带配置项

```tsx
function Example() {
  const config = {
    key1: 'value1',
    key2: 'value2',
  };

  const items = [
    { key: '1', label: '选项1' },
    { key: '2', label: '选项2' },
    { key: '3', label: '选项3', disabled: true },
  ];

  return (
    <{ComponentName}
      prop1="value1"
      config={config}
      items={items}
      onChange={(value) => console.log('选中:', value)}
    />
  );
}
```

### 6.3 自定义渲染

```tsx
function Example() {
  const data = [
    { id: 1, name: '项目1', status: 'active' },
    { id: 2, name: '项目2', status: 'inactive' },
  ];

  return (
    <{ComponentName}
      data={data}
      renderItem={(item) => (
        <div className="custom-item">
          <span>{item.name}</span>
          <Tag color={item.status === 'active' ? 'success' : 'default'}>
            {item.status}
          </Tag>
        </div>
      )}
    />
  );
}
```

### 6.4 受控组件

```tsx
import { useState } from 'react';
import { {ComponentName} } from '@/components/common/{ComponentName}';

function ControlledExample() {
  const [value, setValue] = useState<string>('');

  const handleChange = (newValue: string) => {
    setValue(newValue);
    console.log('值变化:', newValue);
  };

  return (
    <{ComponentName}
      value={value}
      onChange={handleChange}
      placeholder="请输入..."
    />
  );
}
```

### 6.5 完整示例（实际业务场景）

```tsx
import { useState } from 'react';
import { {ComponentName} } from '@/components/common/{ComponentName}';
import { Button, message } from 'antd';
import type { SomeType } from '@/types/some';

function BusinessPage() {
  const [loading, setLoading] = useState(false);
  const [data, setData] = useState<SomeType[]>([]);

  // 处理事件
  const handleEvent = async (value: string) => {
    setLoading(true);
    try {
      // 业务逻辑
      await someApi.call(value);
      message.success('操作成功');
    } catch (error) {
      message.error('操作失败');
    } finally {
      setLoading(false);
    }
  };

  // 配置项
  const config = {
    <!-- 在此填写: 配置项 -->
  };

  return (
    <div className="page-container">
      <{ComponentName}
        prop1="value1"
        prop2={100}
        loading={loading}
        config={config}
        data={data}
        onEvent={handleEvent}
        header={
          <div className="custom-header">
            <h3>标题</h3>
            <Button type="primary">操作</Button>
          </div>
        }
        footer={
          <div className="custom-footer">
            共 {data.length} 条数据
          </div>
        }
      />
    </div>
  );
}
```

---

## 7. 组件实现参考

```tsx
// components/common/{ComponentName}/index.tsx
import React, { useState, useCallback } from 'react';
import type { {ComponentName}Props } from './types';
import styles from './index.module.less';

export function {ComponentName}({
  prop1,
  prop2 = 0,
  prop3 = false,
  onEvent,
  className,
  style,
  children,
}: {ComponentName}Props) {
  const [internalState, setInternalState] = useState<string>('');

  // 处理事件
  const handleEvent = useCallback(
    (value: string) => {
      setInternalState(value);
      onEvent?.(value);
    },
    [onEvent]
  );

  // 计算类名
  const classNames = [
    styles.{componentName},
    prop3 && styles.disabled,
    className,
  ]
    .filter(Boolean)
    .join(' ');

  return (
    <div className={classNames} style={style}>
      <!-- 在此填写: 组件内容 -->
      <div className={styles.header}>{prop1}</div>
      <div className={styles.body}>
        {children}
      </div>
      <div className={styles.footer}>
        {prop2}
      </div>
    </div>
  );
}
```

---

## 8. 样式规范

```less
// components/common/{ComponentName}/index.module.less

.{componentName} {
  background: #fff;
  border-radius: 8px;
  padding: 16px;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
}

.header {
  <!-- 在此填写: 头部样式 -->
  padding-bottom: 12px;
  border-bottom: 1px solid #e5e7eb;
  margin-bottom: 16px;
}

.body {
  <!-- 在此填写: 内容区样式 -->
  min-height: 200px;
}

.footer {
  <!-- 在此填写: 底部样式 -->
  padding-top: 12px;
  border-top: 1px solid #e5e7eb;
  margin-top: 16px;
}

.disabled {
  <!-- 在此填写: 禁用状态样式 -->
  opacity: 0.6;
  pointer-events: none;
}
```

---

## 9. 注意事项

### 9.1 性能优化

- <!-- 在此填写: 性能优化建议1 -->
- <!-- 在此填写: 性能优化建议2 -->
- <!-- 在此填写: 性能优化建议3 -->

### 9.2 兼容性

- <!-- 在此填写: 浏览器兼容性说明 -->
- <!-- 在此填写: 移动端兼容性说明 -->

### 9.3 已知问题

- <!-- 在此填写: 已知问题1及解决方案 -->
- <!-- 在此填写: 已知问题2及解决方案 -->

---

**文档结束**
