#!/bin/bash
# 金融产业链日报发布脚本 — 部署为 latest.html，首页自动跳转
# 用法: bash publish.sh [日期，默认今天]

export CLOUDFLARE_API_TOKEN="REDACTED_PLEASE_REPLACE"
REPORT_DIR="C:/Users/j2834/Desktop/工作/产品/金融产业链日报"

cd "$REPORT_DIR" || exit 1

DATE="${1:-$(date +%Y%m%d)}"
FILE="${DATE}-金融产业链日报.html"

if [ ! -f "$FILE" ]; then
  echo "❌ 找不到: $FILE"
  echo "用法: bash publish.sh [日期，默认今天]"
  exit 1
fi

DEPLOY_DIR="${REPORT_DIR}/.deploy-tmp"
rm -rf "$DEPLOY_DIR"
mkdir -p "$DEPLOY_DIR"
cp index.html "$DEPLOY_DIR/"
cp "$FILE" "$DEPLOY_DIR/latest.html"

echo "📦 部署: ${FILE} → latest.html"
wrangler pages deploy "$DEPLOY_DIR" --project-name=financial-daily-report --commit-dirty=true

rm -rf "$DEPLOY_DIR"

echo ""
echo "✅ 日报已发布"
echo "🔗 https://master.financial-daily-report.pages.dev/"
