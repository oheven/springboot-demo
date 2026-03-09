#!/usr/bin/env python3
"""
每日日程模板生成脚本
为 lin 自动生成当日的日程和健康追踪文件
"""

import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

# 配置
BASE_DIR = Path(__file__).parent.parent
TEMPLATES_DIR = BASE_DIR / "templates"
ARCHIVES_DIR = BASE_DIR / "archives"
HEALTH_LOGS_DIR = ARCHIVES_DIR / "health-logs"

def read_template(template_name):
    """读取模板文件"""
    template_path = TEMPLATES_DIR / template_name
    if not template_path.exists():
        print(f"错误：模板文件不存在 {template_path}")
        return None
    
    with open(template_path, 'r', encoding='utf-8') as f:
        return f.read()

def replace_placeholders(content, date_str):
    """替换模板中的占位符"""
    now = datetime.now()
    replacements = {
        "{{日期}}": date_str,
        "{{生成时间}}": now.strftime("%Y-%m-%d %H:%M:%S"),
        "{{记录时间}}": now.strftime("%Y-%m-%d %H:%M:%S"),
        "{{下次复诊日期}}": (now + timedelta(days=30)).strftime("%Y-%m-%d"),
        "{{医生建议}}": "定期监测，规律生活，合理饮食"
    }
    
    for placeholder, value in replacements.items():
        content = content.replace(placeholder, value)
    
    return content

def generate_daily_files(date_str=None):
    """生成每日文件"""
    if date_str is None:
        date_str = datetime.now().strftime("%Y-%m-%d")
    
    # 解析日期
    try:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print(f"错误：日期格式不正确，应为 YYYY-MM-DD，得到 {date_str}")
        return False
    
    year_month = date_obj.strftime("%Y-%m")
    day = date_obj.strftime("%d")
    
    # 创建目录
    month_dir = ARCHIVES_DIR / year_month
    month_dir.mkdir(exist_ok=True)
    HEALTH_LOGS_DIR.mkdir(exist_ok=True)
    
    # 生成每日日程文件
    daily_template = read_template("daily-template.md")
    if daily_template:
        daily_content = replace_placeholders(daily_template, date_str)
        daily_file = month_dir / f"{day}.md"
        
        if daily_file.exists():
            print(f"提示：每日日程文件已存在 {daily_file}")
            choice = input("是否覆盖？(y/N): ").strip().lower()
            if choice != 'y':
                print("跳过生成每日日程")
            else:
                with open(daily_file, 'w', encoding='utf-8') as f:
                    f.write(daily_content)
                print(f"已生成每日日程：{daily_file}")
        else:
            with open(daily_file, 'w', encoding='utf-8') as f:
                f.write(daily_content)
            print(f"已生成每日日程：{daily_file}")
    
    # 生成健康追踪文件
    health_template = read_template("health-tracker.md")
    if health_template:
        health_content = replace_placeholders(health_template, date_str)
        health_file = HEALTH_LOGS_DIR / f"{date_str}.md"
        
        if health_file.exists():
            print(f"提示：健康追踪文件已存在 {health_file}")
            choice = input("是否覆盖？(y/N): ").strip().lower()
            if choice != 'y':
                print("跳过生成健康追踪")
            else:
                with open(health_file, 'w', encoding='utf-8') as f:
                    f.write(health_content)
                print(f"已生成健康追踪：{health_file}")
        else:
            with open(health_file, 'w', encoding='utf-8') as f:
                f.write(health_content)
            print(f"已生成健康追踪：{health_file}")
    
    # 生成周回顾文件（如果是周日）
    if date_obj.weekday() == 6:  # 周日
        weekly_file = ARCHIVES_DIR / f"weekly-review-{date_str}.md"
        if not weekly_file.exists():
            weekly_content = f"""# 📊 周健康与工作回顾 ({date_str})

> {date_obj - timedelta(days=6)} 至 {date_str} 的总结

## 📈 健康数据汇总

### 血糖控制
- **平均空腹血糖**：___ mmol/L
- **平均餐后血糖**：___ mmol/L
- **达标天数**：___/7 天
- **最佳控制日**：________________________

### 体重变化
- **周初体重**：___ kg
- **周末体重**：___ kg
- **变化**：___ kg (⬆️增加 / ⬇️减少)
- **趋势**：________________________

### 运动执行
- **有氧运动天数**：___/7 天
- **平均每日步数**：___ 步
- **力量训练次数**：___ 次
- **运动坚持度**：⭐️⭐️⭐️⭐️⭐️ (1-5星)

## 💻 工作与生产力

### 任务完成
- **计划任务数**：___ 个
- **完成任务数**：___ 个
- **完成率**：___%
- **主要成就**：________________________

### ADHD 管理
- **最佳专注日**：________________________
- **最大挑战**：________________________
- **有效策略**：________________________
- **需要改进**：________________________

### 时间使用分析
- **深度工作时间**：___ 小时
- **会议沟通时间**：___ 小时
- **学习成长时间**：___ 小时
- **休息恢复时间**：___ 小时

## 🎯 目标进展

### 健康目标
1. ________________________ → 进度：___%
2. ________________________ → 进度：___%
3. ________________________ → 进度：___%

### 工作目标
1. ________________________ → 进度：___%
2. ________________________ → 进度：___%
3. ________________________ → 进度：___%

### 个人成长
1. ________________________ → 进度：___%
2. ________________________ → 进度：___%
3. ________________________ → 进度：___%

## 📝 经验教训

### 成功经验
1. ________________________
2. ________________________
3. ________________________

### 困难挑战
1. ________________________
2. ________________________
3. ________________________

### 改进方案
1. ________________________
2. ________________________
3. ________________________

## 🏆 成就庆祝

### 本周亮点
1. ________________________
2. ________________________
3. ________________________

### 自我肯定
> 这周我做得好的地方：________________________

### 适当奖励
> 为这周的努力，我奖励自己：________________________

## 📅 下周计划

### 健康重点
1. ________________________
2. ________________________
3. ________________________

### 工作重点
1. ________________________
2. ________________________
3. ________________________

### 特别安排
- **重要事项**：________________________
- **健康检查**：________________________
- **休息时间**：________________________

## 🔄 系统调整

### 日程系统优化
- **有效的**：________________________
- **需要调整的**：________________________
- **新增功能**：________________________

### 提醒设置调整
- **增加提醒**：________________________
- **减少提醒**：________________________
- **时间调整**：________________________

### 模板改进建议
1. ________________________
2. ________________________
3. ________________________

---
*生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
*下周目标：继续进步，保持平衡*"""
            
            with open(weekly_file, 'w', encoding='utf-8') as f:
                f.write(weekly_content)
            print(f"已生成周回顾：{weekly_file}")
    
    return True

