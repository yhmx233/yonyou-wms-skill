"""Replay a zero-opening, isolated inventory batch in input order."""
import csv
import sys
from collections import Counter


def replay(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, []) != "id,order,sku,location,lot,event,qty".split(","):
        raise ValueError("表头与 demo.csv 不符")
    seen = set()
    stock, reserved, orders = Counter(), Counter(), Counter()
    for row in rows:
        error = f"第 {rows.line_num} 行"
        if len(row) != 7 or any(not x or x != x.strip() for x in row):
            raise ValueError(error + " 字段缺失、多余或有首尾空格")
        uid, order, sku, loc, lot, event, raw = row
        if uid in seen:
            raise ValueError(error + " 流水 ID 重复")
        seen.add(uid)
        if not raw.isdecimal() or int(raw) <= 0:
            raise ValueError(error + " 数量须为正整数")
        qty = int(raw)
        key = sku, loc, lot
        line = order, key
        if event == "IN":
            stock[key] += qty
        elif event == "RESERVE":
            if qty > stock[key] - reserved[key]:
                raise ValueError(error + " 可用库存不足")
            reserved[key] += qty
            orders[line] += qty
        elif event in ("RELEASE", "OUT"):
            if qty > orders[line]:
                raise ValueError(error + " 本单预占不足")
            orders[line] -= qty
            reserved[key] -= qty
            if event == "OUT":
                stock[key] -= qty
        else:
            raise ValueError(error + " 未知事件")
    if not seen:
        raise ValueError("没有流水")
    print(f"{len(seen)} 笔流水，{len(stock)} 个库存维度")
    for key, qty in sorted(stock.items()):
        print(key, "现存", qty, "预留", reserved[key], "可用", qty - reserved[key])
    for line, qty in orders.items():
        if qty:
            print("未结预占", line, qty)
    return 2 if any(orders.values()) else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python check.py FILE.csv")
    try:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as stream:
            sys.exit(replay(stream))
    except (OSError, ValueError, csv.Error) as exc:
        sys.exit(str(exc))
