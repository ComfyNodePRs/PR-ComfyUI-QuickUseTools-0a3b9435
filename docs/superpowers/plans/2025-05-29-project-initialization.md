# ComfyUI-QuickUseTools 项目初始化实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**目标:** 初始化 ComfyUI 自定义节点项目框架，包括目录结构、配置文件、节点模板、测试环境和文档。

**架构:** 单层扁平架构，节点按功能分类到 `nodes/image_nodes.py` 和 `nodes/workflow_nodes.py`，使用 uv 管理开发依赖，生成 requirements.txt 供 ComfyUI-Manager 使用，ruff 进行代码质量检查。

**技术栈:** Python 3.8+, uv, pytest, ruff, ComfyUI 节点 API

---

## Task 1: 初始化 uv 项目和基本配置

**文件:**
- 创建: `pyproject.toml`

- [ ] **Step 1: 创建 pyproject.toml 文件**

```toml
[project]
name = "ComfyUI-QuickUseTools"
version = "0.1.0"
description = "A collection of quick-use custom nodes for ComfyUI - image processing and workflow tools"
readme = "README.md"
requires-python = ">=3.8"
license = { file = "LICENSE" }
authors = [
    { name = "zhangrui" }
]

# 运行时依赖
dependencies = [
    "torch>=2.0.0",
    "numpy>=1.24.0",
]

# 开发依赖
[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-cov>=4.1.0",
    "pytest-mock>=3.11.0",
    "ruff>=0.1.0",
]

[project.urls]
Repository = "https://github.com/zhangrui/ComfyUI-QuickUseTools"

[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
where = ["."]
include = ["nodes*", "tests*"]

# Ruff 配置
[tool.ruff]
target-version = "py38"
line-length = 120
select = [
    "E",   # pycodestyle errors
    "W",   # pycodestyle warnings
    "F",   # pyflakes
    "I",   # isort
    "B",   # flake8-bugbear
    "C4",  # flake8-comprehensions
    "UP",  # pyupgrade
]
ignore = [
    "E501",  # line too long
    "B008",  # do not perform function calls in argument defaults
]

[tool.ruff.per-file-ignores]
"tests/*" = ["S101"]  # 允许测试中使用 assert

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
```

- [ ] **Step 2: 初始化 uv 项目**

```bash
uv init --lib
```

Expected: 创建 uv 项目结构，生成 `.python-version` 和 `uv.lock`

- [ ] **Step 3: 添加开发依赖**

```bash
uv add --dev pytest pytest-cov pytest-mock ruff
```

Expected: 开发依赖添加到 pyproject.toml

- [ ] **Step 4: 生成 requirements.txt**

```bash
uv pip compile pyproject.toml -o requirements.txt
```

Expected: `requirements.txt` 文件生成，仅包含运行时依赖

- [ ] **Step 5: 提交**

```bash
git add pyproject.toml requirements.txt .python-version uv.lock
git commit -m "feat: initialize uv project configuration

- Add pyproject.toml with project metadata
- Configure ruff for code quality
- Configure pytest for testing
- Generate requirements.txt for runtime dependencies

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 2: 创建项目目录结构

**文件:**
- 创建: `nodes/__init__.py`, `nodes/image_nodes.py`, `nodes/workflow_nodes.py`
- 创建: `tests/__init__.py`

- [ ] **Step 1: 创建 nodes 目录和 __init__.py**

```bash
mkdir -p nodes
touch nodes/__init__.py
```

写入 `nodes/__init__.py`:

```python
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
```

- [ ] **Step 2: 创建空的节点模板文件**

```bash
touch nodes/image_nodes.py
touch nodes/workflow_nodes.py
```

写入 `nodes/image_nodes.py`:

```python
"""ComfyUI-QuickUseTools 图像处理节点

此模块包含所有图像处理相关的自定义节点。
"""

# 节点类将在此定义
```

写入 `nodes/workflow_nodes.py`:

```python
"""ComfyUI-QuickUseTools 工作流工具节点

此模块包含所有工作流自动化相关的自定义节点。
"""

# 节点类将在此定义
```

- [ ] **Step 3: 创建 tests 目录**

```bash
mkdir -p tests
touch tests/__init__.py
```

写入 `tests/__init__.py`:

```python
"""ComfyUI-QuickUseTools 测试模块"""
```

- [ ] **Step 4: 提交**

```bash
git add nodes/ tests/
git commit -m "feat: create project directory structure