def setup_reminders():
    """设置提醒系统（需要 OpenClaw 环境）"""
    print("\n" + "="*50)
    print("提醒系统设置")
    print("="*50)
    
    print("""
要设置自动提醒，你需要：
1. 确保 OpenClaw 正在运行
2. 配置 QQ Bot 连接
3. 根据 config/reminders.json 设置定时任务

手动设置提醒示例：
openclaw cron add --name "晨间血糖提醒" --at "08:00" --session isolated \\
  --message "早上好！该测量空腹血糖了～" --deliver --channel qqbot \\
  --to "你的QQ用户ID"

你可以使用 scripts/setup-reminders.sh 自动设置（需要修改配置）
""")

def main():
    """主函数"""
    print("="*50)
    print("每日日程系统生成工具")
    print("="*50)
    
    # 检查参数
    if len(sys.argv) > 1:
        date_str = sys.argv[1]
    else:
        date_str = datetime.now().strftime("%Y-%m-%d")
    
    print(f"生成日期：{date_str}")
    print(f"项目目录：{BASE_DIR}")
    
    # 生成文件
    if generate_daily_files(date_str):
        print("\n✅ 文件生成完成！")
        
        # 显示生成的文件
        print("\n📁 生成的文件：")
        year_month = datetime.strptime(date_str, "%Y-%m-%d").strftime("%Y-%m")
        day = datetime.strptime(date_str, "%Y-%m-%d").strftime("%d")
        
        daily_file = ARCHIVES_DIR / year_month / f"{day}.md"
        health_file = HEALTH_LOGS_DIR / f"{date_str}.md"
        
        if daily_file.exists():
            print(f"  • 每日日程：{daily_file}")
        if health_file.exists():
            print(f"  • 健康追踪：{health_file}")
        
        # 提醒设置
        setup_reminders()
        
        print("\n🎯 使用建议：")
        print("1. 早晨填写每日日程的健康检查部分")
        print("2. 工作中按时间块安排任务")
        print("3. 按时测量血糖并记录")
        print("4. 晚间进行复盘总结")
        print("5. 周日进行周回顾")
        
        print("\n💡 提示：你可以编辑 config/preferences.md 个性化系统")
    else:
        print("\n❌ 文件生成失败")
        sys.exit(1)

if __name__ == "__main__":
    main()