#!/bin/bash
# 每日日程提醒设置脚本
# 需要：OpenClaw 环境，QQ Bot 配置，用户 QQ ID

set -e

# 配置
USER_QQ_ID="8D67A4FA2EAEE00AA552CBF98F1A178C"  # 请替换为实际的 QQ 用户 ID
CHANNEL="qqbot"
BASE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONFIG_FILE="$BASE_DIR/config/reminders.json"

echo "🔧 设置每日日程提醒系统"
echo "================================"

# 检查 OpenClaw
if ! command -v openclaw &> /dev/null; then
    echo "❌ 未找到 OpenClaw 命令"
    echo "请确保 OpenClaw 已安装并配置"
    exit 1
fi

# 检查配置文件
if [ ! -f "$CONFIG_FILE" ]; then
    echo "❌ 配置文件不存在: $CONFIG_FILE"
    exit 1
fi

echo "✅ OpenClaw 可用"
echo "✅ 配置文件存在"
echo "📋 用户 QQ ID: $USER_QQ_ID"

# 解析 JSON 并设置提醒
echo ""
echo "⏰ 开始设置提醒..."
echo ""

# 晨间提醒
echo "设置晨间提醒..."
openclaw cron add --name "晨间血糖测量" --at "08:00" --session isolated \
  --wake now --delete-after-run \
  --message "早上好，lin！该测量空腹血糖了～记得记录在健康追踪表中。新的一天，从关爱自己开始！💪" \
  --deliver --channel "$CHANNEL" --to "$USER_QQ_ID"

openclaw cron add --name "晨间用药提醒" --at "08:30" --session isolated \
  --wake now --delete-after-run \
  --message "用药时间到！记得按时服药，健康管理从规律用药开始。💊" \
  --deliver --channel "$CHANNEL" --to "$USER_QQ_ID"

openclaw cron add --name "今日计划制定" --at "09:00" --session isolated \
  --wake now --delete-after-run \
  --message "花5分钟制定今日计划吧！记住：ADHD友好原则 - 不超过3个主要任务。🎯" \
  --deliver --channel "$CHANNEL" --to "$USER_QQ_ID"

# 健康提醒
echo ""
echo "设置健康提醒..."
openclaw cron add --name "午餐前血糖" --at "12:00" --session isolated \
  --wake now --delete-after-run \
  --message "午餐时间到！先测血糖再吃饭哦～健康饮食，稳定血糖。🩸" \
  --deliver --channel "$CHANNEL" --to "$USER_QQ_ID"

openclaw cron add --name "午餐后血糖" --at "14:00" --session isolated \
  --wake now --delete-after-run \
  --message "午餐后2小时，该测血糖啦！看看这餐对血糖的影响如何？📊" \
  --deliver --channel "$CHANNEL" --to "$USER_QQ_ID"

openclaw cron add --name "下午运动提醒" --at "16:00" --session isolated \
  --wake now --delete-after-run \
  --message "运动时间到！轻度活动可以帮助控制血糖、改善ADHD症状。🏃‍♂️" \
  --deliver --channel "$CHANNEL" --to "$USER_QQ_ID"

openclaw cron add --name "晚餐前血糖" --at "18:30" --session isolated \
  --wake now --delete-after-run \
  --message "晚餐前血糖测量时间～记录数据，为健康晚餐做准备。🍽️" \
  --deliver --channel "$CHANNEL" --to "$USER_QQ_ID"

openclaw cron add --name "晚餐后血糖" --at "20:30" --session isolated \
  --wake now --delete-after-run \
  --message "晚餐后2小时血糖测量。今天饮食控制得怎么样？🩸" \
  --deliver --channel "$CHANNEL" --to "$USER_QQ_ID"

# 晚间提醒
echo ""
echo "设置晚间提醒..."
openclaw cron add --name "晚间复盘提醒" --at "21:00" --session isolated \
  --wake now --delete-after-run \
  --message "晚间复盘时间！花10分钟回顾今天，计划明天。进步在于每日反思。📝" \
  --deliver --channel "$CHANNEL" --to "$USER_QQ_ID"

openclaw cron add --name "睡前血糖测量" --at "22:00" --session isolated \
  --wake now --delete-after-run \
  --message "睡前血糖测量，确保夜间安全。好好休息，明天继续努力！🌙" \
  --deliver --channel "$CHANNEL" --to "$USER_QQ_ID"

openclaw cron add --name "睡前用药提醒" --at "22:30" --session isolated \
  --wake now --delete-after-run \
  --message "睡前用药时间。规律用药是健康管理的基础。💊" \
  --deliver --channel "$CHANNEL" --to "$USER_QQ_ID"

# 周期性提醒（需要手动设置，因为 cron 表达式更复杂）
echo ""
echo "📅 周期性提醒需要手动设置："
echo ""
echo "1. 每小时起身活动提醒："
echo "   openclaw cron add --name '每小时活动提醒' --every 1h --session isolated \\"
echo "     --message '坐太久啦！起身活动一下，喝口水，看看远方～身体需要定期重启！🚶‍♂️' \\"
echo "     --deliver --channel '$CHANNEL' --to '$USER_QQ_ID'"
echo ""
echo "2. Pomodoro 休息提醒（每25分钟）："
echo "   openclaw cron add --name 'Pomodoro休息' --every 25m --session isolated \\"
echo "     --message '专注时间结束！休息5分钟，让大脑放松一下。🍅' \\"
echo "     --deliver --channel '$CHANNEL' --to '$USER_QQ_ID'"
echo ""
echo "3. 喝水提醒（每90分钟）："
echo "   openclaw cron add --name '喝水提醒' --every 90m --session isolated \\"
echo "     --message '该喝水啦！保持水分对血糖控制和大脑功能都很重要。💧' \\"
echo "     --deliver --channel '$CHANNEL' --to '$USER_QQ_ID'"
echo ""
echo "4. 周一体重测量："
echo "   openclaw cron add --name '周体重测量' --cron '0 8 * * 1' --tz Asia/Shanghai \\"
echo "     --session isolated --message '周一早晨，该测量体重了！记录变化，调整计划。⚖️' \\"
echo "     --deliver --channel '$CHANNEL' --to '$USER_QQ_ID'"
echo ""
echo "5. 周日健康回顾："
echo "   openclaw cron add --name '周健康回顾' --cron '0 20 * * 0' --tz Asia/Shanghai \\"
echo "     --session isolated --message '周日晚上，进行一周健康回顾吧！看看进步，调整策略。📈' \\"
echo "     --deliver --channel '$CHANNEL' --to '$USER_QQ_ID'"

echo ""
echo "✅ 提醒设置完成！"
echo ""
echo "📋 已设置的提醒："
openclaw cron list

echo ""
echo "💡 使用建议："
echo "1. 每日查看生成的日程文件"
echo "2. 按时响应提醒并记录"
echo "3. 晚间进行复盘"
echo "4. 定期调整提醒设置"
echo ""
echo "🔧 管理提醒："
echo "• 查看所有提醒：openclaw cron list"
echo "• 删除提醒：openclaw cron rm <job-id>"
echo "• 修改提醒：先删除再重新添加"
echo ""
echo "🚀 开始你的健康管理之旅吧！"