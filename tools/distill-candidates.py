#!/usr/bin/env python3
"""
transcript/LOG → 判断卡 管线 · 第 1 阶段：候选抽取（机械活，零判断）

设计纪律（严格两段式）：
- 本脚本只做机械活：按行类前缀筛选、关键词打标、带行号抽原文。
- 本脚本**不做任何判断**：不总结、不评级、不生成卡、不决定哪条有用。
- 判断（蒸馏成 触发→规则→出处→梯子 的判断卡）由判定端（本节点）读候选包后人工完成。

用法:
  python distill-candidates.py <输入文件> [--out <输出文件>] [--kinds 判断,更正] [--signals 必须,不能,...]

输入：带 `- [前缀] 内容` 行结构的 LOG / 正本账 / transcript 清洗稿。
输出：候选原文包（markdown），每条带行号 + 命中信号 + 逐字原文，供判定端蒸馏。
"""
import argparse
import os
import re
import sys

DEFAULT_KINDS = ['判断', '更正', '闭环']  # 高价值行类（事实/待定默认不抽，除非指定）
DEFAULT_SIGNALS = [
    '不能', '不要', '不许', '必须', '应该', '其实', '不是', '而是', '以为', '错了',
    '纠正', '误区', '陷阱', '关键', '原则', '永远', '绝不', '否则', '只有当', '前提是',
    '存了不算数', '能唤起', '盲从', '先问', '验证', '实测', '闭环',
]


def extract(path, kinds, signals, min_hits=1):
    with open(path, encoding='utf-8', errors='ignore') as f:
        lines = f.read().split('\n')
    candidates = []
    for i, line in enumerate(lines, 1):
        m = re.match(r'^\s*[-*]\s*\[([^\]]+)\]\s*(.*)$', line)
        if not m:
            continue
        kind, text = m.group(1).strip(), m.group(2).strip()
        if kinds and kind not in kinds:
            continue
        hits = [s for s in signals if s in text]
        if len(hits) < min_hits:
            continue
        candidates.append({
            'line': i, 'kind': kind, 'text': text, 'hits': hits,
        })
    return candidates


def render(candidates, src, path_out):
    with open(path_out, 'w', encoding='utf-8') as f:
        f.write('# 候选原文包 · 第1阶段抽取（零判断）\n\n')
        f.write('> 来源：`%s`\n' % src)
        f.write('> 本文件由脚本机械抽取，**未经任何判断/评级/总结**。命中信号仅作定位提示，不代表有用。\n')
        f.write('> 下一步：判定端（本节点）逐条读，蒸馏成「触发→规则→出处→梯子」判断卡；未用的标注跳过原因，不静默丢弃。\n\n')
        f.write('共 %d 条候选（按原文行号排序）\n\n' % len(candidates))
        f.write('---\n\n')
        for c in candidates:
            f.write('## L%d [%s] 命中:%s\n\n' % (c['line'], c['kind'], '/'.join(c['hits'])))
            f.write('> %s\n\n' % c['text'].replace('\n', ' '))
    return path_out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input', help='输入文件路径')
    ap.add_argument('--out', help='输出文件路径')
    ap.add_argument('--kinds', default=','.join(DEFAULT_KINDS), help='抽取的行类前缀，逗号分隔')
    ap.add_argument('--signals', default=','.join(DEFAULT_SIGNALS), help='命中信号词，逗号分隔')
    ap.add_argument('--min-hits', type=int, default=1, help='最少命中信号数')
    args = ap.parse_args()

    if not os.path.exists(args.input):
        print('ERROR: 输入不存在', args.input)
        sys.exit(1)
    kinds = [k.strip() for k in args.kinds.split(',') if k.strip()]
    signals = [s.strip() for s in args.signals.split(',') if s.strip()]
    out = args.out or (os.path.splitext(args.input)[0] + '-候选包.md')

    cands = extract(args.input, kinds, signals, args.min_hits)
    render(cands, args.input, out)
    print('抽取完成：%d 条候选 → %s' % (len(cands), out))
    # 机械统计，不做判断
    from collections import Counter
    kc = Counter(c['kind'] for c in cands)
    print('行类分布：', dict(kc))


if __name__ == '__main__':
    main()
