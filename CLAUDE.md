# ComfyUI-QuickUseTools - 项目指南

## 项目概述

ComfyUI 自定义节点项目，专注于图像处理和工作流自动化工具。

**架构**: 单层扁平架构（节点 < 20 个时）
**测试**: 完整单元测试，支持离线运行
**依赖管理**: uv（开发）+ requirements.txt（运行时）

## 开发规范

### 节点开发

**节点类模板**:
```python
class Quick<Feature>:
    CATEGORY = "quicktools/<category>"  # quicktools/image 或 quicktools/workflow
    RETURN_TYPES = ("OUTPUT_TYPE",)
    FUNCTION = "execute"

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {...}, "optional": {...}}
```

**命名规范**:
- 节点类: `Quick<Feature>`（如 `QuickImageResize`）
- 节点 ID: 与类名一致
- 分类: `quicktools/image` 或 `quicktools/workflow`

**文件组织**:
- `nodes/image_nodes.py` - 所有图像处理节点
- `nodes/workflow_nodes.py` - 所有工作流工具节点
- `nodes/__init__.py` - 节点映射汇总

### 测试规范

**测试文件**: `tests/test_<category>_nodes.py`

**必须包含**:
- `test_input_types()` - 验证 INPUT_TYPES 定义
- `test_<function>_basic()` - 基本功能测试
- 边界条件测试

**测试命令**:
```bash
uv run pytest tests/ -v                    # 运行测试
uv run pytest --cov=nodes tests/           # 查看覆盖率
uv run pytest tests/test_image_nodes.py   # 运行特定文件
```

### 代码质量

**提交前必须运行**:
```bash
uv run ruff format .      # 格式化
uv run ruff check .       # 检查
uv run pytest tests/       # 测试
```

**标准**: Ruff 标准配置，行长度 120

## 工作流程

### 添加新节点

1. 在 `nodes/image_nodes.py` 或 `nodes/workflow_nodes.py` 中创建节点类
2. 在 `nodes/__init__.py` 的 `NODE_CLASS_MAPPINGS` 中注册
3. 在 `tests/test_*_nodes.py` 中添加测试
4. 运行 `uv run ruff format . && uv run ruff check . && uv run pytest tests/`
5. 更新 requirements.txt（如依赖变化）: `uv pip compile pyproject.toml -o requirements.txt`

### 更新依赖

```bash
uv add <package>                    # 添加运行时依赖
uv add --dev <package>              # 添加开发依赖
uv pip compile pyproject.toml -o requirements.txt  # 更新 requirements.txt
```

## 重要注意事项

1. **节点命名必须唯一**: 使用 `Quick` 前缀避免冲突
2. **CATEGORY 使用**: `quicktools/image` 或 `quicktools/workflow`
3. **离线测试**: 测试必须能在无 ComfyUI 环境下运行（使用 conftest.py 的 mock）
4. **requirements.txt**: 仅包含运行时依赖，由 pyproject.toml 自动生成
5. **提交前检查**: Ruff + pytest 必须通过

## ComfyUI 特定

- 节点在 ComfyUI 的菜单位置: `add new node → quicktools/<category>`
- 前端扩展（如需要）: 在 `web/js/` 中创建，在根 `__init__.py` 声明 `WEB_DIRECTORY`

## 常用命令

| 操作 | 命令 |
|------|------|
| 格式化 | `uv run ruff format .` |
| 检查 | `uv run ruff check .` |
| 测试 | `uv run pytest tests/` |
| 更新 requirements.txt | `uv pip compile pyproject.toml -o requirements.txt` |
| 安装开发依赖 | `uv sync --dev` |
