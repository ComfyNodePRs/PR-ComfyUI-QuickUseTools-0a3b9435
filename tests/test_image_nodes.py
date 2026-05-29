"""图像处理节点测试

此模块包含所有图像处理相关节点的单元测试。
"""

import pytest
import torch

from nodes.image_nodes import QuickImageResize


class TestQuickImageResize:
    """测试 QuickImageResize 节点"""

    def test_input_types(self):
        """测试 INPUT_TYPES 定义正确"""
        types = QuickImageResize.INPUT_TYPES()
        assert "required" in types
        assert "image" in types["required"]
        assert "width" in types["required"]
        assert "height" in types["required"]
        assert "mode" in types["required"]
        assert "maintain_aspect" in types["optional"]

    def test_resize_basic(self, sample_image):
        """测试基本调整大小功能"""
        node = QuickImageResize()
        result = node.resize(sample_image, 256, 256, "bilinear", maintain_aspect=False)

        assert isinstance(result, tuple)
        assert len(result) == 1
        assert result[0].shape == (1, 256, 256, 3)

    def test_resize_maintain_aspect(self, sample_image):
        """测试保持宽高比"""
        node = QuickImageResize()
        # 512x512 图像调整到 256x512，应保持正方形
        result = node.resize(sample_image, 256, 512, "bilinear", maintain_aspect=True)

        # 由于原图是正方形，结果应该也是正方形
        h, w = result[0].shape[1:3]
        assert h == w

    @pytest.mark.parametrize("mode", ["bilinear", "nearest", "bicubic", "area"])
    def test_resize_modes(self, sample_image, mode):
        """测试不同插值模式"""
        node = QuickImageResize()
        result = node.resize(sample_image, 128, 128, mode, maintain_aspect=False)
        assert result[0].shape[1:3] == (128, 128)

    def test_resize_batch(self, sample_batch_images):
        """测试批量图像处理"""
        node = QuickImageResize()
        result = node.resize(sample_batch_images, 256, 256, "bilinear", maintain_aspect=False)

        assert result[0].shape[0] == 4  # 保持批次大小
        assert result[0].shape[1:3] == (256, 256)

    def test_resize_small_input(self, sample_small_image):
        """测试小尺寸图像输入"""
        node = QuickImageResize()
        result = node.resize(sample_small_image, 128, 128, "bilinear", maintain_aspect=False)

        assert result[0].shape == (1, 128, 128, 3)

    def test_category(self):
        """测试节点分类正确"""
        assert QuickImageResize.CATEGORY == "quicktools/image"

    def test_return_types(self):
        """测试返回类型定义正确"""
        assert QuickImageResize.RETURN_TYPES == ("IMAGE",)
        assert QuickImageResize.RETURN_NAMES == ("image",)


class TestImageNodeTemplate:
    """图像节点测试模板（保留用于文档）"""

    pass
