#!/usr/bin/env python3
"""シンプルなToDo管理CLI。データは todo.json に保存されます。"""
import argparse
import json
import sys
from pathlib import Path

DB = Path("todo.json")
CLI_DESCRIPTION = "シンプルなToDo CLI"
INVALID_NUMBER_MESSAGE = "番号が正しくありません"


def load():
    return json.loads(DB.read_text(encoding="utf-8")) if DB.exists() else []


def save(items):
    DB.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")


def paint(text, code):
    return f"\033[{code}m{text}\033[0m" if sys.stdout.isatty() else text


def show(items, args):
    shown = [(i, t) for i, t in enumerate(items, 1)
             if not (args.done and not t["done"]) and not (args.todo and t["done"])]
    if args.md:
        for _, t in shown:
            print(f"- [{'x' if t['done'] else ' '}] {t['text']}")
        return
    if not items:
        print(paint("📭 タスクはありません。add で追加しましょう", "2"))
        return
    print(paint("📋 ToDo", "1;36"))
    print(paint("─" * 30, "2"))
    for i, t in shown:
        if t["done"]:
            print(f"{paint(f'{i:>2}', '2')}  ✅ {paint(t['text'], '2;9')}")
        else:
            print(f"{paint(f'{i:>2}', '36')}  ⬜ {t['text']}")
    done = sum(t["done"] for t in items)
    pct = done * 100 // len(items)
    bar = "█" * (pct // 10) + "░" * (10 - pct // 10)
    print(paint("─" * 30, "2"))
    print(f"{paint(bar, '32')} {pct}%  ({done}/{len(items)} 完了)")


def main():
    p = argparse.ArgumentParser(description=CLI_DESCRIPTION)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add", help="タスクを追加")
    a.add_argument("text")
    l = sub.add_parser("list", help="一覧表示")
    l.add_argument("--md", action="store_true", help="Markdownのチェックリスト形式で表示")
    g = l.add_mutually_exclusive_group()
    g.add_argument("--done", action="store_true", help="完了済みのみ表示")
    g.add_argument("--todo", action="store_true", help="未完了のみ表示")
    d = sub.add_parser("done", help="完了にする")
    d.add_argument("number", type=int)
    args = p.parse_args()

    items = load()
    if args.cmd == "add":
        items.append({"text": args.text, "done": False})
        save(items)
        print(f"➕ 追加しました: {args.text}")
    elif args.cmd == "list":
        show(items, args)
    elif args.cmd == "done":
        if not 1 <= args.number <= len(items):
            handle_error(INVALID_NUMBER_MESSAGE)
        items[args.number - 1]["done"] = True
        save(items)
        print(f"🎉 完了にしました: {items[args.number - 1]['text']}")


def handle_error(message):
    raise SystemExit(message)


if __name__ == "__main__":
    main()
