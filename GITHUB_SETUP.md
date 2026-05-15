# 🚀 GitHub 提交指南

## 方法 1：使用 GitHub CLI（推荐）

### 1. 身份验证
```bash
# 选项 A：通过浏览器登录
gh auth login

# 选择：
# - GitHub.com
# - HTTPS
# - Login with a web browser
```

### 2. 创建仓库并推送
```bash
cd /root/life-harness

# 创建公开仓库
gh repo create life-harness \
  --public \
  --description "🚀 An Agent-driven life management system for tracking goals, habits, health, finances, and time." \
  --source=. \
  --remote=origin \
  --push
```

---

## 方法 2：手动创建仓库

### 1. 在 GitHub 网站创建仓库
1. 访问：https://github.com/new
2. 仓库名称：`life-harness`
3. 描述：`🚀 An Agent-driven life management system for tracking goals, habits, health, finances, and time.`
4. 选择：**Public**
5. **不要**勾选 "Add a README file"（我们已经有了）
6. 点击 **Create repository**

### 2. 推送到 GitHub
```bash
cd /root/life-harness

# 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/life-harness.git

# 推送代码
git push -u origin main
```

---

## 方法 3：使用 Personal Access Token

### 1. 创建 GitHub Token
1. 访问：https://github.com/settings/tokens
2. 点击 **Generate new token** → **Generate new token (classic)**
3. 勾选权限：
   - ✅ repo (full control)
   - ✅ workflow
4. 点击 **Generate token**
5. 复制生成的 token（只在创建时显示一次！）

### 2. 使用 Token 推送
```bash
cd /root/life-harness

# 设置环境变量（临时）
export GH_TOKEN="your_token_here"

# 或使用 Git with token
git remote add origin https://YOUR_TOKEN@github.com/YOUR_USERNAME/life-harness.git

# 推送代码
git push -u origin main
```

---

## ✅ 验证推送成功

```bash
# 检查远程仓库
git remote -v

# 检查分支状态
git branch -vv

# 查看提交历史
git log --oneline
```

---

## 🎯 推送成功后

您的仓库地址将是：
```
https://github.com/YOUR_USERNAME/life-harness
```

### 接下来可以：
1. ✅ 添加 **Topics** 标签：`productivity`, `life-management`, `agents`, `python`, `cli`
2. ✅ 启用 **GitHub Pages**（如果需要文档网站）
3. ✅ 设置 **Repository Rules**（如果有协作者）
4. ✅ 添加 **Discussions**（社区交流）
5. ✅ 创建 **Releases**（版本发布）

---

## 📊 仓库统计

创建后将包含：
- 📝 **35 个文件**
- 🐍 **3,588 行代码**
- 🎯 **完全功能** 的 Goal Agent
- 📚 **完整文档**
- 🧪 **测试验证**

---

## 🔄 更新代码

```bash
# 修改文件后
git add .
git commit -m "描述您的更改"
git push

# 拉取最新更改
git pull origin main
```

---

## 🌟 首次提交信息

```
Initial commit: Life Harness System v0.1.0

🚀 Agent-driven life management system

35 files changed, 3588 insertions(+)
```

---

准备好推送了吗？选择上面的方法开始吧！ 🚀
