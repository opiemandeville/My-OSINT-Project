import json
import os
import sys
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

def analyze_video(url):
    console.print(Panel(f"[bold cyan]正在深度分析视频链接:[/bold cyan]\n{url}", title="OSINT 任务启动"))
    
    # 抓取元数据
    console.print("[yellow]探测中... 正在剥离视频影子数据...[/yellow]")
    os.system(f"yt-dlp --dump-json {url} > meta.json")
    
    try:
        with open("meta.json", "r") as f:
            data = json.load(f)
        
        table = Table(title="[bold yellow]视频情报分析报告[/bold yellow]", border_style="blue")
        table.add_column("维度", style="cyan")
        table.add_column("详情", style="white")

        table.add_row("视频标题", data.get("title", "N/A"))
        table.add_row("上传频道", data.get("uploader", "N/A"))
        table.add_row("上传日期", data.get("upload_date", "N/A"))
        table.add_row("视频分类", data.get("categories", ["N/A"])[0])
        table.add_row("标签关键词", ", ".join(data.get("tags", []))[:50] + "...")
        table.add_row("坐标信息", str(data.get("location", "未标注/隐私保护")))
        table.add_row("原始分辨率", f"{data.get('width')}x{data.get('height')}")
        
        console.print(table)
        console.print("\n[bold green]分析完成！完整数据已记录在 meta.json[/bold green]")
        
    except Exception as e:
        console.print(f"[bold red]错误：无法解析数据。请检查链接或网络。[/bold red]")

if __name__ == "__main__":
    # 分析你提供的那个视频链接
    analyze_video("https://www.youtube.com/watch?v=1CFMDwNDa3I")
