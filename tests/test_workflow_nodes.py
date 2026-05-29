"""工作流工具节点测试

此模块包含所有工作流自动化相关节点的单元测试。
"""

import pytest
import torch

from nodes.workflow_nodes import QuickBatchProcess, QuickConditionalRoute


class TestQuickBatchProcess:
    """测试 QuickBatchProcess 节点"""

    def test_input_types(self):
        """测试 INPUT_TYPES 定义正确"""
        types = QuickBatchProcess.INPUT_TYPES()
        assert "required" in types
        assert "image1" in types["required"]
        assert "image2" in types["required"]
        assert "mode" in types["required"]
        assert "image3" in types["optional"]

    def test_batch_process_stack(self, sample_image):
        """测试堆叠模式"""
        node = QuickBatchProcess()
        img2 = sample_image.clone()

        result, count = node.process(sample_image, img2, mode="stack")

        assert count == 2
        assert result.shape[0] == 2  # 批次大小为 2

    def test_batch_process_list(self, sample_image):
        """测试列表模式"""
        node = QuickBatchProcess()
        img2 = sample_image.clone()

        result, count = node.process(sample_image, img2, mode="list")

        assert count == 2
        assert result.shape[0] == 1  # 列表模式返回第一个

    def test_batch_process_with_optional(self, sample_image):
        """测试带可选图像"""
        node = QuickBatchProcess()
        img2 = sample_image.clone()
        img3 = sample_image.clone()

        result, count = node.process(sample_image, img2, mode="stack", image3=img3)

        assert count == 3
        assert result.shape[0] == 3

    def test_batch_process_missing_optional(self, sample_image):
        """测试缺少可选图像"""
        node = QuickBatchProcess()
        img2 = sample_image.clone()

        result, count = node.process(sample_image, img2, mode="stack", image3=None, image4=None)

        assert count == 2
        assert result.shape[0] == 2

    def test_category(self):
        """测试节点分类正确"""
        assert QuickBatchProcess.CATEGORY == "quicktools/workflow"


class TestQuickConditionalRoute:
    """测试 QuickConditionalRoute 节点"""

    def test_input_types(self):
        """测试 INPUT_TYPES 定义正确"""
        types = QuickConditionalRoute.INPUT_TYPES()
        assert "required" in types
        assert "input_data" in types["required"]
        assert "condition" in types["required"]

    def test_route_true(self):
        """测试条件为 True 时的路由"""
        node = QuickConditionalRoute()
        test_data = {"key": "value"}

        output_a, output_b = node.route(test_data, condition=True)

        assert output_a == test_data
        assert output_b is None

    def test_route_false(self):
        """测试条件为 False 时的路由"""
        node = QuickConditionalRoute()
        test_data = {"key": "value"}

        output_a, output_b = node.route(test_data, condition=False)

        assert output_a is None
        assert output_b == test_data

    def test_route_with_tensor(self, sample_image):
        """测试使用 tensor 路由"""
        node = QuickConditionalRoute()

        output_a, output_b = node.route(sample_image, condition=True)

        assert output_a is sample_image
        assert output_b is None

    def test_category(self):
        """测试节点分类正确"""
        assert QuickConditionalRoute.CATEGORY == "quicktools/workflow"


class TestWorkflowNodeTemplate:
    """工作流节点测试模板（保留用于文档）"""

    pass
