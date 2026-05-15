#!/bin/bash
# GitHub 仓库创建和推送脚本

set -e

echo "╔════════════════════════════════════════════════════════════╗"
echo "║       Life Harness System - GitHub Repository Setup        ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# 检查是否在正确的目录
if [ ! -f "src/main.py" ]; then
    echo "❌ 错误：请在 life-harness 项目根目录运行此脚本"
    exit 1
fi

echo "✅ 找到项目文件"
echo ""

# 检查 git 状态
if [ ! -d ".git" ]; then
    echo "❌ 错误：Git 仓库未初始化"
    echo "   请先运行：git init"
    exit 1
fi

echo "✅ Git 仓库已初始化"
echo ""

# 检查是否有提交
if [ -z "$(git log --oneline 2>/dev/null)" ]; then
    echo "❌ 错误：没有找到提交"
    echo "   请先创建提交"
    exit 1
fi

echo "✅ Git 提交已创建"
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📋 步骤 1：检查 GitHub CLI"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

if ! command -v gh &> /dev/null; then
    echo "❌ GitHub CLI (gh) 未安装"
    echo ""
    echo "安装方法："
    echo "  Ubuntu/Debian: sudo apt install gh"
    echo "  macOS: brew install gh"
    echo "  或访问: https://cli.github.com/"
    echo ""
    exit 1
fi

echo "✅ GitHub CLI 已安装"
gh --version
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🔐 步骤 2：GitHub 身份验证"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

if gh auth status &> /dev/null; then
    echo "✅ 已登录到 GitHub"
    gh auth status
else
    echo "⚠️  未登录到 GitHub"
    echo ""
    echo "请选择身份验证方式："
    echo ""
    echo "1️⃣  通过浏览器登录（推荐）"
    echo "2️⃣  使用 Personal Access Token"
    echo ""
    read -p "选择 (1/2): " auth_choice

    case $auth_choice in
        1)
            echo ""
            echo "正在打开浏览器..."
            gh auth login --web
            ;;
        2)
            echo ""
            echo "请按以下步骤操作："
            echo "1. 访问: https://github.com/settings/tokens"
            echo "2. 点击 'Generate new token (classic)'"
            echo "3. 勾选 'repo' 权限"
            echo "4. 生成并复制 token"
            echo ""
            read -p "粘贴您的 token: " token
            echo ""
            echo "使用 token 登录..."
            echo "$token" | gh auth login --with-token
            ;;
        *)
            echo "❌ 无效选择"
            exit 1
            ;;
    esac

    if gh auth status &> /dev/null; then
        echo ""
        echo "✅ 登录成功！"
        gh auth status
    else
        echo ""
        echo "❌ 登录失败"
        exit 1
    fi
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📦 步骤 3：创建 GitHub 仓库"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# 获取用户信息
GITHUB_USER=$(gh api user --jq '.login')
echo "✅ GitHub 用户: $GITHUB_USER"
echo ""

# 检查仓库是否已存在
REPO_NAME="life-harness"
if gh repo view "$GITHUB_USER/$REPO_NAME" &> /dev/null; then
    echo "⚠️  仓库 '$GITHUB_USER/$REPO_NAME' 已存在"
    read -p "是否使用现有仓库？(y/n): " use_existing
    if [ "$use_existing" != "y" ]; then
        echo "操作已取消"
        exit 0
    fi
else
    echo "正在创建仓库: $REPO_NAME"
    gh repo create "$REPO_NAME" \
        --public \
        --description "🚀 An Agent-driven life management system for tracking goals, habits, health, finances, and time." \
        --source=. \
        --remote=origin

    echo "✅ 仓库创建成功"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🚀 步骤 4：推送代码到 GitHub"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# 检查远程仓库
if git remote get-url origin &> /dev/null; then
    echo "✅ 远程仓库已配置"
else
    git remote add origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
    echo "✅ 远程仓库已添加"
fi

echo ""
echo "正在推送代码..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║                  🎉 推送成功！                              ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo ""
    echo "📍 仓库地址: https://github.com/$GITHUB_USER/$REPO_NAME"
    echo ""
    echo "📊 仓库统计:"
    echo "   • 文件数: $(git ls-files | wc -l)"
    echo "   • 代码行数: $(git ls-files | xargs cat | wc -l)"
    echo "   • 提交数: $(git rev-list --count HEAD)"
    echo ""
    echo "🎯 下一步:"
    echo "   • 访问您的仓库: https://github.com/$GITHUB_USER/$REPO_NAME"
    echo "   • 添加 Topics 标签"
    echo "   • 编辑仓库描述"
    echo "   • 启用 GitHub Pages（如需要）"
    echo ""
    echo "🔄 更新代码:"
    echo "   git add ."
    echo "   git commit -m 'Update'"
    echo "   git push"
    echo ""
else
    echo ""
    echo "❌ 推送失败"
    echo ""
    echo "请手动尝试："
    echo "  git push -u origin main"
    exit 1
fi
