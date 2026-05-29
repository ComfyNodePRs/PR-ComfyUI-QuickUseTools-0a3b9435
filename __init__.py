"""ComfyUI-QuickUseTools

一个用于 ComfyUI 的快速工具自定义节点集合。
专注于图像处理和工作流自动化。
"""

try:
    from .nodes import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS
except ImportError:
    # 测试环境或缺少依赖时，提供空的映射
    NODE_CLASS_MAPPINGS = {}
    NODE_DISPLAY_NAME_MAPPINGS = {}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']

# 前端扩展目录（可选，如需要可取消注释）
# WEB_DIRECTORY = "./web/js"
