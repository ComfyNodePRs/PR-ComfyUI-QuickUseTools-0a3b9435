"""ComfyUI-QuickUseTools 节点模块

此模块包含所有自定义节点的映射定义。
"""

try:
    from .image_nodes import QuickImageResize  # type: ignore
    from .workflow_nodes import *  # type: ignore
except ImportError:
    # 测试环境或缺少依赖时，忽略导入错误
    QuickImageResize = None

# 节点类映射 - ComfyUI 使用此映射加载节点
NODE_CLASS_MAPPINGS = {
    # 图像处理节点
    "QuickImageResize": QuickImageResize,
    # 工作流工具节点将在 workflow_nodes.py 中定义后添加
}

# 节点显示名称映射（可选）
NODE_DISPLAY_NAME_MAPPINGS = {
    "QuickImageResize": "Quick Image Resize ✂️",
}