- Add nodes package with image and workflow modules
- Add tests package structure
- Set up node mapping infrastructure

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 3: 创建根目录 __init__.py

**文件:**
- 创建: `__init__.py`

- [ ] **Step 1: 创建根目录 __init__.py**

写入 `__init__.py`:

```python
"""ComfyUI-QuickUseTools

一个用于 ComfyUI 的快速工具自定义节点集合。
专注于图像处理和工作流自动化。
"""

from .nodes import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']

# 前端扩展目录（可选，如需要可取消注释）
# WEB_DIRECTORY = "./web/js"
```

- [ ] **Step 2: 提交**

```bash
git add __init__.py
git commit -m "feat: add root package __init__.py

- Export node mappings for ComfyUI
- Add WEB_DIRECTORY placeholder for frontend extensions

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 4: 配置测试环境和 fixtures

**文件:**
- 创建: `tests/conftest.py`

- [ ] **Step 1: 创建 conftest.py**

写入 `tests/conftest.py`:

```python
"""Pytest 配置和共享 fixtures

此模块提供 pytest 配置和测试用的 fixtures，
支持在无 ComfyUI 环境下运行离线测试。
"""

import pytest
import torch
from unittest.mock import MagicMock
import sys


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
```

- [ ] **Step 2: 运行测试验证 pytest 配置**

```bash
uv run pytest tests/ -v
```

Expected: 测试运行成功，即使没有测试文件也应该显示 "collected 0 items"

- [ ] **Step 3: 提交**

```bash
git add tests/conftest.py
git commit -m "feat: add pytest configuration and fixtures

- Mock ComfyUI environment for offline testing
- Add sample image fixtures for testing
- Configure pytest for node testing

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 5: 创建图像节点测试模板

**文件:**
- 创建: `tests/test_image_nodes.py`

- [ ] **Step 1: 创建图像节点测试文件**

写入 `tests/test_image_nodes.py`:

```python
"""图像处理节点测试

此模块包含所有图像处理相关节点的单元测试。
"""

import pytest
import torch


class TestImageNodeTemplate:
    """图像节点测试模板

    当添加新的图像节点时，参考此模板创建对应的测试类。
    测试应包括:
    - INPUT_TYPES 验证
    - 基本功能测试
    - 边界条件测试
    """

    def test_placeholder(self):
        """占位测试

        当添加第一个图像节点时，删除此类并创建实际的测试类。
        """
        pass


# 当添加图像节点时，按以下模式创建测试:
#
# class TestQuickImageResize:
#     """测试 QuickImageResize 节点"""
#
#     def test_input_types(self):
#         """测试 INPUT_TYPES 定义正确"""
#         from nodes.image_nodes import QuickImageResize
#         types = QuickImageResize.INPUT_TYPES()
#         assert 'required' in types
#         assert 'image' in types['required']
#
#     def test_resize_basic(self, sample_image):
#         """测试基本调整大小功能"""
#         from nodes.image_nodes import QuickImageResize
#         node = QuickImageResize()
#         result = node.resize(sample_image, 256, 256, "bilinear")
#         assert isinstance(result, tuple)
#         assert len(result) == 1
#         assert result[0].shape == (1, 256, 256, 3)
```

- [ ] **Step 2: 运行测试验证**

```bash
uv run pytest tests/test_image_nodes.py -v
```

Expected: 测试通过，显示 1 个 passed

- [ ] **Step 3: 提交**

```bash
git add tests/test_image_nodes.py
git commit -m "feat: add image node test template

- Create test template for image nodes
- Add documentation for writing node tests
- Include placeholder test for structure validation

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 6: 创建工作流节点测试模板

**文件:**
- 创建: `tests/test_workflow_nodes.py`

- [ ] **Step 1: 创建工作流节点测试文件**

写入 `tests/test_workflow_nodes.py`:

```python
"""工作流工具节点测试

此模块包含所有工作流自动化相关节点的单元测试。
"""

import pytest


class TestWorkflowNodeTemplate:
    """工作流节点测试模板

    当添加新的工作流工具节点时，参考此模板创建对应的测试类。
    测试应包括:
    - INPUT_TYPES 验证
    - 基本功能测试
    - 条件分支测试
    - 边界条件测试
    """

    def test_placeholder(self):
        """占位测试

        当添加第一个工作流节点时，删除此类并创建实际的测试类。
        """
        pass


