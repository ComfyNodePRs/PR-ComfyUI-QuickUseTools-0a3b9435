"""ComfyUI-QuickUseTools 工作流工具节点

此模块包含所有工作流自动化相关的自定义节点。
"""

from typing import Any, Dict, Tuple


class QuickBatchProcess:
    """批处理工具节点

    此节点将多个输入合并为一个批次，便于批量处理。
    """

    CATEGORY = "quicktools/workflow"
    FUNCTION = "process"
    RETURN_TYPES = ("IMAGE", "INT")
    RETURN_NAMES = ("images", "count")

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Dict[str, Any]]:
        return {
            "required": {
                "image1": ("IMAGE",),
                "image2": ("IMAGE",),
                "mode": (["stack", "list"],),
            },
            "optional": {
                "image3": ("IMAGE",),
                "image4": ("IMAGE",),
            },
        }

    def process(
        self,
        image1: Any,
        image2: Any,
        mode: str,
        image3: Any = None,
        image4: Any = None,
    ) -> Tuple[Any, int]:
        """处理批量输入

        Args:
            image1: 第一个图像
            image2: 第二个图像
            mode: 处理模式 (stack=堆叠为批次, list=保持列表)
            image3: 可选第三个图像
            image4: 可选第四个图像

        Returns:
            (处理后的图像, 数量)
        """
        # 收集所有非空图像
        images = [img for img in [image1, image2, image3, image4] if img is not None]

        if mode == "stack":
            # 堆叠为批次
            import torch

            result = torch.cat(images, dim=0)
        else:
            # 返回第一个图像作为示例
            result = images[0]

        return (result, len(images))


class QuickConditionalRoute:
    """条件路由节点

    根据条件将输入路由到不同的输出。
    """

    CATEGORY = "quicktools/workflow"
    FUNCTION = "route"
    RETURN_TYPES = ("*", "*")
    RETURN_NAMES = ("output_a", "output_b")

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Dict[str, Any]]:
        return {
            "required": {
                "input_data": ("*",),
                "condition": ("BOOLEAN", {"default": True}),
            },
        }

    def route(
        self,
        input_data: Any,
        condition: bool,
    ) -> Tuple[Any, Any]:
        """根据条件路由数据

        Args:
            input_data: 输入数据（任意类型）
            condition: 路由条件

        Returns:
            (output_a, output_b) - 根据条件，一个输出是数据，另一个是 None
        """
        if condition:
            return (input_data, None)
        else:
            return (None, input_data)
