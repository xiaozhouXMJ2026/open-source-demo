#!/usr/bin/env python3
"""命令行文本统计器。

只使用 Python 标准库，可以统计文本的行数、段落数、字符数、
英文/数字词数、中文字符数和高频词。
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path


WORD_PATTERN = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
CJK_PATTERN = re.compile(r"[\u4e00-\u9fff]")


def build_parser():
    parser = argparse.ArgumentParser(
        description="统计一段文本或一个 UTF-8 文件的行数、词数、字符数等信息。"
    )
    source = parser.add_mutually_exclusive_group()
    source.add_argument("file", nargs="?", help="要统计的 UTF-8 文本文件")
    source.add_argument("-t", "--text", help="直接统计指定文本")
    parser.add_argument(
        "-n",
        "--top",
        type=int,
        default=5,
        help="显示高频英文/数字词的数量（默认：5）",
    )
    return parser


def read_input(file_name, text):
    if text is not None:
        return text, "命令行文本"
    if file_name:
        path = Path(file_name)
        try:
            return path.read_text(encoding="utf-8-sig"), str(path)
        except FileNotFoundError:
            raise SystemExit(f"错误：找不到文件：{path}")
        except UnicodeDecodeError:
            raise SystemExit(f"错误：文件不是 UTF-8 文本：{path}")
        except OSError as exc:
            raise SystemExit(f"错误：无法读取文件 {path}：{exc}")
    if sys.stdin.isatty():
        print(
            "请输入要统计的文本，输入完成后按 Ctrl+D（Windows 上为 Ctrl+Z 后回车）：",
            file=sys.stderr,
        )
    try:
        return sys.stdin.read(), "标准输入"
    except OSError as exc:
        raise SystemExit(f"错误：无法读取标准输入：{exc}")


def count_paragraphs(text):
    return len([block for block in re.split(r"\n\s*\n", text.strip()) if block.strip()])


def analyze(text):
    lines = text.splitlines()
    words = WORD_PATTERN.findall(text)
    cjk_chars = CJK_PATTERN.findall(text)
    word_counts = Counter(word.lower() for word in words if len(word) > 1)
    return {
        "lines": len(lines),
        "paragraphs": count_paragraphs(text),
        "characters": len(text),
        "non_whitespace": sum(not char.isspace() for char in text),
        "words": len(words),
        "cjk": len(cjk_chars),
        "longest_line": max((len(line) for line in lines), default=0),
        "word_counts": word_counts,
    }


def print_report(text, source, top):
    stats = analyze(text)
    print("文本统计结果")
    print("=" * 30)
    print(f"来源：{source}")
    print(f"行数：{stats['lines']}")
    print(f"段落数：{stats['paragraphs']}")
    print(f"字符数（含空白）：{stats['characters']}")
    print(f"字符数（不含空白）：{stats['non_whitespace']}")
    print(f"英文/数字词数：{stats['words']}")
    print(f"中文字符数：{stats['cjk']}")
    print(f"最长行字符数：{stats['longest_line']}")
    if stats["word_counts"]:
        print(f"高频英文/数字词 Top {top}：")
        for word, count in stats["word_counts"].most_common(top):
            print(f"  {word}: {count}")
    else:
        print("高频英文/数字词：无")


def main():
    parser = build_parser()
    args = parser.parse_args()
    if args.top < 1:
        parser.error("--top 必须是大于 0 的整数")
    text, source = read_input(args.file, args.text)
    print_report(text, source, args.top)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
