#!/usr/bin/env python3
"""
简化版每日日程生成脚本
极简模板：日期 + 板块（工作/生活/学习/身体） + 状态
"""

import os
import sys
from datetime import datetime
from pathlib import Path

# 配置
BASE_DIR = Path(__file__).parent.parent
TEMPLATES_DIR = BASE_DIR / "templates"
ARCHIVES_DIR = BASE_DIR / "archives"

# 星期映射
WEEKDAYS = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]

def read_template(template_name):
    """读取模板文件"""
    template_path = TEMPLATES_DIR / template_name
    if not template_path.exists():
        print(f"错误：模板文件不存在 {template_path}")
        return None
    
    with open(template_path, 'r', encoding='utf-8') as f:
        return f.read()

def replace_placeholders(content, date_str, date_obj):
    """替换模板中的占位符"""
    now = datetime.now()
    weekday = WEEKDAYS[date_obj.weekday()]
    
    replacements = {
        "{{日期}}": date_str,
        "{{星期}}": weekday,
        "{{生成时间}}": now.strftime("%Y-%m-%d %H:%M:%S")
    }
    
    for placeholder, value in replacements.items():
        content = content.replace(placeholder, value)
    
    return content

def generate_simple_daily(date_str=None):
    """生成简化版每日文件"""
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
    
    # 生成简化版每日文件
    template = read_template("simple-daily.md")
    if template:
        content = replace_placeholders(template, date_str, date_obj)
        daily_file = month_dir / f"simple-{day}.md"
        
        if daily_file.exists():
            print(f"提示：文件已存在 {daily_file}")
            choice = input("是否覆盖？(y/N): ").strip().lower()
            if choice != 'y':
                print("跳过生成")
                return True
        
        with open(daily_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ 已生成简化版日程：{daily_file}")
        
        # 显示文件内容预览
        print("\n📄 文件内容预览：")
        print("="*50)
        lines = content.split('\n')[:15]  # 只显示前15行
        for line in lines:
            print(line)
        if len(content.split('\n')) > 15:
            print("...（完整内容请查看文件）")
        print("="*50)
        
        return True
    else:
        print("❌ 无法读取模板")
        return False

def main():
    """主函数"""
    print("="*50)
    print("简化版每日日程生成工具")
    print("="*50)
    
    # 检查参数
    if len(sys.argv) > 1:
        date_str = sys.argv[1]
    else:
        date_str = datetime.now().strftime("%Y-%m-%d")
    
    print(f"生成日期：{date_str}")
    print(f"模板：simple-daily.md")
    print(f"结构：日期 + 板块（工作/生活/学习/身体） + 状态")
    
    # 生成文件
    if generate_simple_daily(date_str):
        print("\n🎯 使用说明：")
        print("1. 填写每个板块的任务")
        print("2. 标记状态：🔄 进行中 | ✅ 已完成 | ❌ 已取消")
        print("3. 晚间进行简短复盘")
        print("4. 确定明日重点")
        
        print("\n💡 提示：")
        print("• 每个板块建议不超过4个任务")
        print("• 优先完成'今日重点'任务")
        print("• 状态及时更新，避免堆积")
        
        print("\n🚀 开始你的高效一天吧！")
    else:
        print("\n❌ 文件生成失败")
        sys.exit(1)

if __name__ == "__main__":
    main()