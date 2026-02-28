#!/bin/bash
# 像素办公室一键部署助手

echo "🦐 墨爪的像素办公室 - 部署助手"
echo "================================"
echo ""

# 检查 git
if ! command -v git &> /dev/null; then
    echo "❌ 请先安装 git"
    exit 1
fi

cd ~/.openclaw/workspace/Star-Office-UI

# 检查是否已经初始化
git status &> /dev/null
if [ $? -ne 0 ]; then
    echo "📦 初始化 Git 仓库..."
    git init
    git config user.name "墨爪"
    git config user.email "mozhua@example.com"
fi

# 提交代码
echo "📤 准备代码..."
git add .
git commit -m "ready for render deploy" 2> /dev/null || echo "代码已准备好"

echo ""
echo "✅ 代码已准备完毕！"
echo ""
echo "🚀 现在只需要2步："
echo ""
echo "步骤 1：推送到 GitHub"
echo "----------------------"
echo "1. 打开 https://github.com/new"
echo "2. Repository name: star-office-ui"
echo "3. 选择 Public，点击 Create repository"
echo ""
echo "然后执行："
echo "   git remote add origin https://github.com/ashu5032/star-office-ui.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "步骤 2：部署到 Render"
echo "----------------------"
echo "点击这个链接："
echo "👉 https://render.com/deploy?repo=https://github.com/ashu5032/star-office-ui"
echo ""
echo "或手动部署："
echo "1. 访问 https://dashboard.render.com/"
echo "2. 点击 New + → Web Service"
echo "3. 选择 star-office-ui 仓库"
echo "4. 点击 Create Web Service"
echo ""
echo "⏱️ 部署需要 2-3 分钟"
echo ""

# 尝试自动推送（如果可能）
if git remote get-url origin &> /dev/null; then
    echo "检测到已配置远程仓库，尝试推送..."
    git push origin main 2> /dev/null && echo "✅ 推送成功！" || echo "⚠️ 推送失败，请手动执行"
fi
