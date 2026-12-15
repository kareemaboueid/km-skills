import sys
from pathlib import Path

from skills_ref import validate


ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / "skills"


def main() -> int:
    if not SKILLS_ROOT.is_dir():
        print("The skills/ directory was not found.", file=sys.stderr)
        return 1

    failed = False
    skill_files = sorted(SKILLS_ROOT.rglob("SKILL.md"))
    if not skill_files:
        print("No SKILL.md files were found under skills/.", file=sys.stderr)
        return 1

    seen_names: dict[str, Path] = {}
    for skill_file in skill_files:
        relative_parts = skill_file.relative_to(SKILLS_ROOT).parts
        if len(relative_parts) != 3:
            failed = True
            print(
                f"Invalid layout: {skill_file.relative_to(ROOT)} "
                "(expected skills/<category>/<skill>/SKILL.md)",
                file=sys.stderr,
            )
            continue

        skill_dir = skill_file.parent
        previous = seen_names.get(skill_dir.name)
        if previous is not None:
            failed = True
            print(
                f"Duplicate skill name '{skill_dir.name}' in "
                f"{previous.relative_to(SKILLS_ROOT).parent} and "
                f"{skill_dir.relative_to(SKILLS_ROOT).parent}.",
                file=sys.stderr,
            )
        else:
            seen_names[skill_dir.name] = skill_dir

        problems = validate(skill_dir)
        if problems:
            failed = True
            print(
                f"Invalid skill: {skill_dir.relative_to(SKILLS_ROOT)}",
                file=sys.stderr,
            )
            for problem in problems:
                print(f"  - {problem}", file=sys.stderr)
        else:
            print(f"Valid skill: {skill_dir.relative_to(SKILLS_ROOT)}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
