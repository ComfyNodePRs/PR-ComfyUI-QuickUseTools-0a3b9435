#!/bin/bash
# ComfyUI-QuickUseTools 项目验证脚本
# 用于验证项目设置的完整性和正确性

set -e

echo "🔍 ComfyUI-QuickUseTools 项目验证"
echo "===================================="
echo ""

# 颜色定义
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 检查函数
check_pass() {
    echo -e "${GREEN}✓${NC} $1"
}

check_fail() {
    echo -e "${RED}✗${NC} $1"
    exit 1
}

check_warn() {
    echo -e "${YELLOW}⚠${NC} $1"
}

# 1. 检查项目结构
echo "📁 检查项目结构..."
required_files=(
    "__init__.py"
    "pyproject.toml"
    "requirements.txt"
    "README.md"
    "LICENSE"
    ".gitignore"
    "ruff.toml"
    "nodes/__init__.py"
    "tests/__init__.py"
)

for file in "${required_files[@]}"; do
    if [ -f "$file" ]; then
        check_pass "找到文件: $file"
    else
        check_fail "缺少文件: $file"
    fi
done

# 检查目录
required_dirs=("nodes" "tests")
for dir in "${required_dirs[@]}"; do
    if [ -d "$dir" ]; then
        check_pass "找到目录: $dir"
    else
        check_fail "缺少目录: $dir"
    fi
done

echo ""

# 2. 验证 Python 环境
echo "🐍 检查 Python 环境..."
if command -v uv &> /dev/null; then
    check_pass "uv 已安装"
else
    check_fail "uv 未安装"
fi

if [ -d ".venv" ]; then
    check_pass "虚拟环境存在"
else
    check_warn "虚拟环境不存在，运行 'uv sync' 创建"
fi

echo ""

# 3. 运行测试
echo "🧪 运行测试套件..."
if uv run pytest tests/ -v --cov=nodes --tb=short > /tmp/pytest_output.txt 2>&1; then
    check_pass "所有测试通过"
    # 显示测试摘要
    grep -E "passed|coverage" /tmp/pytest_output.txt | tail -5
else
    check_fail "测试失败"
fi

echo ""

# 4. 代码质量检查
echo "🔍 运行代码质量检查..."
if uv run ruff check .; then
    check_pass "Ruff 检查通过"
else
    check_fail "Ruff 检查失败"
fi

echo ""

# 5. 验证节点导入
echo "📦 验证节点导入..."
if uv run python -c "from nodes import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS; print('节点映射:', len(NODE_CLASS_MAPPINGS), '个节点')" 2>&1; then
    check_pass "节点导入成功"
else
    check_warn "节点导入失败（可能缺少依赖）"
fi

echo ""

# 6. 检查文档
echo "📄 检查文档..."
if [ -f "README.md" ] && [ -s "README.md" ]; then
    check_pass "README.md 存在且非空"
fi

if [ -f "LICENSE" ] && [ -s "LICENSE" ]; then
    check_pass "LICENSE 存在且非空"
fi

echo ""

# 7. 检查 Git 状态
echo "📊 检查 Git 状态..."
if [ -d ".git" ]; then
    check_pass "Git 仓库已初始化"

    # 显示未提交的更改
    if git diff --quiet HEAD 2>/dev/null; then
        check_pass "工作目录干净（无未提交更改）"
    else
        check_warn "有未提交的更改"
    fi
else
    check_warn "不是 Git 仓库"
fi

echo ""
echo "===================================="
echo -e "${GREEN}✓ 验证完成！${NC}"
echo ""
echo "项目状态总结："
echo "- 项目结构: ✓"
echo "- 测试套件: ✓"
echo "- 代码质量: ✓"
echo "- 文档: ✓"
echo ""
echo "项目已准备好用于 ComfyUI 安装！"
