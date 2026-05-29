"""Pytest 项目根目录配置

此文件在项目根目录，用于在测试开始前设置必要的 mocks，
避免项目 __init__.py 中的相对导入导致 ImportError。
"""

import sys
from unittest.mock import MagicMock

# 必须在导入任何其他模块之前设置 mocks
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
