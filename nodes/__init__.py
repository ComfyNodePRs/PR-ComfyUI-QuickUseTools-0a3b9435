"""ComfyUI-QuickUseTools 节点模块

此模块包含所有自定义节点的映射定义。
"""

from .image_nodes import *  # type: ignore
from .workflow_nodes import *  # type: ignore

# 节点类映射 - ComfyUI 使用此映射加载节点
NODE_CLASS_MAPPINGS = {
    # 图像处理节点将在 image_nodes.py 中定义后添加
    # 工作流工具节点将在 workflow_nodes.py 中定义后添加
}

# 节点显示名称映射（可选）
NODE_DISPLAY_NAME_MAPPINGS = {
    # 如需自定义节点显示名称，在此添加
}
