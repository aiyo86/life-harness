# 🚀 推送到 GitHub - 快速指南

## ✅ 已完成的工作

1. ✅ Git 仓库已初始化
2. ✅ 所有文件已提交（35 个文件，3,588 行代码）
3. ✅ Git 配置已设置
4. ✅ LICENSE 和 .gitignore 已创建

## 🎯 推送代码的三种方法

### 方法 1：自动化脚本（最简单）⭐

```bash
cd /root/life-harness
./setup_github.sh
```

脚本会自动：
- 检查 GitHub CLI
- 引导您登录 GitHub
- 创建仓库
- 推送代码

---

### 方法 2：GitHub CLI（快速）

#### 步骤 1：登录 GitHub
```bash
gh auth login --web
```
- 在浏览器中授权
- 回到终端继续

#### 步骤 2：创建并推送
```bash
cd /root/life-harness
gh repo create life-harness \
  --public \
  --description "🚀 Agent-driven life management system" \
  --source=. \
  --remote=origin \
  --push
```

---

### 方法 3：手动方式（完全控制）

#### 步骤 1：在 GitHub 网站创建仓库
1. 访问：https://github.com/new
2. 填写：
   - **Repository name**: `life-harness`
   - **Description**: `🚀 An Agent-driven life management system`
   - **Visibility**: ✅ Public
   - **不要**勾选任何初始化选项
3. 点击 **Create repository**

#### 步骤 2：推送代码
```bash
cd /root/life-harness

# 替换 YOUR_USERNAME 为您的 GitHub 用户名
git remote add origin https://github.com/YOUR_USERNAME/life-harness.git

# 推送代码
git push -u origin main
```

---

## 🔑 如果需要 Personal Access Token

1. 访问：https://github.com/settings/tokens
2. 点击 **Generate new token** → **Generate new token (classic)**
3. 勾选权限：
   - ✅ **repo** (full control of private repositories)
4. 生成并复制 token

然后使用：
```bash
git remote add origin https://YOUR_TOKEN@github.com/YOUR_USERNAME/life-harness.git
git push -u origin main
```

---

## 📊 推送后的仓库

您的仓库将包含：
- 📝 35 个文件
- 🐍 3,588 行 Python 代码
- 🎯 完整的 Goal Agent
- 📚 完整文档
- 🧪 测试验证
- 📄 MIT License

---

## ✅ 验证推送成功

```bash
# 检查远程仓库
git remote -v

# 查看提交历史
git log --oneline

# 查看分支状态
git branch -vv
```

---

## 🎯 推送成功后的建议

### 1. 添加 Topics 标签
访问您的仓库 → Settings → Topics
```
productivity, life-management, agents, python, cli, goals, habits, health, finance, time-tracking
```

### 2. 设置仓库描述
Settings → General → Description
```
🚀 An Agent-driven life management system for tracking goals, habits, health, finances, and time.
```

### 3. 启用功能（可选）
- **Issues**: 用于 bug 反馈和功能请求
- **Discussions**: 社区交流
- **Wiki**: 额外文档
- **Actions**: CI/CD 自动化

### 4. 创建 README 徽章
```markdown
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
```

---

## 🔄 后续更新

```bash
# 修改代码后
git add .
git commit -m "描述您的更改"
git push

# 如果需要拉取远程更改
git pull origin main
```

---

## 📞 需要帮助？

- GitHub CLI 文档：https://cli.github.com/manual/
- Git 文档：https://git-scm.com/doc
- GitHub 指南：https://guides.github.com/

---

**准备好推送了吗？** 🚀

选择上面的方法开始，祝您成功！
