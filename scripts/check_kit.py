"""Validate the workspace kit: skills, links, cross-references, and the router.

Run:  python -I C:/Users/hibub/workspace/_kit/scripts/check_kit.py
Exit code 0 when clean; 1 with one line per problem, each naming the fix.
Standard library only.
"""

import re
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
SKILLS = KIT / "skills"
KIT_ABS = "C:/Users/hibub/workspace/_kit/"

# Claude Code built-in commands and skills a kit skill must not shadow.
# Add to this list whenever a new built-in appears.
RESERVED = {
    "add-dir", "agents", "batch", "bug", "claude-api", "clear", "code-review",
    "compact", "config", "context", "cost", "dataviz", "debug", "doctor",
    "export", "fewer-permission-prompts", "help", "hooks", "init",
    "keybindings-help", "login", "logout", "loop", "mcp", "memory", "model",
    "permissions", "plan", "plugin", "plugin-authoring", "prototype",
    "research", "resume", "review", "rewind", "run", "schedule",
    "security-review", "simplify", "status", "statusline", "update-config",
    "usage", "verify",
}

# Context budget. Model-invoked descriptions and the workspace CLAUDE.md sit in
# every session's context window; everything else loads only when invoked.
DESCRIPTION_MAX = 200          # chars, per model-invoked skill
DESCRIPTIONS_TOTAL_MAX = 2600  # chars, all model-invoked skills together
WORKSPACE_CLAUDE_MD = KIT.parent / "CLAUDE.md"
WORKSPACE_CLAUDE_MD_MAX = 2400  # chars
BODY_MAX = 12000               # chars per SKILL.md body; disclose reference past this
CHARS_PER_TOKEN = 3.8

# Skills outside the kit that kit skills may name to the Skill tool.
EXTERNAL_MODEL_SKILLS = {"update-config", "schedule"}

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
ABS_RE = re.compile(re.escape(KIT_ABS) + r"[^\s`'\")<>]*")
SKILL_CALL_LINE_RE = re.compile(r"Skill tool")
# A skill name handed to the tool: `with "x"`, `for "x"`, `and "x"`.
QUOTED_NAME_RE = re.compile(r'(?:with|for|and)\s+"([a-z0-9]+(?:-[a-z0-9]+)*)"')
FENCE_RE = re.compile(r"^(```|~~~).*?^\1", re.S | re.M)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


