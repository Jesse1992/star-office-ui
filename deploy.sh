#!/bin/bash
# 部署墨爪像素办公室到 Vercel

cd ~/.openclaw/workspace/Star-Office-UI

echo "🚀 部署像素办公室到 Vercel..."

# 检查是否登录
npx vercel whoami > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "请先登录 Vercel:"
    npx vercel login
fi

# 部署
echo "正在部署..."
npx vercel --prod

echo "✅ 部署完成！"
