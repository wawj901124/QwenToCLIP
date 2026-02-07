"""
Qwen3-VL-Instruct转CLIP文本节点（修复类型匹配）
"""
import comfy.sd
import comfy.utils

class QwenToCLIPText:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                # 改为STRING类型，与Qwen节点的“字符串”端口类型完全匹配
                "qwen_text_input": ("STRING", {}),
            },
            "optional": {
                "list_index": ("INT", {"default": 0, "min": 0, "max": 100}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("clip_text_output",)
    FUNCTION = "convert_text"
    CATEGORY = "文本处理/Qwen转换"

    def convert_text(self, qwen_text_input, list_index=0):
        final_text = ""
        # 处理Qwen可能输出的“单元素字符串列表”（实际是字符串包裹的列表）
        if isinstance(qwen_text_input, str):
            # 尝试解析字符串格式的列表（比如Qwen输出的是"['提示词']"）
            try:
                import ast
                parsed_list = ast.literal_eval(qwen_text_input)
                if isinstance(parsed_list, list) and len(parsed_list) > list_index:
                    final_text = parsed_list[list_index]
                else:
                    final_text = qwen_text_input
            except:
                # 解析失败则直接用原字符串
                final_text = qwen_text_input
        else:
            final_text = str(qwen_text_input)
        
        return (final_text,)

NODE_CLASS_MAPPINGS = {
    "QwenToCLIPText": QwenToCLIPText
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "QwenToCLIPText": "Qwen转CLIP文本"
}