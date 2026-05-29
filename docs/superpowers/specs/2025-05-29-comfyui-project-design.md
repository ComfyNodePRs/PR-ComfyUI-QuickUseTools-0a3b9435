# ComfyUI-QuickUseTools 项目设计文档

**项目名称**: ComfyUI-QuickUseTools
**创建日期**: 2025-05-29
**状态**: 已批准

## 概述

ComfyUI-QuickUseTools 是一个为 ComfyUI 开发的自定义节点集合，专注于图像处理和工作流自动化功能。项目采用单层扁平架构，便于快速开发和维护，同时支持完整的单元测试套件和规范的代码质量管理。

## 功能范围

### 图像处理类节点 (A)
- 快速图像调整大小
- 常用图像滤镜（模糊、锐化等）
- 图像格式转换
- 批量图像处理

### 工作流工具类节点 (C)
- 批处理工具
- 条件路由
- 自动化脚本支持
- 工作流辅助工具

## 架构设计

### 目录结构

```
ComfyUI-QuickUseTools/
├── .git/
├── .gitignore
├── __init__.py                 # 节点映射导出，WEB_DIRECTORY 声明
├── nodes/                      # 所有节点代码
│   ├── __init__.py            # 节点模块初始化
│   ├── image_nodes.py         # 图像处理节点
│   └── workflow_nodes.py      # 工作流工具节点
├── tests/                      # 单元测试
│   ├── __init__.py
│   ├── conftest.py            # pytest fixtures，mock 设置
│   ├── test_image_nodes.py    # 图像节点测试
│   └── test_workflow_nodes.py # 工作流节点测试
├── web/                        # 前端扩展（可选）
│   └── js/
│       └── quicktools.js
├── pyproject.toml              # uv + 项目配置
├── requirements.txt            # 仅运行时依赖
├── ruff.toml                   # ruff 配置
├── README.md                   # 项目说明
├── LICENSE                     # 许可证
└── docs/                       # 文档（可选）
    └── examples/
```

### 架构原则

1. **单层扁平架构**: 节点代码按功能分类到两个主文件中
2. **模块隔离**: 节点逻辑与 ComfyUI 环境解耦，便于离线测试
3. **标准 Python 包**: 使用 `pyproject.toml` 和标准 Python 工具链
4. **测试驱动**: 完整的单元测试覆盖，支持离线运行

## 核心组件

### 1. 节点代码组织

**根目录 `__init__.py`**
- 导出 `NODE_CLASS_MAPPINGS` 和 `NODE_DISPLAY_NAME_MAPPINGS`
- 声明 `WEB_DIRECTORY`（如需前端扩展）

**`nodes/__init__.py`**
- 汇总所有节点类的映射
- 节点分类前缀: `quicktools/image`, `quicktools/workflow`

**节点类模板规范**
- 必须包含: `CATEGORY`, `INPUT_TYPES()`, `RETURN_TYPES`, `FUNCTION`
- 推荐包含: `RETURN_NAMES`, 输入验证
- 私有方法命名: `_method_name`，便于测试隔离

### 2. 测试架构

**`tests/conftest.py`**
- Mock ComfyUI 环境（`nodes`, `comfy` 模块）
- 提供 sample fixtures（图像 tensors）
- 测试范围隔离和清理

**测试文件命名**
- `test_image_nodes.py` - 图像节点测试
- `test_workflow_nodes.py` - 工作流节点测试

**测试覆盖目标**
- INPUT_TYPES 验证
- 基本功能测试
- 边界条件测试
- 参数化测试（多模式、多输入）

### 3. 项目配置

**`pyproject.toml`**
- 项目元数据（名称、版本、描述）
- 运行时依赖（同步到 requirements.txt）
- 开发依赖（独立管理）
- Ruff 配置
- Pytest 配置

**依赖管理策略**
- uv 管理所有依赖（开发 + 运行时）
- requirements.txt 仅包含运行时依赖
- 使用 `uv pip compile` 自动生成

