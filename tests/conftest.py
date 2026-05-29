"""Pytest 配置和共享 fixtures

此模块提供 pytest 配置和测试用的 fixtures，
支持在无 ComfyUI 环境下运行离线测试。
"""

import pytest
import torch
from unittest.mock import MagicMock
import sys


def pytest_configure(config):
    """Pytest 初始化钩子

    在测试开始前设置所有必要的 mocks，
    避免导入时的 ImportError。

    Args:
        config: pytest 配置对象（保留以符合 hook 签名）
    """
    # 访问 config 以消除未使用参数警告
    _ = config
    # 继续设置 mocks
    # Mock nodes 模块（ComfyUI 内置节点）
    if 'nodes' not in sys.modules:
        mock_nodes = MagicMock()
        mock_nodes.MAX_RESOLUTION = 8192
        sys.modules['nodes'] = mock_nodes

    # Mock comfy 模块（ComfyUI 核心模块）
    if 'comfy' not in sys.modules:
        sys.modules['comfy'] = MagicMock()
        sys.modules['comfy.model_management'] = MagicMock()
        sys.modules['comfy.sd'] = MagicMock()
        sys.modules['comfy_extras'] = MagicMock()
        sys.modules['comfy_extras.nodes_nodes'] = MagicMock()


@pytest.fixture(scope="session")
def mock_comfy_env():
    """Mock ComfyUI 全局环境用于离线测试

    此 fixture 在整个测试会话期间 Mock 掉 ComfyUI 的特定模块，
    使得测试可以在没有 ComfyUI 环境的情况下运行。
    """
    mocks = {}

    # Mock nodes 模块（ComfyUI 内置节点）
    mock_nodes = MagicMock()
    mock_nodes.MAX_RESOLUTION = 8192
    sys.modules['nodes'] = mock_nodes
    mocks['nodes'] = mock_nodes

    # Mock comfy 模块（ComfyUI 核心模块）
    mock_comfy = MagicMock()
    sys.modules['comfy'] = mock_comfy
    sys.modules['comfy.model_management'] = MagicMock()
    sys.modules['comfy.sd'] = MagicMock()
    sys.modules['comfy_extras'] = MagicMock()
    sys.modules['comfy_extras.nodes_nodes'] = MagicMock()
    mocks['comfy'] = mock_comfy

    yield mocks

    # 清理：测试结束后移除 mocks
    for mod in list(mocks.keys()):
        if mod in sys.modules:
            del sys.modules[mod]


@pytest.fixture
def sample_image():
    """创建示例图像 tensor

    返回形状为 [1, 512, 512, 3] 的随机图像，
    用于测试图像处理节点。
    """
    return torch.rand(1, 512, 512, 3)


@pytest.fixture
def sample_batch_images():
    """创建批量图像 tensor

    返回形状为 [4, 512, 512, 3] 的随机图像批次，
    用于测试批量处理功能。
    """
    return torch.rand(4, 512, 512, 3)


@pytest.fixture
def sample_small_image():
    """创建小尺寸示例图像

    返回形状为 [1, 64, 64, 3] 的随机图像，
    用于测试边界条件。
    """
    return torch.rand(1, 64, 64, 3)
