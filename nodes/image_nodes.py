"""ComfyUI-QuickUseTools 图像处理节点

此模块包含所有图像处理相关的自定义节点。
"""

from typing import Any, Dict, Tuple

import torch


class QuickImageResize:
    """快速图像尺寸调整节点

    此节点提供快速的图像尺寸调整功能，支持多种插值模式。
    """

    CATEGORY = "quicktools/image"
    FUNCTION = "resize"
    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("image",)

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Dict[str, Any]]:
        return {
            "required": {
                "image": ("IMAGE",),
                "width": (
                    "INT",
                    {
                        "default": 512,
                        "min": 64,
                        "max": 4096,
                        "step": 64,
                    },
                ),
                "height": (
                    "INT",
                    {
                        "default": 512,
                        "min": 64,
                        "max": 4096,
                        "step": 64,
                    },
                ),
                "mode": (["bilinear", "nearest", "bicubic", "area"],),
            },
            "optional": {
                "maintain_aspect": ("BOOLEAN", {"default": True}),
            },
        }

    def resize(
        self,
        image: torch.Tensor,
        width: int,
        height: int,
        mode: str,
        maintain_aspect: bool = True,
    ) -> Tuple[torch.Tensor]:
        """调整图像尺寸

        Args:
            image: 输入图像 tensor [B, H, W, C]
            width: 目标宽度
            height: 目标高度
            mode: 插值模式
            maintain_aspect: 是否保持宽高比

        Returns:
            调整后的图像 tensor [B, H', W', C]
        """
        # 计算实际输出尺寸
        if maintain_aspect:
            batch, h, w, channels = image.shape
            aspect_ratio = w / h

            if aspect_ratio > width / height:
                # 以宽度为准
                new_width = width
                new_height = int(width / aspect_ratio)
            else:
                # 以高度为准
                new_height = height
                new_width = int(height * aspect_ratio)

            # 确保尺寸是 8 的倍数（某些模型要求）
            new_width = ((new_width + 7) // 8) * 8
            new_height = ((new_height + 7) // 8) * 8
        else:
            new_width = width
            new_height = height

        # 执行调整大小
        result = self._resize_tensor(image, new_width, new_height, mode)
        return (result,)

    def _resize_tensor(
        self,
        image: torch.Tensor,
        width: int,
        height: int,
        mode: str,
    ) -> torch.Tensor:
        """执行 tensor 调整大小（私有方法，便于测试）

        Args:
            image: 输入图像 [B, H, W, C]
            width: 目标宽度
            height: 目标高度
            mode: 插值模式

        Returns:
            调整后的图像
        """
        # 转换为 [B, C, H, W] 格式用于插值

        # 转换为 [B, C, H, W] 格式用于插值
        image_permuted = image.permute(0, 3, 1, 2).float()

        # 使用 torch.nn.functional.interpolate 进行插值
        mode_map = {
            "bilinear": "bilinear",
            "nearest": "nearest",
            "bicubic": "bicubic",
            "area": "area",
        }

        # 只有 bilinear 和 bicubic 模式支持 align_corners
        align_corners = None
        if mode in ("bilinear", "bicubic"):
            align_corners = False

        interpolated = torch.nn.functional.interpolate(
            image_permuted,
            size=(height, width),
            mode=mode_map.get(mode, "bilinear"),
            align_corners=align_corners,
        )

        # 转换回 [B, H, W, C] 格式
        result = interpolated.permute(0, 2, 3, 1)

        return result