# 当添加工作流节点时，按以下模式创建测试:
#
# class TestQuickBatchProcess:
#     """测试 QuickBatchProcess 节点"""
#
#     def test_input_types(self):
#         """测试 INPUT_TYPES 定义正确"""
#         from nodes.workflow_nodes import QuickBatchProcess
#         types = QuickBatchProcess.INPUT_TYPES()
#         assert 'required' in types
#
#     def test_batch_process(self):
#         """测试批处理功能"""
#         from nodes.workflow_nodes import QuickBatchProcess
#         node = QuickBatchProcess()
#         result = node.process(["item1", "item2", "item3"])
#         assert isinstance(result, tuple)
```

- [ ] **Step 2: 运行测试验证**

```bash
uv run pytest tests/test_workflow_nodes.py -v
```

Expected: 测试通过，显示 1 个 passed

- [ ] **Step 3: 提交**

```bash
git add tests/test_workflow_nodes.py
git commit -m "feat: add workflow node test template

- Create test template for workflow nodes
- Add documentation for writing workflow tests
- Include placeholder test for structure validation

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 7: 创建 ruff 配置文件

**文件:**
- 创建: `ruff.toml`

- [ ] **Step 1: 创建 ruff.toml**

写入 `ruff.toml`:

```toml
# Ruff 配置文件
# 更多配置选项: https://docs.astral.sh/ruff/settings/

# 目标 Python 版本
target-version = "py38"

# 行长度
line-length = 120

# 启用的规则集
select = [
    "E",   # pycodestyle errors
    "W",   # pycodestyle warnings
    "F",   # pyflakes
    "I",   # isort
    "B",   # flake8-bugbear
    "C4",  # flake8-comprehensions
    "UP",  # pyupgrade
]

# 忽略的规则
ignore = [
    "E501",  # line too long (由 formatter 处理)
    "B008",  # do not perform function calls in argument defaults
]

# 每文件忽略规则
[per-file-ignores]
"tests/*" = ["S101"]  # 允许测试中使用 assert
```

- [ ] **Step 2: 运行 ruff 检查**

```bash
uv run ruff check .
```

Expected: 显示当前文件的检查结果（应该没有错误，因为我们还没有实际的节点代码）

- [ ] **Step 3: 运行 ruff format**

```bash
uv run ruff format .
```

Expected: 格式化所有 Python 文件

- [ ] **Step 4: 提交**

```bash
git add ruff.toml
git commit -m "feat: add ruff configuration

- Configure ruff for code quality checks
- Set line length to 120
- Enable standard rule set

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 8: 创建 README.md

**文件:**
- 创建: `README.md`

- [ ] **Step 1: 创建 README.md**

写入 `README.md`:

```markdown
# ComfyUI-QuickUseTools