def parse_frontmatter(text):
    """Return (fields, body) from a SKILL.md, or (None, text) without frontmatter."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    fields, current = {}, None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line[0] in " \t" and current:
            key, _, value = line.strip().partition(":")
            fields.setdefault(current, {})[key.strip()] = value.strip().strip('"')
            continue
        key, _, value = line.partition(":")
        current = key.strip()
        fields[current] = value.strip().strip('"') if value.strip() else {}
    return fields, text[end + 4:]


def load_skills(problems):
    skills = {}
    for folder in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        skill_md = folder / "SKILL.md"
        if not skill_md.exists():
            problems.append(f"{folder.name}: no SKILL.md; add one or delete the folder")
            continue
        fields, body = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        if fields is None:
            problems.append(f"{folder.name}: SKILL.md has no '---' frontmatter block")
            continue
        skills[folder.name] = (fields, body)
    return skills


def check_frontmatter(skills, problems):
    for name, (fields, _) in skills.items():
        declared = fields.get("name")
        if declared != name:
            problems.append(f"{name}: frontmatter name is {declared!r}; set it to the folder name")
        if not NAME_RE.match(name) or len(name) > 64:
            problems.append(f"{name}: name must be lowercase-hyphenated, at most 64 characters")
        if name in RESERVED:
            problems.append(f"{name}: shadows a Claude Code built-in; pick another leading word")
        description = fields.get("description")
        if not isinstance(description, str) or not description:
            problems.append(f"{name}: missing description")
        elif len(description) > 1024:
            problems.append(f"{name}: description is {len(description)} characters; cut it to 1024")
        if fields.get("disable-model-invocation") not in (None, "true", "false"):
            problems.append(f"{name}: disable-model-invocation must be true or false")


def is_user_invoked(fields):
    return fields.get("disable-model-invocation") == "true"


def check_files(skills, problems):
    """Relative links and absolute kit paths in every kit Markdown file resolve."""
    for md in sorted(KIT.rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        rel = md.relative_to(KIT).as_posix()
        prose = INLINE_CODE_RE.sub("", FENCE_RE.sub("", text))  # examples aren't links
        for target in LINK_RE.findall(prose):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            path = target.split("#", 1)[0]
            if path and not (md.parent / path).exists():
                problems.append(f"{rel}: link to missing file '{target}'")
        for raw in ABS_RE.findall(text):
            path = raw.rstrip(".,:;")
            if "<" in path or "*" in path:
                continue
            if not (KIT / path[len(KIT_ABS):]).exists():
                problems.append(f"{rel}: absolute path '{path}' does not exist")


def check_skill_calls(skills, problems):
    """Every name handed to the Skill tool exists and is model-invoked."""
    for name, (_, body) in skills.items():
        for line in body.splitlines():
            if not SKILL_CALL_LINE_RE.search(line):
                continue
            for target in QUOTED_NAME_RE.findall(line):
                if target in EXTERNAL_MODEL_SKILLS:
                    continue
                if target not in skills:
                    problems.append(f"{name}: calls unknown skill '{target}' via the Skill tool")
                elif is_user_invoked(skills[target][0]):
                    problems.append(
                        f"{name}: calls user-invoked '{target}' via the Skill tool; "
                        f"tell the user to type /{target}, or say 'Follow <its SKILL.md path>'"
                    )


def check_router(skills, problems):
    """The kit router names every skill, so it never lies by omission."""
    if "kit" not in skills:
        problems.append("kit: router skill missing")
        return
    router = skills["kit"][1]
    for name, (fields, _) in skills.items():
        if name == "kit":
            continue
        if is_user_invoked(fields):
            if f"/{name}" not in router:
                problems.append(f"kit: router never mentions user-invoked /{name}; add a row")
        elif f"`{name}`" not in router:
            problems.append(f"kit: router's model-invoked table lacks `{name}`; add a row")


def check_context_budget(skills, problems):
    """Keep the always-loaded cost small; return it in characters."""
    always_on = 0
    for name, (fields, body) in skills.items():
        if len(body) > BODY_MAX:
            problems.append(
                f"{name}: body is {len(body)} chars (max {BODY_MAX}); "
                "move reference only some branches need into a sibling file"
            )
        if is_user_invoked(fields):
            continue
        description = fields.get("description") or ""
        always_on += len(description)
        if len(description) > DESCRIPTION_MAX:
            problems.append(
                f"{name}: description is {len(description)} chars (max {DESCRIPTION_MAX} for "
                "model-invoked skills, which load every session); collapse synonym triggers"
            )
    if always_on > DESCRIPTIONS_TOTAL_MAX:
        problems.append(
            f"model-invoked descriptions total {always_on} chars (max {DESCRIPTIONS_TOTAL_MAX}); "
            "make a skill user-invoked or merge two"
        )
    if WORKSPACE_CLAUDE_MD.exists():
        size = len(WORKSPACE_CLAUDE_MD.read_text(encoding="utf-8"))
        always_on += size
        if size > WORKSPACE_CLAUDE_MD_MAX:
            problems.append(
                f"workspace CLAUDE.md is {size} chars (max {WORKSPACE_CLAUDE_MD_MAX}); "
                "it loads into every project's sessions, so move detail behind a pointer"
            )
    return always_on


def check_upstream_index(skills, problems):
    index = KIT / "UPSTREAM.md"
    if not index.exists():
        problems.append("UPSTREAM.md missing; it maps kit skills to their upstream sources")
        return
    text = index.read_text(encoding="utf-8")
    for name in skills:
        if f"`{name}`" not in text:
            problems.append(f"UPSTREAM.md: no row for `{name}`")


def main():
    problems = []
    skills = load_skills(problems)
    check_frontmatter(skills, problems)
    check_files(skills, problems)
    check_skill_calls(skills, problems)
    check_router(skills, problems)
    check_upstream_index(skills, problems)
    always_on = check_context_budget(skills, problems)
    if problems:
        print(f"check_kit: {len(problems)} problem(s)")
        for p in problems:
            print(f"  - {p}")
        return 1
    user = sum(is_user_invoked(f) for f, _ in skills.values())
    print(
        f"check_kit: ok ({len(skills)} skills: {user} user-invoked, {len(skills) - user} model-invoked; "
        f"always-on context ~{round(always_on / CHARS_PER_TOKEN)} tokens)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
