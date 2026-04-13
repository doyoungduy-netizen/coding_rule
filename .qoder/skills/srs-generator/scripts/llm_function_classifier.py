# -*- coding: utf-8 -*-
"""
LLM智能功能分类器
==================
基于大语言模型的智能功能分类，由LLM决定：
1. 是否需要对功能进行分类
2. 分类的层级（1层/2层/3层）
3. 分类的维度（按角色/按业务领域/按流程阶段等）
4. 具体的分类结构
"""

import json
from collections import OrderedDict
from typing import List, Dict, Optional


class LLMFunctionClassifier:
    """LLM智能功能分类器 - 完全由LLM决定分类策略"""
    
    def __init__(self):
        self.classification_prompt = """你是一位专业的软件架构师，擅长对软件功能需求进行系统化分类和组织。

请分析以下功能列表，根据功能的业务特征、关联性和系统架构需求，自主决定最佳的分类策略。

【任务要求】

1. **自主决策**：
   - 完全由你决定是否需要分类（可以不分层直接平铺，也可以多层分类）
   - 完全由你决定分类层级（1层、2层、3层或更多，只要合理即可）
   - 完全由你决定分类维度（可以创新，不限于角色/领域/流程/类型）
   - 完全由你决定具体的分类结构

2. **分类原则**（仅供参考，不强制遵循）：
   - 高内聚低耦合：相关功能应归类在一起
   - 用户视角：考虑最终用户的使用习惯
   - 业务导向：按业务逻辑而非技术实现分类
   - 结构清晰：便于理解和维护

3. **灵活处理**：
   - 如果功能之间关联性不强，可以直接平铺不分层
   - 如果某些功能可以组成独立模块，可以创建多层结构
   - 如果按角色分类更清晰，就按角色分
   - 如果按业务流程分类更清晰，就按流程分
   - 也可以混合分类，只要逻辑合理

【输出格式（严格JSON）】：
{{
    "分类决策": {{
        "需要分类": true/false,
        "分类层级": 数字（1/2/3等，由你决定）,
        "分类维度": "你选择的分类维度（如：用户角色、业务领域、流程阶段等）",
        "分类理由": "简要说明你为什么选择这种分类方式"
    }},
    "分类结构": {{
        "第一层分类名称": {{
            "第二层分类名称": {{
                "第三层分类名称": ["功能点1", "功能点2"]
            }},
            "功能点3": null
        }},
        "功能点4": null
    }}
}}

注意：
- 如果不需要分类，"分类结构"中直接列出所有功能点，值为null
- 如果需要分类，根据实际层级嵌套，层级数量由你决定
- 功能点名称保持原始名称或适当简化

【待分类功能列表】：
{functions_text}

请直接输出JSON格式的分类结果，不要包含其他说明文字。"""

    def classify(self, functions: List[Dict], llm_callback=None) -> OrderedDict:
        """
        使用LLM对功能进行智能分类
        
        Args:
            functions: 功能列表，每个功能是一个字典，包含name、description等
            llm_callback: LLM调用回调函数，接收prompt参数，返回LLM响应文本
        
        Returns:
            按分类组织的功能需求字典
        """
        if not functions:
            return OrderedDict()
        
        # 如果没有LLM回调，使用默认分类逻辑
        if not llm_callback:
            print("[信息] 未提供LLM回调，使用默认分类逻辑")
            return self._default_classify(functions)
        
        # 构建功能列表文本
        functions_text = self._build_functions_text(functions)
        
        # 构建prompt
        prompt = self.classification_prompt.format(functions_text=functions_text)
        
        try:
            print(f"[信息] 使用LLM智能分类 {len(functions)} 个功能...")
            llm_response = llm_callback(prompt)
            classification_result = self._parse_llm_response(llm_response)
            
            # 根据LLM的分类决策构建最终结构
            return self._build_classified_structure(
                classification_result, 
                functions
            )
        except Exception as e:
            print(f"[警告] LLM分类失败: {e}，使用默认分类")
            return self._default_classify(functions)
    
    def _build_functions_text(self, functions: List[Dict]) -> str:
        """构建功能列表文本"""
        lines = []
        for i, func in enumerate(functions, 1):
            name = func.get('name', f'功能{i}')
            desc = func.get('description', '')
            roles = func.get('user_roles', [])
            
            lines.append(f"{i}. {name}")
            if desc:
                lines.append(f"   描述: {desc}")
            if roles:
                lines.append(f"   角色: {', '.join(roles)}")
            lines.append("")
        
        return '\n'.join(lines)
    
    def _parse_llm_response(self, llm_response: str) -> Dict:
        """解析LLM返回的分类结果"""
        if not llm_response:
            return {}
        
        try:
            # 清理响应文本，提取JSON部分
            json_str = llm_response
            if '```json' in llm_response:
                json_str = llm_response.split('```json')[1].split('```')[0].strip()
            elif '```' in llm_response:
                json_str = llm_response.split('```')[1].split('```')[0].strip()
            
            return json.loads(json_str)
        except Exception as e:
            print(f"[警告] 解析LLM分类结果失败: {e}")
            return {}
    
    def _build_classified_structure(
        self, 
        classification_result: Dict, 
        original_functions: List[Dict]
    ) -> OrderedDict:
        """根据LLM分类结果构建分类结构 - 支持任意层级"""
        # 创建功能名称映射
        func_map = {f.get('name', ''): f for f in original_functions}
        
        # 获取分类决策
        decision = classification_result.get('分类决策', {})
        structure = classification_result.get('分类结构', {})
        
        needs_classification = decision.get('需要分类', True)
        
        result = OrderedDict()
        
        if not needs_classification or not structure:
            # 不需要分类，直接平铺
            for func in original_functions:
                func_name = func.get('name', '未命名功能')
                result[func_name] = self._create_function_detail(func)
        else:
            # 递归构建结构，支持任意层级
            for key, value in structure.items():
                result[key] = self._build_nested_structure(value, func_map)
        
        return result
    
    def _build_nested_structure(
        self, 
        node: any, 
        func_map: Dict
    ) -> any:
        """递归构建嵌套结构"""
        # 如果是None，表示这是一个功能点叶子节点
        if node is None:
            return None
        
        # 如果是列表，表示这是一组功能点
        if isinstance(node, list):
            result = OrderedDict()
            for func_name in node:
                original_func = self._find_original_function(func_name, func_map)
                result[func_name] = self._create_function_detail(original_func)
            return result
        
        # 如果是字典，表示这是一个分类层级
        if isinstance(node, dict):
            result = OrderedDict()
            for key, value in node.items():
                child = self._build_nested_structure(value, func_map)
                if child is not None:
                    result[key] = child
                else:
                    # value为None，表示key是一个功能点
                    original_func = self._find_original_function(key, func_map)
                    result[key] = self._create_function_detail(original_func)
            return result
        
        # 其他情况（字符串等），尝试作为功能点处理
        original_func = self._find_original_function(str(node), func_map)
        return self._create_function_detail(original_func)
    
    def _find_original_function(
        self, 
        func_name: str, 
        func_map: Dict
    ) -> Optional[Dict]:
        """根据名称查找原始功能信息"""
        # 直接匹配
        if func_name in func_map:
            return func_map[func_name]
        
        # 模糊匹配
        for name, func in func_map.items():
            if func_name in name or name in func_name:
                return func
        
        return None
    
    def _create_function_detail(self, func: Optional[Dict]) -> Dict:
        """创建功能详情"""
        if not func:
            return {
                "intro": "[待补充]",
                "inputs": ["[待补充]"],
                "processes": ["[待补充]"],
                "outputs": ["[待补充]"],
            }
        
        return {
            "intro": func.get('description', '[待补充]'),
            "inputs": func.get('inputs', ['[待补充]']),
            "processes": func.get('processes', ['[待补充]']),
            "outputs": func.get('outputs', ['[待补充]']),
        }
    
    def _default_classify(self, functions: List[Dict]) -> OrderedDict:
        """默认分类逻辑（当LLM不可用时）"""
        result = OrderedDict()
        
        # 简单规则：
        # <= 5个：不平铺
        # 6-10个：1层
        # > 10个：2层
        
        count = len(functions)
        
        if count <= 5:
            # 不平铺
            for func in functions:
                func_name = func.get('name', '未命名功能')
                result[func_name] = self._create_function_detail(func)
        elif count <= 10:
            # 1层分类
            result["系统功能"] = OrderedDict()
            for func in functions:
                func_name = func.get('name', '未命名功能')
                result["系统功能"][func_name] = self._create_function_detail(func)
        else:
            # 2层分类
            mid = count // 2
            result["业务功能域"] = OrderedDict()
            result["管理功能域"] = OrderedDict()
            
            for i, func in enumerate(functions):
                func_name = func.get('name', '未命名功能')
                if i < mid:
                    result["业务功能域"][func_name] = self._create_function_detail(func)
                else:
                    result["管理功能域"][func_name] = self._create_function_detail(func)
        
        return result


# 便捷函数
def classify_functions_with_llm(
    functions: List[Dict], 
    llm_callback=None
) -> OrderedDict:
    """
    使用LLM对功能进行智能分类的便捷函数
    
    Args:
        functions: 功能列表
        llm_callback: LLM调用回调函数
    
    Returns:
        分类后的功能结构
    """
    classifier = LLMFunctionClassifier()
    return classifier.classify(functions, llm_callback)
