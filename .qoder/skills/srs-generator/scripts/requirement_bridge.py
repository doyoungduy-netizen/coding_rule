# -*- coding: utf-8 -*-
"""
需求分析桥接模块
================
桥接 srs-generator 和 requirement-analyzer 技能
在生成 SRS 功能需求章节时，调用 requirement-analyzer 的分析结果
"""

import sys
from pathlib import Path
from typing import Optional, List, Dict, Any, Callable
from collections import OrderedDict

# 添加 requirement-analyzer 到路径
ANALYZER_PATH = Path(__file__).parent.parent.parent / 'requirement-analyzer'
sys.path.insert(0, str(ANALYZER_PATH))

# 尝试导入 requirement-analyzer 的模块
try:
    from llm_analyzer import LLMRequirementAnalyzer
    from scripts import (
        FileScanner,
        ContentParser,
        ImageContentAnalyzer,
        FlowAnalyzer,
        MarkdownGenerator
    )
    _ANALYZER_AVAILABLE = True
except ImportError as e:
    _ANALYZER_AVAILABLE = False
    print(f"[警告] 无法导入 requirement-analyzer: {e}")


class RequirementAnalyzerBridge:
    """
    需求分析桥接类
    
    封装 requirement-analyzer 的功能，为 srs-generator 提供统一的接口
    """
    
    def __init__(self, llm_callback: Optional[Callable] = None):
        """
        初始化桥接器
        
        Args:
            llm_callback: LLM 调用回调函数，如果为 None 则使用传统分析方式
        """
        self.llm_callback = llm_callback
        self.analyzer = None
        
        if _ANALYZER_AVAILABLE and llm_callback:
            self.analyzer = LLMRequirementAnalyzer(llm_callback)
    
    def is_available(self) -> bool:
        """检查 requirement-analyzer 是否可用"""
        return _ANALYZER_AVAILABLE and self.analyzer is not None
    
    def analyze_document(self, file_path: str, project_name: str = "") -> Dict[str, Any]:
        """
        完整分析需求文档
        
        Args:
            file_path: 需求文档路径
            project_name: 项目名称
        
        Returns:
            包含分析结果的字典：
            {
                'business_flow': {...},      # 业务流程分析结果
                'features': [...],           # 功能列表
                'classification': {...},     # 功能分类
                'markdown': '...',           # 完整 Markdown
                'has_analysis': True/False   # 是否成功分析
            }
        """
        result = {
            'business_flow': None,
            'features': [],
            'classification': OrderedDict(),
            'markdown': '',
            'has_analysis': False
        }
        
        if not self.is_available():
            print("[信息] requirement-analyzer 不可用，跳过智能分析")
            return result
        
        try:
            print(f"[信息] 使用 requirement-analyzer 分析文档: {file_path}")
            
            # 解析文档（包含图片结构化信息）
            image_analyzer = ImageContentAnalyzer()
            text = ContentParser.parse_docx_with_images(
                file_path,
                image_analyzer=image_analyzer,
                llm_callback=self.llm_callback
            )
            
            if not text:
                print("[警告] 未能从文档中提取文本")
                return result
            
            # 分析业务流程
            print("[信息] 分析业务流程...")
            flow_analyzer = FlowAnalyzer()
            flow_result = flow_analyzer.analyze(text, self.llm_callback)
            result['business_flow'] = flow_result
            
            # 提取功能
            print("[信息] 提取功能需求...")
            features = self.analyzer.extract_features(text)
            result['features'] = features
            print(f"[信息] 识别到 {len(features)} 个功能点")
            
            # 分类功能
            if features:
                print("[信息] 分类功能需求...")
                classified = self.analyzer.classify_features(features)
                result['classification'] = classified
            
            # 生成完整 Markdown
            markdown = self.analyzer.generate_markdown(result['classification'], project_name)
            result['markdown'] = markdown
            result['has_analysis'] = True
            
            print("[信息] 需求分析完成")
            
        except Exception as e:
            print(f"[错误] 需求分析失败: {e}")
            import traceback
            traceback.print_exc()
        
        return result
    
    def analyze_directory(self, directory: str, project_name: str = "") -> Dict[str, Any]:
        """
        分析目录下的所有需求文档
        
        Args:
            directory: 需求文档目录
            project_name: 项目名称
        
        Returns:
            合并后的分析结果
        """
        result = {
            'business_flow': None,
            'features': [],
            'classification': OrderedDict(),
            'markdown': '',
            'has_analysis': False
        }
        
        if not self.is_available():
            return result
        
        try:
            # 扫描目录
            scanner = FileScanner()
            files = scanner.scan(directory)
            
            if not files:
                print(f"[警告] 目录 {directory} 中没有找到支持的文件")
                return result
            
            print(f"[信息] 发现 {len(files)} 个文件，开始分析...")
            
            # 合并所有文档的分析结果
            all_features = []
            all_texts = []
            
            for file_info in files:
                file_path = file_info['path']
                print(f"[信息] 分析文件: {file_info['name']}")
                
                try:
                    # 解析文档
                    image_analyzer = ImageContentAnalyzer()
                    text = ContentParser.parse_docx_with_images(
                        file_path,
                        image_analyzer=image_analyzer,
                        llm_callback=self.llm_callback
                    )
                    
                    if text:
                        all_texts.append(f"=== {file_info['name']} ===\n{text}")
                        
                        # 提取功能
                        features = self.analyzer.extract_features(text)
                        all_features.extend(features)
                        
                except Exception as e:
                    print(f"[警告] 分析文件 {file_info['name']} 失败: {e}")
                    continue
            
            if not all_features:
                print("[警告] 未能从任何文档中提取功能")
                return result
            
            # 去重
            seen = set()
            unique_features = []
            for f in all_features:
                key = f.get('name', '') + f.get('description', '')[:30]
                if key not in seen:
                    seen.add(key)
                    unique_features.append(f)
            
            result['features'] = unique_features
            print(f"[信息] 共识别到 {len(unique_features)} 个唯一功能点")
            
            # 分析业务流程（基于合并的文本）
            full_text = '\n\n'.join(all_texts)
            flow_analyzer = FlowAnalyzer()
            flow_result = flow_analyzer.analyze(full_text[:8000], self.llm_callback)  # 限制长度
            result['business_flow'] = flow_result
            
            # 分类功能
            print("[信息] 分类功能需求...")
            classified = self.analyzer.classify_features(unique_features)
            result['classification'] = classified
            
            # 生成 Markdown
            markdown = self.analyzer.generate_markdown(classified, project_name)
            result['markdown'] = markdown
            result['has_analysis'] = True
            
        except Exception as e:
            print(f"[错误] 目录分析失败: {e}")
            import traceback
            traceback.print_exc()
        
        return result
    
    def convert_to_srs_format(self, analysis_result: Dict[str, Any]) -> OrderedDict:
        """
        将 requirement-analyzer 的分析结果转换为 SRS 功能需求格式
        
        Args:
            analysis_result: requirement-analyzer 的分析结果
        
        Returns:
            符合 SRS 格式的功能需求结构
        """
        srs_functions = OrderedDict()
        
        classification = analysis_result.get('classification', OrderedDict())
        
        if not classification:
            return srs_functions
        
        # 遍历分类结构
        func_idx = 1
        for category_name, modules in classification.items():
            if isinstance(modules, dict):
                # 有子模块的分类
                for module_name, functions in modules.items():
                    if isinstance(functions, list):
                        # 功能列表
                        module_key = f"{category_name} - {module_name}"
                        srs_functions[module_key] = OrderedDict()
                        
                        for func in functions:
                            if isinstance(func, dict):
                                func_name = func.get('name', f'功能{func_idx}')
                                srs_functions[module_key][func_name] = {
                                    'intro': func.get('description', ''),
                                    'input': ', '.join(func.get('input', [])) if isinstance(func.get('input'), list) else func.get('input', ''),
                                    'process': ', '.join(func.get('process', [])) if isinstance(func.get('process'), list) else func.get('process', ''),
                                    'output': ', '.join(func.get('output', [])) if isinstance(func.get('output'), list) else func.get('output', ''),
                                    'roles': ', '.join(func.get('user_roles', [])) if isinstance(func.get('user_roles'), list) else func.get('user_roles', '')
                                }
                                func_idx += 1
                    elif isinstance(functions, dict):
                        # 嵌套结构，递归处理
                        srs_functions[module_name] = self._convert_nested(functions, func_idx)
            elif isinstance(modules, list):
                # 直接是功能列表
                srs_functions[category_name] = OrderedDict()
                for func in modules:
                    if isinstance(func, dict):
                        func_name = func.get('name', f'功能{func_idx}')
                        srs_functions[category_name][func_name] = {
                            'intro': func.get('description', ''),
                            'input': ', '.join(func.get('input', [])) if isinstance(func.get('input'), list) else func.get('input', ''),
                            'process': ', '.join(func.get('process', [])) if isinstance(func.get('process'), list) else func.get('process', ''),
                            'output': ', '.join(func.get('output', [])) if isinstance(func.get('output'), list) else func.get('output', ''),
                            'roles': ', '.join(func.get('user_roles', [])) if isinstance(func.get('user_roles'), list) else func.get('user_roles', '')
                        }
                        func_idx += 1
        
        return srs_functions
    
    def _convert_nested(self, node: Dict, idx: int) -> OrderedDict:
        """递归转换嵌套结构"""
        result = OrderedDict()
        
        for key, value in node.items():
            if isinstance(value, dict) and 'description' in value:
                # 这是一个功能点
                result[key] = {
                    'intro': value.get('description', ''),
                    'input': ', '.join(value.get('input', [])) if isinstance(value.get('input'), list) else value.get('input', ''),
                    'process': ', '.join(value.get('process', [])) if isinstance(value.get('process'), list) else value.get('process', ''),
                    'output': ', '.join(value.get('output', [])) if isinstance(value.get('output'), list) else value.get('output', ''),
                    'roles': ', '.join(value.get('user_roles', [])) if isinstance(value.get('user_roles'), list) else value.get('user_roles', '')
                }
            elif isinstance(value, dict):
                # 继续递归
                result[key] = self._convert_nested(value, idx)
            elif isinstance(value, list):
                # 功能列表
                result[key] = OrderedDict()
                for item in value:
                    if isinstance(item, dict):
                        func_name = item.get('name', f'功能{idx}')
                        result[key][func_name] = {
                            'intro': item.get('description', ''),
                            'input': ', '.join(item.get('input', [])) if isinstance(item.get('input'), list) else item.get('input', ''),
                            'process': ', '.join(item.get('process', [])) if isinstance(item.get('process'), list) else item.get('process', ''),
                            'output': ', '.join(item.get('output', [])) if isinstance(item.get('output'), list) else item.get('output', ''),
                            'roles': ', '.join(item.get('user_roles', [])) if isinstance(item.get('user_roles'), list) else item.get('user_roles', '')
                        }
                        idx += 1
        
        return result
    
    def get_business_flow_markdown(self, analysis_result: Dict[str, Any]) -> str:
        """
        获取业务流程分析的 Markdown 内容
        
        Args:
            analysis_result: requirement-analyzer 的分析结果
        
        Returns:
            业务流程的 Markdown 文本
        """
        flow_data = analysis_result.get('business_flow')
        
        if not flow_data:
            return ""
        
        # 使用 FlowAnalyzer 生成 Markdown
        flow_analyzer = FlowAnalyzer()
        return flow_analyzer.generate_state_diagram(flow_data)


# 便捷函数
def analyze_requirements_for_srs(
    input_path: str,
    project_name: str = "",
    llm_callback: Optional[Callable] = None
) -> Dict[str, Any]:
    """
    便捷函数：分析需求并转换为 SRS 格式
    
    Args:
        input_path: 输入文件或目录路径
        project_name: 项目名称
        llm_callback: LLM 回调函数
    
    Returns:
        包含 SRS 格式功能需求的字典
    """
    bridge = RequirementAnalyzerBridge(llm_callback)
    
    path = Path(input_path)
    
    if path.is_file():
        result = bridge.analyze_document(str(path), project_name)
    elif path.is_dir():
        result = bridge.analyze_directory(str(path), project_name)
    else:
        print(f"[错误] 路径不存在: {input_path}")
        return {'has_analysis': False}
    
    # 转换为 SRS 格式
    if result['has_analysis']:
        result['srs_functions'] = bridge.convert_to_srs_format(result)
        result['business_flow_markdown'] = bridge.get_business_flow_markdown(result)
    
    return result
