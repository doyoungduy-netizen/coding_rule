# -*- coding: utf-8 -*-
"""
功能需求智能分析器
==================
自动从需求文本中提取功能点，并按用户角色/业务领域进行分类
"""

import re
from collections import OrderedDict, defaultdict
from typing import List, Dict, Tuple, Optional


class FunctionRequirementAnalyzer:
    """功能需求智能分析器 - 基于内容自适应分析"""
    
    # 基础功能关键词（用于识别功能描述）
    FUNCTION_INDICATORS = [
        "应", "应该", "需", "需要", "必须", "须", "要", "支持", "提供",
        "实现", "具备", "具有", "可", "能够", "可以", "完成", "进行"
    ]
    
    # 输入/处理/输出关键词（通用）
    IO_KEYWORDS = {
        "input": ["输入", "录入", "填写", "提交", "上传", "导入", "提供", "采集", "接收"],
        "process": ["处理", "计算", "验证", "校验", "审核", "分析", "比对", "匹配", "审批", "核查"],
        "output": ["输出", "显示", "展示", "返回", "生成", "导出", "下载", "打印", "反馈", "推送"],
    }
    
    # 常见业务动词（用于提取功能名称）
    ACTION_VERBS = [
        "查询", "统计", "分析", "管理", "审核", "审批", "预警", "监控", 
        "申请", "提交", "录入", "导出", "导入", "同步", "推送", "核验", 
        "比对", "识别", "生成", "反馈", "配置", "维护", "备份", "恢复"
    ]
    
    def __init__(self, llm_callback=None):
        self.functions = []
        self.classified_functions = OrderedDict()
        self.llm_callback = llm_callback
    
    def set_llm_callback(self, callback):
        """设置LLM回调函数"""
        self.llm_callback = callback
    
    def analyze(self, text: str, use_llm_classification: bool = True) -> OrderedDict:
        """
        分析需求文本，提取并分类功能需求
        
        Args:
            text: 需求文本内容
            use_llm_classification: 是否使用LLM进行智能分类
            
        Returns:
            按分类组织的功能需求字典
        """
        # 步骤1：提取功能点
        self.functions = self._extract_functions(text)
        
        # 步骤2：分类功能点
        if use_llm_classification and self.llm_callback:
            # 使用LLM智能分类
            from .llm_function_classifier import LLMFunctionClassifier
            classifier = LLMFunctionClassifier()
            self.classified_functions = classifier.classify(
                self.functions, 
                self.llm_callback
            )
        elif len(self.functions) >= 5:
            # 使用传统规则分类
            self.classified_functions = self._classify_functions(self.functions)
        else:
            # 功能点较少，直接按顺序列出
            self.classified_functions = OrderedDict()
            for i, func in enumerate(self.functions, 1):
                func_name = func.get('name', f'功能{i}')
                self.classified_functions[func_name] = {
                    "intro": func.get('description', ''),
                    "inputs": func.get('inputs', ['[待补充]']),
                    "processes": func.get('processes', ['[待补充]']),
                    "outputs": func.get('outputs', ['[待补充]']),
                }
        
        return self.classified_functions
    
    def _extract_functions(self, text: str) -> List[Dict]:
        """从文本中提取功能点"""
        functions = []
        
        # 清理文本
        text = self._clean_text(text)
        
        # 按句子分割
        sentences = re.split(r'[。；;\n]+', text)
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence or len(sentence) < 10:
                continue
            
            # 检查是否是功能描述
            func_info = self._parse_function_sentence(sentence)
            if func_info:
                functions.append(func_info)
        
        # 如果没有提取到功能点，尝试按段落提取
        if not functions:
            functions = self._extract_from_paragraphs(text)
        
        return functions
    
    def _clean_text(self, text: str) -> str:
        """清理文本"""
        # 移除多余空白
        text = re.sub(r'\s+', ' ', text)
        # 移除特殊字符
        text = re.sub(r'[\x00-\x08\x0b-\x0c\x0e-\x1f]', '', text)
        return text.strip()
    
    def _parse_function_sentence(self, sentence: str) -> Optional[Dict]:
        """解析单个句子，提取功能信息 - 基于内容自适应"""
        # 检查是否包含功能描述特征
        has_indicator = any(kw in sentence for kw in self.FUNCTION_INDICATORS)
        
        # 检查是否包含业务动词
        has_action = any(verb in sentence for verb in self.ACTION_VERBS)
        
        # 必须包含功能指示词或业务动词
        if not (has_indicator or has_action):
            return None
        
        # 过滤掉非功能描述的句子（如纯说明性文字）
        if len(sentence) < 10 or len(sentence) > 200:
            return None
        
        # 提取功能名称（通常是动词+名词）
        func_name = self._extract_function_name(sentence)
        
        # 识别用户角色
        user_roles = self._identify_user_roles(sentence)
        
        # 识别业务领域
        business_domain = self._identify_business_domain(sentence)
        
        # 识别输入/处理/输出
        io_info = self._identify_io(sentence)
        
        return {
            "name": func_name,
            "description": sentence,
            "user_roles": user_roles,
            "business_domain": business_domain,
            "inputs": io_info["inputs"],
            "processes": io_info["processes"],
            "outputs": io_info["outputs"],
        }
    
    def _extract_function_name(self, sentence: str) -> str:
        """提取功能名称 - 改进版，生成更清晰的名称"""
        # 清理句子
        sentence = sentence.strip()
        
        # 尝试匹配"动词+名词"模式
        patterns = [
            # 支持/提供/实现 + 功能名称
            r'(?:支持|提供|实现|具备|具有|可|能够|可以)(\S{2,15})(?:功能|服务|模块|能力)?',
            # 应/需/必须 + 功能名称
            r'(?:应|应该|需|需要|必须|须|要)(\S{2,15})(?:功能|服务|模块|能力)?',
            # 功能/模块/服务 关键词
            r'(\S{2,10})(?:功能|模块|服务)',
            # 动词 + 业务对象
            r'(查询|统计|分析|管理|审核|审批|预警|监控|申请|提交|录入|导出|导入|同步|推送|核验|比对)(\S{2,10})',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, sentence)
            if match:
                if len(match.groups()) == 2:
                    # 匹配到动词+业务对象模式
                    name = match.group(1) + match.group(2)
                else:
                    name = match.group(1).strip()
                
                # 清理名称
                name = re.sub(r'[，。；、！？\s]', '', name)
                if 2 <= len(name) <= 20:
                    return name
        
        # 提取核心关键词作为名称
        keywords = re.findall(r'[\u4e00-\u9fa5]{2,8}', sentence)
        if keywords:
            # 取前2-3个关键词组合
            name = ''.join(keywords[:2])
            if len(name) <= 20:
                return name
        
        # 最后默认取前10个字符
        clean = re.sub(r'[^\u4e00-\u9fa5a-zA-Z0-9]', '', sentence)
        return clean[:10] if len(clean) > 10 else clean
    
    def _identify_user_roles(self, sentence: str) -> List[str]:
        """从句子中自动识别用户角色 - 基于内容自适应"""
        roles = []
        
        # 常见角色模式（通用）
        role_patterns = [
            r'(用户|客户|会员|员工|管理员|操作员|审核员|审批员|业务人员|工作人员)',
            r'(申请人|经办人|负责人|主管|领导|决策人)',
            r'(学生|教师|医生|患者|商家|供应商|消费者)',
            r'(系统|平台|软件|程序|模块)',
        ]
        
        for pattern in role_patterns:
            matches = re.findall(pattern, sentence)
            roles.extend(matches)
        
        # 去重
        roles = list(set(roles))
        
        return roles if roles else ["系统"]
    
    def _identify_business_domain(self, sentence: str) -> str:
        """从句子中自动识别业务领域 - 基于内容自适应"""
        # 使用更严格的模式匹配核心业务概念
        # 优先匹配：动词 + 业务对象（2-4字）
        domain_patterns = [
            # 核心业务模式：动词 + 名词
            r'(查询|统计|分析|审核|审批|预警|监控|申请|提交|导入|导出|同步|备份|管理|核验|比对)([\u4e00-\u9fa5]{2,4})(?:功能|服务|模块|业务)',
            r'(查询|统计|分析|审核|审批|预警|监控|申请|提交|导入|导出|同步|备份|管理|核验|比对)([\u4e00-\u9fa5]{2,4})',
            # 业务对象 + 管理/服务
            r'([\u4e00-\u9fa5]{2,4})(?:管理|服务|处理|功能)',
        ]
        
        candidates = []
        for pattern in domain_patterns:
            matches = re.findall(pattern, sentence)
            for match in matches:
                if isinstance(match, tuple):
                    # 组合动词和名词
                    domain = ''.join(match)
                else:
                    domain = match
                # 过滤掉太短或太长的
                if 4 <= len(domain) <= 10:
                    candidates.append(domain)
        
        # 如果没有匹配到，使用默认分类
        if not candidates:
            # 尝试提取核心动词作为领域
            for verb in self.ACTION_VERBS:
                if verb in sentence:
                    return f"{verb}管理"
            return "其他"
        
        # 返回最常见的候选
        from collections import Counter
        most_common = Counter(candidates).most_common(1)[0][0]
        return most_common
    
    def _identify_io(self, sentence: str) -> Dict:
        """识别输入/处理/输出"""
        io_info = {"inputs": [], "processes": [], "outputs": []}
        
        # 识别输入
        for kw in self.IO_KEYWORDS["input"]:
            if kw in sentence:
                io_info["inputs"].append(kw)
                break
        
        # 识别处理
        for kw in self.IO_KEYWORDS["process"]:
            if kw in sentence:
                io_info["processes"].append(kw)
                break
        
        # 识别输出
        for kw in self.IO_KEYWORDS["output"]:
            if kw in sentence:
                io_info["outputs"].append(kw)
                break
        
        return io_info
    
    def _extract_from_paragraphs(self, text: str) -> List[Dict]:
        """按段落提取功能点"""
        functions = []
        paragraphs = re.split(r'\n\s*\n', text)
        
        for para in paragraphs:
            para = para.strip()
            if len(para) < 20:
                continue
            
            # 提取第一行作为功能名称
            lines = para.split('\n')
            func_name = lines[0].strip()[:20]
            
            functions.append({
                "name": func_name,
                "description": para,
                "user_roles": self._identify_user_roles(para),
                "business_domain": self._identify_business_domain(para),
                "inputs": [],
                "processes": [],
                "outputs": [],
            })
        
        return functions
    
    def _classify_functions(self, functions: List[Dict]) -> OrderedDict:
        """对功能点进行分类 - 基于内容自适应分组"""
        # 按业务领域分组（领域是从内容中动态识别的）
        domain_groups = defaultdict(list)
        for func in functions:
            domain = func.get("business_domain", "其他")
            domain_groups[domain].append(func)
        
        # 构建分类结果
        classified = OrderedDict()
        
        # 按功能数量排序领域（功能多的优先）
        sorted_domains = sorted(domain_groups.keys(), 
                               key=lambda x: len(domain_groups[x]), 
                               reverse=True)
        
        for domain in sorted_domains:
            funcs = domain_groups[domain]
            
            # 如果该领域功能数量>=2，创建模块
            if len(funcs) >= 2 and domain != "其他":
                # 创建模块，包含子功能
                module_name = f"{domain}模块" if not domain.endswith("模块") else domain
                classified[module_name] = OrderedDict()
                
                for i, func in enumerate(funcs, 1):
                    # 生成规范的功能名称
                    func_name = self._generate_function_name(func, i, domain)
                    
                    classified[module_name][func_name] = {
                        "intro": func["description"],
                        "inputs": func["inputs"] if func["inputs"] else ["[待补充]"],
                        "processes": func["processes"] if func["processes"] else ["[待补充]"],
                        "outputs": func["outputs"] if func["outputs"] else ["[待补充]"],
                    }
            else:
                # 功能数量少或者是"其他"类别，直接列出
                for i, func in enumerate(funcs, 1):
                    func_name = self._generate_function_name(func, i, domain)
                    
                    classified[func_name] = {
                        "intro": func["description"],
                        "inputs": func["inputs"] if func["inputs"] else ["[待补充]"],
                        "processes": func["processes"] if func["processes"] else ["[待补充]"],
                        "outputs": func["outputs"] if func["outputs"] else ["[待补充]"],
                    }
        
        return classified
    
    def _generate_function_name(self, func: Dict, index: int, domain: str) -> str:
        """生成规范的功能名称"""
        # 尝试从描述中提取核心动作和对象
        desc = func.get("description", "")
        
        # 提取动词
        action_patterns = [
            r'(查询|统计|分析|管理|审核|审批|预警|监控|申请|提交|录入|导出|导入|同步|推送|核验|比对|识别|生成|推送|反馈)',
        ]
        
        action = ""
        for pattern in action_patterns:
            match = re.search(pattern, desc)
            if match:
                action = match.group(1)
                break
        
        # 提取对象（业务关键词）
        object_keywords = {
            "申请管理": ["申请", "提交", "填报", "录入", "材料"],
            "审核审批": ["审核", "审批", "核查", "审查"],
            "查询统计": ["查询", "统计", "检索", "查找"],
            "预警监控": ["预警", "监控", "监测", "告警"],
            "数据管理": ["数据", "信息", "档案", "记录"],
        }
        
        obj = ""
        keywords = object_keywords.get(domain, [])
        for kw in keywords:
            if kw in desc:
                obj = kw
                break
        
        # 组合名称
        if action and obj:
            name = f"{action}{obj}"
        elif action:
            name = f"{action}功能"
        elif obj:
            name = f"{obj}管理"
        else:
            # 从原始名称清理
            raw_name = func.get("name", "")
            name = re.sub(r'[^\u4e00-\u9fa5]', '', raw_name)[:6]
            if len(name) < 2:
                name = f"{domain}{index}"
        
        return name if len(name) >= 2 else f"功能{index}"
    
    def get_summary(self) -> str:
        """获取分析摘要"""
        if not self.functions:
            return "未识别到功能需求"
        
        summary = f"共识别 {len(self.functions)} 个功能点\n"
        
        # 统计用户角色
        role_count = defaultdict(int)
        for func in self.functions:
            for role in func.get("user_roles", []):
                role_count[role] += 1
        
        if role_count:
            summary += "涉及用户角色：" + ", ".join([f"{r}({c})" for r, c in role_count.items()]) + "\n"
        
        # 统计业务领域
        domain_count = defaultdict(int)
        for func in self.functions:
            domain = func.get("business_domain", "其他")
            domain_count[domain] += 1
        
        if domain_count:
            summary += "业务领域分布：" + ", ".join([f"{d}({c})" for d, c in domain_count.items()])
        
        return summary


# 便捷函数
def analyze_functions(text: str) -> OrderedDict:
    """分析功能需求的便捷函数"""
    analyzer = FunctionRequirementAnalyzer()
    return analyzer.analyze(text)


if __name__ == "__main__":
    # 测试
    test_text = """
    系统应支持申请人在线提交低保申请，填写基本信息并上传相关证明材料。
    工作人员需要对申请材料进行审核，核查申请人资格并作出审批决定。
    系统应提供查询功能，支持按姓名、身份证号等条件查询申请记录。
    管理员可以配置系统参数，设置审核流程和预警规则。
    系统应自动统计各类申请数据，生成报表供领导决策参考。
    """
    
    analyzer = FunctionRequirementAnalyzer()
    result = analyzer.analyze(test_text)
    print(analyzer.get_summary())
    print("\n功能分类结果：")
    for key, value in result.items():
        print(f"\n{key}:")
        if isinstance(value, dict) and "intro" in value:
            print(f"  - {value['intro'][:50]}...")
        elif isinstance(value, OrderedDict):
            for sub_key, sub_value in value.items():
                print(f"  - {sub_key}: {sub_value['intro'][:30]}...")
