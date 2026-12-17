"""Check the published example and build the offline distribution. Python 3.9+."""

import argparse
from collections import Counter
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "dist" / "one-bite.skill"
FILES = ("SKILL.md", "LICENSE", "agents/openai.yaml",
         "references/practice.md", "references/formats.md")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def table(name):
    for line in read("examples/lawyer/" + name).splitlines():
        if line.startswith("| "):
            yield [cell.strip() for cell in line.strip("|").split("|")]


def check_evidence():
    sources = {}
    urls = set()
    for cells in table("sources.md"):
        code = cells[0]
        if not re.fullmatch(r"[GPL]\d+", code):
            continue
        require(code not in sources, "duplicate " + code)
        match = re.search(r"\]\((https://[^)]+)\)", cells[-2])
        require(match, "missing source for " + code)
        urls.add(match.group(1).split("#")[0])
        sources[code] = cells
    samples = {k: v for k, v in sources.items() if k.startswith("P")}
    require(len(samples) == 15 and len({v[1] for v in samples.values()}) == 13,
            "check sample or team count")
    require(Counter(v[2] for v in samples.values()) ==
            {"项目文件": 3, "项目自述": 8, "流程自述": 2, "示范": 2}, "check sample types")
    require(Counter(k[0] for k in sources) == {"P": 15, "L": 6, "G": 3},
            "check source counts")
    failed = re.findall(r"^- X\d+ .*?(https://[^\s\x60]+)",
                        read("examples/lawyer/sources.md"), re.M)
    require(len(urls) == 22 and len(urls.union(failed)) == 30, "check total reads")
    grades = Counter()
    ids = []
    used = set()
    for cells in table("README.md"):
        if not cells[0].isdigit():
            continue
        number, grade, action, exercise, evidence = cells
        ids.append(int(number))
        keys = set(re.findall(r"\[([GP]\d+)\]", evidence))
        require(keys and keys <= sources.keys() and action and exercise, number)
        used.update(keys)
        grades[grade] += 1
        if grade == "重复":
            records = [samples[k] for k in keys if k in samples and samples[k][2] != "示范"]
            require(len(records) >= 3 and len({r[1] for r in records}) >= 2,
                    "too few adoption records in " + number)
        if grade == "多源":
            teams = {"G1": "天同", "G2": "天津张盈", "G3": "全国律协"}
            require(len({teams[k] if k in teams else samples[k][1] for k in keys}) >= 2,
                    "too few sources in " + number)
    require(samples.keys() <= used, "unreferenced sample")
    require(ids == list(range(1, 41)), "check numbering")
    require(grades == {"重复": 4, "多源": 8, "参考": 28}, "check grades")


def check_documents():
    skill = read("SKILL.md")
    require(re.match(r"^---\nname: one-bite\ndescription: [^\n]{1,1024}\n---\n", skill),
            "unexpected front matter")
    require("$one-bite" in read("agents/openai.yaml"), "missing example invocation")
    require("One Bite contributors" in read("LICENSE"), "missing attribution")
    for name in ("README.md", "evaluation.md", "examples/lawyer/README.md",
                 "examples/lawyer/sources.md", *FILES):
        for href in re.findall(r"\]\(([^)]+)\)", read(name)):
            if href.startswith("https://"):
                continue
            path, _, fragment = href.partition("#")
            target = (ROOT / name).parent / path if path else ROOT / name
            require(target.is_file() and ROOT in target.resolve().parents, href)
            if fragment:
                headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                require(fragment in headings, href)
            if name in FILES:
                require(target.resolve().relative_to(ROOT).as_posix() in FILES, href)


def package():
    # Fixed names, timestamps, modes and uncompressed bytes for repeatable builds.
    buf = BytesIO()
    with ZipFile(buf, "w") as archive:
        for name in FILES:
            info = ZipInfo("one-bite/" + name, date_time=(2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, read(name).encode("utf-8"))
    with ZipFile(buf) as archive:
        require(archive.testzip() is None, "CRC mismatch")
        require(archive.namelist() == ["one-bite/" + n for n in FILES], "unexpected member")
    return buf.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="rebuild dist/one-bite.skill")
    args = parser.parse_args()
    check_evidence()
    check_documents()
    data = package()
    if args.build:
        BUNDLE.parent.mkdir(exist_ok=True)
        BUNDLE.write_bytes(data)
    require(BUNDLE.read_bytes() == data, "different archive, rebuild with --build")
    print("OK: 30 reads, 15 samples, 13 teams, 40 moves, 5 packaged files")
    print("SHA256", sha256(data).hexdigest())


if __name__ == "__main__":
    main()
