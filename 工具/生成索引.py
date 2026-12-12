"""根据 灵感库/条目/ 下每个条目开头的字段表，重新生成 灵感库/索引.md 和 灵感库/分类索引.md。

用法：python3 工具/生成索引.py

- 索引.md：全部条目的总表和覆盖统计。
- 分类索引.md：按四个分类维度（方向、对象、用途、关联想法）分组列出条目。
  维度的取值是受控的，定义见 DIMENSIONS 和 灵感库/README.md；条目中出现表外取值时报错。
- 同时检查 灵感库/覆盖地图.md 是否收录了全部条目，漏收时给出警告（不报错）。
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIB = ROOT / "灵感库"
ENTRIES = LIB / "条目"
INDEX = LIB / "索引.md"
CLASSIFIED = LIB / "分类索引.md"
COVERAGE = LIB / "覆盖地图.md"

FIELDS = ["类型", "状态", "来源", "置信度", "可参考性", "标签", "方向", "对象", "用途", "关联想法"]

# 分类维度及其受控取值（顺序即在分类索引中的顺序）。修改时同步更新 灵感库/README.md。
DIMENSIONS = {
    "方向": [
        "真空结构", "光电子发射与时间", "推迟与动量传递", "物质的产生", "强场与非线性真空",
        "结构化环境中的真空", "精密检验", "底层理论", "真空能与引力", "基础", "标准模型背景",
    ],
    "对象": [
        "真空", "光子", "电子", "电荷", "场与势", "原子与束缚态", "介质与凝聚态",
        "时空与引力", "时间", "测量与诠释", "其他粒子与标准模型",
    ],
    "用途": ["约束", "机制与模型", "争议与开放", "反例与教训", "方法与工具", "图像与类比"],
    "关联想法": ["M001", "M002", "M003", "M004", "—"],
}
SEP = re.compile(r"[、,，]\s*")


def parse(path: pathlib.Path) -> dict:
    text = path.read_text(encoding="utf-8")
    title = text.split("\n", 1)[0].lstrip("# ").strip()
    code, _, name = title.partition(" ")
    info = {"编号": code, "名称": name, "文件": path.name}
    for m in re.finditer(r"^\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|$", text, re.M):
        k, v = m.group(1), m.group(2)
        if k in FIELDS and k not in info:
            info[k] = v
    missing = [k for k in FIELDS if k not in info]
    if missing:
        raise SystemExit(f"{path.name} 缺少字段：{'、'.join(missing)}（模板见 灵感库/模板.md）")
    for dim, allowed in DIMENSIONS.items():
        values = [v for v in SEP.split(info[dim]) if v]
        if not values:
            raise SystemExit(f"{path.name} 的\"{dim}\"为空")
        bad = [v for v in values if v not in allowed]
        if bad:
            raise SystemExit(
                f"{path.name} 的\"{dim}\"含有表外取值：{'、'.join(bad)}。"
                f"允许的取值：{'、'.join(allowed)}"
            )
        info[dim + "_list"] = values
    return info


def stats(rows: list) -> list:
    out = []
    for key in ("来源", "类型", "状态"):
        counts = {}
        for r in rows:
            counts[r[key]] = counts.get(r[key], 0) + 1
        parts = "；".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda x: -x[1]))
        out.append(f"- **{key}**：{parts}")
    for dim, allowed in DIMENSIONS.items():
        counts = {v: sum(v in r[dim + "_list"] for r in rows) for v in allowed}
        parts = "；".join(f"{k} {v}" for k, v in counts.items())
        out.append(f"- **{dim}**：{parts}")
    out.append("")
    return out


def link(r: dict) -> str:
    return f"[{r['编号']} {r['名称']}](条目/{r['文件']})"


def write_index(rows: list) -> None:
    lines = [
        "# 灵感库索引",
        "",
        "> 本文件由 `工具/生成索引.py` 自动生成，请勿手工编辑。按维度分组的列表见 [分类索引](分类索引.md)。",
        "",
        f"共 {len(rows)} 条。",
        "",
        "## 覆盖统计",
        "",
        "一个条目在\"方向\"\"对象\"\"用途\"\"关联想法\"中可以有多个取值，所以这几项的计数之和大于条目数。",
        "",
        *stats(rows),
        "## 全部条目",
        "",
        "| 编号 | 名称 | 类型 | 状态 | 来源 | 置信度 | 可参考性 | 方向 | 用途 | 标签 |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['编号']} | [{r['名称']}](条目/{r['文件']}) | {r['类型']} | {r['状态']} | "
            f"{r['来源']} | {r['置信度']} | {r['可参考性']} | {r['方向']} | {r['用途']} | {r['标签']} |"
        )
    INDEX.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_classified(rows: list) -> None:
    lines = [
        "# 灵感库分类索引",
        "",
        "> 本文件由 `工具/生成索引.py` 自动生成，请勿手工编辑。维度的定义见 [灵感库/README](README.md#分类维度)。",
        "",
        "四个维度：**方向**（属于哪个研究范围，对应目标第二节）、**对象**（讲的是什么东西）、"
        "**用途**（在研究中能拿它做什么）、**关联想法**（与作者的哪条想法直接相关）。",
        "",
        "常见用法：理论探索时，先按\"方向\"找到范围，再在其中按\"用途\"挑出\"约束\"（必须满足的事实）、"
        "\"机制与模型\"（可以借用的机制）和\"反例与教训\"（别人走过的弯路）。",
        "",
        "## 一、按方向，再按用途",
        "",
    ]
    for d in DIMENSIONS["方向"]:
        in_d = [r for r in rows if d in r["方向_list"]]
        lines += [f"### {d}（{len(in_d)} 条）", ""]
        for u in DIMENSIONS["用途"]:
            hit = [r for r in in_d if u in r["用途_list"]]
            if hit:
                lines.append(f"- **{u}**：" + "；".join(link(r) for r in hit))
        lines.append("")
    for n, dim in ((2, "对象"), (3, "关联想法"), (4, "用途")):
        lines += [f"## {'一二三四'[n-1]}、按{dim}", ""]
        for v in DIMENSIONS[dim]:
            hit = [r for r in rows if v in r[dim + "_list"]]
            if hit:
                label = "无直接关联" if v == "—" else v
                lines.append(f"- **{label}**（{len(hit)}）：" + "；".join(link(r) for r in hit))
        lines.append("")
    CLASSIFIED.write_text("\n".join(lines) + "\n", encoding="utf-8")


def check_coverage(rows: list) -> None:
    if not COVERAGE.exists():
        return
    text = COVERAGE.read_text(encoding="utf-8")
    seen = set(re.findall(r"L\d{3}", text))
    for a, b in re.findall(r"L(\d{3})–L(\d{3})", text):
        seen |= {f"L{k:03d}" for k in range(int(a), int(b) + 1)}
    lost = [r["编号"] for r in rows if r["编号"] not in seen]
    if lost:
        print(f"警告：覆盖地图未收录 {'、'.join(lost)}")


def main() -> None:
    rows = [parse(p) for p in sorted(ENTRIES.glob("L*.md"))]
    write_index(rows)
    write_classified(rows)
    check_coverage(rows)
    print(f"已生成索引与分类索引：{len(rows)} 条")


if __name__ == "__main__":
    main()