A collection of quick-use custom nodes for [ComfyUI](https://github.com/comfyanonymous/ComfyUI), focusing on image processing and workflow automation.

## Features

### Image Processing Nodes
- Coming soon...

### Workflow Tool Nodes
- Coming soon...

## Installation

### Via ComfyUI-Manager (Recommended)
1. Open ComfyUI-Manager
2. Search for "ComfyUI-QuickUseTools"
3. Click Install

### Manual Installation
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/zhangrui/ComfyUI-QuickUseTools.git
cd ComfyUI-QuickUseTools

# Install dependencies
pip install -r requirements.txt
```

## Requirements

- Python >= 3.8
- ComfyUI
- PyTorch >= 2.0.0
- NumPy >= 1.24.0

## Development

```bash
# Install development dependencies
uv sync --dev

# Run tests
uv run pytest

# Run linting
uv run ruff check .
```

## License

MIT License - see [LICENSE](LICENSE) file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
```

- [ ] **Step 2: 提交**

```bash
git add README.md
git commit -m "docs: add README.md

- Add project overview
- Document installation methods
- Include development setup instructions

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 9: 创建 LICENSE 文件

**文件:**
- 创建: `LICENSE`

- [ ] **Step 1: 创建 MIT LICENSE**

写入 `LICENSE`:

```
MIT License

Copyright (c) 2025 zhangrui

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

- [ ] **Step 2: 提交**

```bash
git add LICENSE
git commit -m "docs: add MIT License

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 10: 创建 .gitignore 文件

**文件:**
- 创建: `.gitignore`

- [ ] **Step 1: 创建 .gitignore**

写入 `.gitignore`:

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# Testing
.pytest_cache/
.coverage
htmlcov/
*.cover
.hypothesis/

# Virtual environments
.venv/
venv/
ENV/
env/

# uv
.uv/
.uv.lock

# Build
dist/
build/
*.egg-info/
*.egg

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db
desktop.ini

# ComfyUI specific
models/
input/
output/
temp/

# Logs
*.log
```

- [ ] **Step 2: 提交**

```bash
git add .gitignore
git commit -m "chore: add .gitignore

- Exclude Python cache and build artifacts
- Ignore test coverage and virtual environments
- Exclude IDE and OS specific files

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 11: 创建示例图像节点

**文件:**
- 修改: `nodes/image_nodes.py`
- 修改: `nodes/__init__.py`
- 修改: `tests/test_image_nodes.py`

- [ ] **Step 1: 在 image_nodes.py 中添加第一个图像节点**

追加到 `nodes/image_nodes.py`:

```python
import torch
from typing import Tuple, Dict, Any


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
        batch = image.shape[0]

        # 转换为 [B, C, H, W] 格式用于插值
        image_permuted = image.permute(0, 3, 1, 2).float()

        # 使用 torch.nn.functional.interpolate 进行插值
        mode_map = {
            "bilinear": "bilinear",
            "nearest": "nearest",
            "bicubic": "bicubic",
            "area": "area",
        }

        interpolated = torch.nn.functional.interpolate(
            image_permuted,
            size=(height, width),
            mode=mode_map.get(mode, "bilinear"),
            align_corners=False if mode != "nearest" else None,
        )

        # 转换回 [B, H, W, C] 格式
        result = interpolated.permute(0, 2, 3, 1)

        return result
```

- [ ] **Step 2: 在 nodes/__init__.py 中注册节点**

修改 `nodes/__init__.py`:

```python
"""ComfyUI-QuickUseTools 节点模块

此模块包含所有自定义节点的映射定义。
"""

from .image_nodes import *  # type: ignore
from .workflow_nodes import *  # type: ignore

# 节点类映射 - ComfyUI 使用此映射加载节点
NODE_CLASS_MAPPINGS = {
    # 图像处理节点
    "QuickImageResize": QuickImageResize,
}

# 节点显示名称映射（可选）
NODE_DISPLAY_NAME_MAPPINGS = {
    "QuickImageResize": "Quick Image Resize ✂️",
}
```

在文件顶部添加导入:

```python
from .image_nodes import QuickImageResize  # type: ignore
```

完整的 `nodes/__init__.py`:

```python
"""ComfyUI-QuickUseTools 节点模块

此模块包含所有自定义节点的映射定义。
"""

from .image_nodes import QuickImageResize  # type: ignore
from .workflow_nodes import *  # type: ignore

# 节点类映射 - ComfyUI 使用此映射加载节点
NODE_CLASS_MAPPINGS = {
    # 图像处理节点
    "QuickImageResize": QuickImageResize,
}

# 节点显示名称映射（可选）
NODE_DISPLAY_NAME_MAPPINGS = {
    "QuickImageResize": "Quick Image Resize ✂️",
}
```

- [ ] **Step 3: 添加图像节点测试**

替换 `tests/test_image_nodes.py` 内容:

```python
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
        assert 'required' in types
        assert 'image' in types['required']
        assert 'width' in types['required']
        assert 'height' in types['required']
        assert 'mode' in types['required']
        assert 'maintain_aspect' in types['optional']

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
```

- [ ] **Step 4: 运行测试验证**

```bash
uv run pytest tests/test_image_nodes.py -v
```

Expected: 所有测试通过

- [ ] **Step 5: 运行 ruff 检查**

```bash
uv run ruff check . && uv run ruff format .
```

Expected: 没有错误，代码已格式化

- [ ] **Step 6: 提交**

```bash
git add nodes/image_nodes.py nodes/__init__.py tests/test_image_nodes.py
git commit -m "feat: add QuickImageResize node

- Implement image resize node with multiple interpolation modes
- Add aspect ratio preservation option
- Add comprehensive tests including edge cases
- Register node in NODE_CLASS_MAPPINGS

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 12: 创建示例工作流节点

**文件:**
- 修改: `nodes/workflow_nodes.py`
- 修改: `nodes/__init__.py`
- 修改: `tests/test_workflow_nodes.py`

- [ ] **Step 1: 在 workflow_nodes.py 中添加第一个工作流节点**

追加到 `nodes/workflow_nodes.py`:

```python
from typing import Tuple, List, Any, Dict, Union


class QuickBatchProcess:
    """批处理工具节点

    此节点将多个输入合并为一个批次，便于批量处理。
    """

    CATEGORY = "quicktools/workflow"
    FUNCTION = "process"
    RETURN_TYPES = ("IMAGE", "INT",)
    RETURN_NAMES = ("images", "count",)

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
    RETURN_TYPES = ("*", "*",)
    RETURN_NAMES = ("output_a", "output_b",)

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
```

- [ ] **Step 2: 在 nodes/__init__.py 中注册工作流节点**

修改 `nodes/__init__.py`，添加导入和注册:

```python
"""ComfyUI-QuickUseTools 节点模块

此模块包含所有自定义节点的映射定义。
"""

from .image_nodes import QuickImageResize  # type: ignore
from .workflow_nodes import QuickBatchProcess, QuickConditionalRoute  # type: ignore

# 节点类映射 - ComfyUI 使用此映射加载节点
NODE_CLASS_MAPPINGS = {
    # 图像处理节点
    "QuickImageResize": QuickImageResize,
    # 工作流工具节点
    "QuickBatchProcess": QuickBatchProcess,
    "QuickConditionalRoute": QuickConditionalRoute,
}

# 节点显示名称映射（可选）
NODE_DISPLAY_NAME_MAPPINGS = {
    "QuickImageResize": "Quick Image Resize ✂️",
    "QuickBatchProcess": "Quick Batch Process 📦",
    "QuickConditionalRoute": "Quick Conditional Route 🔀",
}
```

- [ ] **Step 3: 添加工作流节点测试**

替换 `tests/test_workflow_nodes.py` 内容:

```python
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
        assert 'required' in types
        assert 'image1' in types['required']
        assert 'image2' in types['required']
        assert 'mode' in types['required']
        assert 'image3' in types['optional']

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

        result, count = node.process(
            sample_image, img2, mode="stack", image3=None, image4=None
        )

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
        assert 'required' in types
        assert 'input_data' in types['required']
        assert 'condition' in types['required']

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
```

- [ ] **Step 4: 运行所有测试**

```bash
uv run pytest tests/ -v
```

Expected: 所有测试通过

- [ ] **Step 5: 运行 ruff 检查**

```bash
uv run ruff check . && uv run ruff format .
```

Expected: 没有错误

- [ ] **Step 6: 提交**

```bash
git add nodes/workflow_nodes.py nodes/__init__.py tests/test_workflow_nodes.py
git commit -m "feat: add workflow tool nodes

- Add QuickBatchProcess for batch processing
- Add QuickConditionalRoute for conditional routing
- Add comprehensive tests for both nodes
- Register nodes in NODE_CLASS_MAPPINGS

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 13: 验证完整项目

**文件:**
- 所有项目文件

- [ ] **Step 1: 运行完整测试套件**

```bash
uv run pytest tests/ -v --cov=nodes
```

Expected: 所有测试通过，显示覆盖率报告

- [ ] **Step 2: 运行 ruff 完整检查**

```bash
uv run ruff check .
```

Expected: 没有错误

- [ ] **Step 3: 验证 requirements.txt**

```bash
cat requirements.txt
```

Expected: 显示 torch 和 numpy 依赖

- [ ] **Step 4: 验证项目结构**

```bash
ls -la
ls -la nodes/
ls -la tests/
```

Expected: 所有目录和文件存在

- [ ] **Step 5: 创建最终验证脚本**

创建 `verify_setup.sh`:

```bash
#!/bin/bash
set -e

echo "=== Verifying ComfyUI-QuickUseTools Setup ==="

echo ""
echo "1. Checking Python files..."
find . -name "*.py" -not -path "./.venv/*" -not -path "./.uv/*" | wc -l

echo ""
echo "2. Running tests..."
uv run pytest tests/ -v

echo ""
echo "3. Running ruff..."
uv run ruff check .

echo ""
echo "4. Checking requirements.txt..."
cat requirements.txt

echo ""
echo "=== Verification Complete ==="
```

运行验证:

```bash
chmod +x verify_setup.sh
./verify_setup.sh
```

- [ ] **Step 6: 提交验证脚本**

```bash
git add verify_setup.sh
git commit -m "chore: add project verification script

- Add script to verify complete setup
- Run tests and checks in sequence
- Display project structure summary

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 14: 创建 Web 前端扩展目录（可选）

**文件:**
- 创建: `web/js/quicktools.js`

- [ ] **Step 1: 创建 Web 扩展目录和文件**

```bash
mkdir -p web/js
touch web/js/quicktools.js
```

写入 `web/js/quicktools.js`:

```javascript
/**
 * ComfyUI-QuickUseTools 前端扩展
 *
 * 此文件包含客户端 JavaScript 扩展功能。
 * 当前为模板，可根据需要添加前端功能。
 */

import { app } from "../../scripts/app.js";

app.registerExtension({
    name: "ComfyUI.QuickUseTools",

    setup() {
        // 初始化代码
        console.log("ComfyUI-QuickUseTools extension loaded");
    },
});
```

- [ ] **Step 2: 更新根 __init__.py 启用 Web 扩展**

修改 `__init__.py`:

```python
"""ComfyUI-QuickUseTools

一个用于 ComfyUI 的快速工具自定义节点集合。
专注于图像处理和工作流自动化。
"""

from .nodes import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']

# 前端扩展目录
WEB_DIRECTORY = "./web/js"
```

- [ ] **Step 3: 提交**

```bash
git add web/ __init__.py
git commit -m "feat: add frontend extension template

- Create web/js directory for custom JavaScript
- Add basic extension registration
- Enable WEB_DIRECTORY in root __init__.py

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 15: 更新 requirements.txt（最终检查）

**文件:**
- 更新: `requirements.txt`

- [ ] **Step 1: 重新生成 requirements.txt**

```bash
uv pip compile pyproject.toml -o requirements.txt
```

Expected: requirements.txt 更新为最新依赖版本

- [ ] **Step 2: 验证 requirements.txt 内容**

```bash
cat requirements.txt
```

Expected: 类似以下内容

```
# This file is autogenerated by uv. To make changes,
# edit pyproject.toml and then run `uv pip compile`.
numpy>=1.24.0
torch>=2.0.0
```

- [ ] **Step 3: 提交**

```bash
git add requirements.txt
git commit -m "chore: update requirements.txt

Regenerate from pyproject.toml with latest dependency versions

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## 完成检查清单

所有任务完成后，验证以下内容：

- [ ] pyproject.toml 配置完整
- [ ] requirements.txt 已生成
- [ ] ruff.toml 配置完成
- [ ] nodes/ 目录包含所有节点文件
- [ ] tests/ 目录包含所有测试文件
- [ ] tests/conftest.py 提供 ComfyUI mock
- [ ] 所有测试通过 (`uv run pytest tests/`)
- [ ] Ruff 检查通过 (`uv run ruff check .`)
- [ ] README.md 完整
- [ ] LICENSE 文件存在
- [ ] .gitignore 配置正确
- [ ] 根目录 `__init__.py` 导出节点映射
- [ ] 至少有一个图像节点示例
- [ ] 至少有一个工作流节点示例
- [ ] Web 扩展目录已创建（可选）

---

## 使用说明

### 将项目作为 ComfyUI 自定义节点安装

```bash
# 方法 1: 符号链接（开发时推荐）
cd ComfyUI/custom_nodes
ln -s /path/to/ComfyUI-QuickUseTools .

# 方法 2: 克隆（生产环境）
cd ComfyUI/custom_nodes
git clone https://github.com/zhangrui/ComfyUI-QuickUseTools.git
cd ComfyUI-QuickUseTools
pip install -r requirements.txt
```

### 启动 ComfyUI 并验证节点

```bash
cd ComfyUI
python main.py
```

在 ComfyUI 界面中:
1. 右键 → Add Node → quicktools
2. 应该能看到 `quicktools/image` 和 `quicktools/workflow` 分类
3. 在各分类下应该有相应的节点

### 添加新节点

1. 在 `nodes/image_nodes.py` 或 `nodes/workflow_nodes.py` 中创建节点类
2. 在 `nodes/__init__.py` 的 `NODE_CLASS_MAPPINGS` 中注册
3. 在 `tests/test_*_nodes.py` 中添加测试
4. 运行 `uv run ruff format . && uv run ruff check . && uv run pytest tests/`
5. 更新 requirements.txt（如依赖变化）

---

**实现计划完成时间估计**: 约 60-90 分钟

**后续步骤**: 当需要添加更多节点时，参考 Task 11 和 Task 12 中的模式。
