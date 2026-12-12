"""把 参考文献/references.bib 转成便于阅读的 参考文献/文献列表.md。

用法：python3 工具/生成文献列表.py

references.bib 是给排版软件用的 BibTeX 格式，不方便直接阅读；
本脚本按文件中的分组注释（以 "% ----" 开头的行）分组，生成一张中文表格。
修改 references.bib 后重新运行本脚本；不要手工编辑 文献列表.md。
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
BIB = ROOT / "参考文献" / "references.bib"
OUT = ROOT / "参考文献" / "文献列表.md"

ENTRY = re.compile(r"@(\w+)\{([^,]+),(.*?)\n\}", re.S)
FIELD = re.compile(r"^\s*(\w+)\s*=\s*\{(.*)\},?\s*$", re.M)


def clean(text: str) -> str:
    text = re.sub(r"\\[\"']\{?(\w)\}?", r"\1", text)  # W{\"a}tzel -> Watzel 的简化处理
    text = text.replace("{", "").replace("}", "").replace("--", "–")
    return text.replace("|", "\\|").strip()


def authors(raw: str) -> str:
    names = [a.strip() for a in clean(raw).split(" and ")]
    if names and names[-1] == "others":
        return "、".join(names[:-1]) + " 等"
    return "、".join(names)


def main() -> None:
    text = BIB.read_text(encoding="utf-8")
    groups = []  # [(标题, [条目])]
    current = ("初建时录入（2026-11-25、26）", [])
    groups.append(current)
    pos = 0
    for line_match in re.finditer(r"^% ----\s*(.*?)\s*-*\s*$|^@", text, re.M):
        if line_match.group(0).startswith("%"):
            current = (line_match.group(1), [])
            groups.append(current)
            continue
        m = ENTRY.match(text, line_match.start())
        if not m:
            continue
        kind, key, body = m.groups()
        f = {k: v for k, v in FIELD.findall(body)}
        venue = clean(f.get("journal", ""))
        if venue:
            venue += f" {f.get('volume', '')}, {clean(f.get('pages', ''))}".rstrip(", ")
        links = []
        if f.get("doi"):
            links.append(f"[DOI](https://doi.org/{f['doi']})")
        if f.get("eprint"):
            links.append(f"[arXiv:{f['eprint']}](https://arxiv.org/abs/{f['eprint']})")
        current[1].append(
            f"| {key} | {authors(f.get('author', ''))} | {f.get('year', '')} | {clean(f.get('title', ''))} | "
            f"{venue or '预印本'} | {' '.join(links)} | {clean(f.get('note', ''))} |"
        )
    total = sum(len(g[1]) for g in groups)
    lines = [
        "# 文献列表",
        "",
        "> 本文件由 `工具/生成文献列表.py` 从 [references.bib](references.bib) 自动生成，请勿手工编辑。",
        "> references.bib 是给排版软件用的格式；日常查阅看本文件即可。",
        "",
        f"共 {total} 条。收录范围见 [方法](../方法/README.md) 第四节第 4 条：约束清单、探索记录、构建课题和背景中引用的文献。",
        "灵感条目引用的文献写在各条目末尾，不在这里。",
        "",
    ]
    for title, rows in groups:
        if not rows:
            continue
        lines += [f"## {title}（{len(rows)} 条）", "",
                  "| 键 | 作者 | 年份 | 标题 | 期刊 | 链接 | 用途 / 备注 |",
                  "|---|---|---|---|---|---|---|", *rows, ""]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"已生成文献列表：{total} 条")


if __name__ == "__main__":
    main()
