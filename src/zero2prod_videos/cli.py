"""项目脚手架 CLI：列出和校验 stage / part 目录。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
STAGES_DIR = ROOT / "stages"


def load_stages() -> list[dict]:
    manifests = []
    for path in sorted(STAGES_DIR.glob("*/stage.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        data["_manifest_path"] = path
        manifests.append(data)
    return manifests


def cmd_list(_args: argparse.Namespace) -> int:
    stages = load_stages()
    print(f"共 {len(stages)} 个 stage：\n")
    for st in stages:
        parts = ", ".join(st.get("parts", []))
        print(f"stage {st['stage']:>2}  {st['slug']}")
        print(f"          branch: {st.get('branch')}")
        print(f"          parts : {parts}")
        print(f"          output: {st.get('output')}")
    return 0


def cmd_validate(_args: argparse.Namespace) -> int:
    errors: list[str] = []
    stages = load_stages()
    if not stages:
        errors.append("stages/ 下没有找到任何 stage.yaml")

    for st in stages:
        manifest = st["_manifest_path"]
        for key in ("stage", "slug", "branch", "source_doc", "output", "parts"):
            if key not in st:
                errors.append(f"{manifest}: 缺少字段 {key}")
        source_doc = ROOT / str(st.get("source_doc", ""))
        if not source_doc.is_file():
            errors.append(f"{manifest}: source_doc 不存在：{source_doc}")
        for part in st.get("parts", []):
            part_dir = manifest.parent / "parts" / part
            if not part_dir.is_dir():
                errors.append(f"{manifest}: part 目录不存在：{part_dir}")
                continue
            script_path = part_dir / "script.yaml"
            if not script_path.is_file():
                errors.append(f"{part_dir}: 缺少 script.yaml")
                continue
            try:
                script = yaml.safe_load(script_path.read_text(encoding="utf-8")) or {}
            except yaml.YAMLError as exc:
                errors.append(f"{script_path}: YAML 解析失败：{exc}")
                continue
            refs = []
            code = script.get("code") or {}
            if "file" in code:
                refs.append(code["file"])
            for block in (script.get("blocks") or {}).values():
                if "file" in block:
                    refs.append(block["file"])
            if not refs:
                errors.append(f"{script_path}: 没有声明代码文件")
            for ref in refs:
                target = (part_dir / ref).resolve()
                if not target.is_file():
                    errors.append(f"{script_path}: 代码文件不存在：{ref}")
            segments = script.get("segments") or []
            if not segments:
                errors.append(f"{script_path}: 没有 segments")
            for seg in segments:
                if "id" not in seg or "duration" not in seg or "text" not in seg:
                    errors.append(f"{script_path}: segment 缺少 id/duration/text：{seg.get('id', '?')}")

    if errors:
        for err in errors:
            print(f"✗ {err}", file=sys.stderr)
        print(f"\n{len(errors)} 个问题", file=sys.stderr)
        return 1

    print(f"✓ 校验通过：{len(stages)} 个 stage，{sum(len(s.get('parts', [])) for s in stages)} 个 part")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="zv", description="Zero To Production 视频项目工具")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="列出所有 stage 和 part").set_defaults(func=cmd_list)
    sub.add_parser("validate", help="校验 stage 目录、script.yaml 与代码文件").set_defaults(func=cmd_validate)
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
