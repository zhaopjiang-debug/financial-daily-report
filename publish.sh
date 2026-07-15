#!/bin/bash
# 金融产业链日报发布脚本
# 用法: bash publish.sh [日期，默认今天]

export PATH="$PATH:/c/Program Files/GitHub CLI"
REPORT_DIR="C:/Users/j2834/Desktop/工作/产品/金融产业链日报"

cd "$REPORT_DIR" || exit 1

DATE="${1:-$(date +%Y%m%d)}"
FILE="${DATE}-金融产业链日报.html"

if [ ! -f "$FILE" ]; then
  echo "❌ 找不到: $FILE"
  echo "用法: bash publish.sh [日期，默认今天]"
  exit 1
fi

# 更新 index.html 文件列表
HTML_FILES=$(ls -1 20*-金融产业链日报.html 2>/dev/null | sed 's/\.html$//' | sort | sed 's/.*/"&"/' | paste -sd, - | sed 's/^/[/; s/$/]/')
if grep -q "const FILES" index.html 2>/dev/null; then
  sed -i "s/const FILES = \[.*\];/const FILES = ${HTML_FILES};/" index.html
  git add index.html
fi

git add "$FILE"
git commit -m "add ${DATE} report

Co-Authored-By: Claude <noreply@anthropic.com>" || echo "⚠️ commit 可能无变化或为空"
git push

echo ""
echo "✅ 日报 ${DATE} 已推送 GitHub"
echo "🔗 https://github.com/zhaopjiang-debug/financial-daily-report"
echo ""
echo "⚠️  还需手动上传到 Cloudflare: https://dash.cloudflare.com/workers-and-pages → Pages → financial-daily-report → 上传资产"
