#!/usr/bin/env python3
"""md-stats: 简单的 Markdown 文本统计与空行清理工具"""

import argparse
import re
from pathlib import Path


def count_stats(text: str) -> dict:
    chinese_chars = re.findall(r"[\u4e00-\u9fff]", text)
    english_words = re.findall(r"[A-Za-z0-9_]+", text)
    lines = text.splitlines()
    non_empty_lines = [line for line in lines if line.strip()]

    read_minutes = len(chinese_chars) / 300 + len(english_words) / 200
    read_minutes = max(1, round(read_minutes)) if (chinese_chars or english_words) else 0

    return {
        "中文字符数": len(chinese_chars),
        "英文/数字词数": len(english_words),
        "总字符数": len(text),
        "总行数": len(lines),
        "非空行数": len(non_empty_lines),
        "预计阅读时间(分钟)": read_minutes,
    }


def clean_markdown(text: str) -> str:
    lines = [line.rstrip() for line in text.splitlines()]
    cleaned = []
    prev_empty = False
    for line in lines:
        is_empty = (line == "")
        if is_empty and prev_empty:
            continue
        cleaned.append(line)
        prev_empty = is_empty
    return "\n".join(cleaned).strip() + "\n"


def main():
    parser = argparse.ArgumentParser(description="Markdown 文本统计与清理工具")
    parser.add_argument("file", help="要处理的 Markdown 文件路径")
    parser.add_argument("--clean", action="store_true", help="生成清理后的文件")
    parser.add_argument("-o", "--output", help="清理后保存路径")
    args = parser.parse_args()

    input_path = Path(args.file)
    if not input_path.exists():
        print(f"错误：找不到文件 {input_path}")
        return

    text = input_path.read_text(encoding="utf-8")

    if args.clean:
        result = clean_markdown(text)
        output_path = Path(args.output) if args.output else input_path.with_suffix(".cleaned.md")
        output_path.write_text(result, encoding="utf-8")
        print(f"已清理并保存到：{output_path}")
        return

    stats = count_stats(text)
    print(f"文件：{input_path}")
    print("-" * 28)
    for key, value in stats.items():
        print(f"{key:<12}: {value}")


if __name__ == "__main__":
    main()