**`ruff.toml`**
- 目标 Python 版本: py38
- 行长度: 120
- 标准配置（推荐规则）
- 测试文件宽松处理

### 4. 开发工作流程

**初始化**
```bash
uv init --lib
uv add --dev pytest pytest-cov pytest-mock ruff mypy
uv pip compile pyproject.toml -o requirements.txt
```

**日常开发**
```bash
# 代码开发
# 编辑 nodes/*.py

# 格式化
uv run ruff format .

# 检查
uv run ruff check .

# 测试
uv run pytest tests/ -v
```

**质量门控**
- 代码提交前: `ruff check` + `pytest`
- PR 合并前: 完整测试通过

## 技术规范

### Python 版本
- 最低: Python 3.8
- 推荐: Python 3.10+

### ComfyUI 兼容性
- 策略: 宽松兼容
- 不指定版本要求，用户自行负责兼容性
- 避免使用实验性 API

### 依赖管理
| 工具 | 用途 |
|------|------|
| uv | 开发依赖管理、虚拟环境 |
| requirements.txt | 运行时依赖、ComfyUI-Manager 兼容 |
| ruff | 代码格式化和检查 |
| pytest | 单元测试 |

### 代码规范
- Ruff 标准配置
- 行长度 120
- 类型提示推荐（可选）

## 命名规范

### 节点类命名
- 格式: `Quick<功能描述>`
- 示例: `QuickImageResize`, `QuickBatchProcess`
- 前缀统一为 `Quick`

### 节点 ID 命名（NODE_CLASS_MAPPINGS）
- 与类名一致
- 示例: `"QuickImageResize": QuickImageResize`

### 分类命名（CATEGORY）
- 格式: `quicktools/<子类别>`
- 示例: `quicktools/image`, `quicktools/workflow`

## 测试策略

### 离线测试支持
- Mock 所有 ComfyUI 特定模块
- 使用 fixtures 提供测试数据
- 避免依赖外部文件或模型

### 测试命令
```bash
# 运行所有测试
uv run pytest tests/

# 查看覆盖率
uv run pytest --cov=nodes tests/

# 运行特定测试
uv run pytest tests/test_image_nodes.py::TestQuickImageResize::test_resize_basic
```

## 发布和维护

### 版本管理
- 语义化版本（Semantic Versioning）
- CHANGELOG.md 记录变更

### 发布清单
1. 更新版本号
2. 更新 CHANGELOG
3. 生成 requirements.txt
4. 运行完整测试
5. 创建 git tag
6. 推送到仓库

## 文档

### 必需文档
- README.md - 项目概述、安装、基本使用
- LICENSE - 许可证
- pyproject.toml - 项目配置

### 可选文档
- docs/examples/ - 使用示例
- docs/API.md - API 文档

## 架构演进路径

### 当前方案 A（单层扁平）
- 适用: 节点数量 < 20
- 优势: 简单直接，易于维护

### 未来方案 B（模块化分层）
- 触发条件: 节点数量 > 20
- 变更: 拆分为 `quicktools/image/`, `quicktools/workflow/` 子包
- 保持: 导入接口向后兼容

## 风险和限制

### 已知限制
1. 离线测试无法覆盖所有 ComfyUI 环境交互
2. 某些节点功能可能需要 ComfyUI 运行时验证

### 缓解措施
1. 提供示例工作流用于手动验证
2. 在 CI/CD 中集成 ComfyUI 环境测试（可选）

## 成功标准

### 功能标准
- [ ] 所有节点在 ComfyUI 中正常加载
- [ ] 节点基本功能正常工作
- [ ] 单元测试覆盖率 > 80%

### 质量标准
- [ ] Ruff 检查无错误
- [ ] 代码符合 Python 规范
- [ ] 文档完整清晰

### 兼容性标准
- [ ] requirements.txt 可正常安装
- [ ] 在标准 ComfyUI 环境中运行无报错
