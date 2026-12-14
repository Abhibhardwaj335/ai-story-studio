#!/usr/bin/env python3
"""
Build a real Claude plugin (claude.ai / Claude Desktop / Claude Code
format) from this repo's source skills.

Why this exists: this repo's skills/*/SKILL.md files each reference a
sibling `shared/global-rules.md`, which works for the OpenAI/Agent
Plugins package (everything ships together under one root). Claude's
plugin format loads each `skills/<name>/` folder independently, with no
documented way for a skill to reach a plugin-root sibling folder outside
itself. So this script builds a separate, self-contained Claude plugin
folder: each skill gets its own copy of the relevant global rules under
`references/global-rules.md`, and its SKILL.md's one reference line is
patched to point there instead of `shared/global-rules.md`.

The source skills/ and shared/ directories remain the single source of
truth -- don't hand-edit the generated dist/claude-plugin/ output;
change the source and re-run this script instead.

Usage: python3 scripts/build_claude_plugin.py
Output: dist/claude-plugin/ai-story-studio/  (gitignored build artifact)
"""
import os
import re
import shutil

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = REPO_ROOT
DST = os.path.join(REPO_ROOT, "dist", "claude-plugin", "ai-story-studio")


def main():
    if os.path.exists(DST):
        shutil.rmtree(DST)
    os.makedirs(DST)

    write_manifest()
    write_readme()
    shutil.copy(os.path.join(SRC, "LICENSE"), os.path.join(DST, "LICENSE"))
    build_skills()

    print("Built:", DST)
    print("Zip with: cd dist/claude-plugin && zip -r ai-story-studio.zip ai-story-studio")


def write_manifest():
    os.makedirs(os.path.join(DST, ".claude-plugin"))
    manifest = '''{
  "name": "ai-story-studio",
  "displayName": "AI Story Studio",
  "version": "1.0.0",
  "description": "Turn a story idea into concept, characters, screenplay, scene/shot breakdown, storyboard and image prompts, an audio plan, and video-generation prompts -- with approval gates and stable IDs across the whole pipeline.",
  "author": { "name": "Abhishek Thakur", "url": "https://www.abhix.in/" },
  "license": "MIT"
}
'''
    with open(os.path.join(DST, ".claude-plugin", "plugin.json"), "w") as f:
        f.write(manifest)


def write_readme():
    readme = '''# AI Story Studio

Turn a story idea into a full production package: concept, characters,
screenplay, scene/shot breakdown, storyboard and image prompts, an audio
plan, and video-generation prompts -- all with approval gates, version
history, and stable IDs that stay consistent across the whole pipeline.

## Use it

Just describe your idea -- "I have a story idea," "help me design a
character," "write me a screenplay," or "prepare this for video." Claude
asks only the next essential question and proposes concepts, characters,
or scenes for your approval before treating anything as final. Use
`approve`, `revise <target>`, or `export` to move the project forward.
Carry the Project Bible Claude produces into a new conversation to
continue later.

This plugin produces planning text and prompts only -- it does not
render images, audio, or video itself. Run the prompts it writes through
your own image/video tool if you want rendered assets.

## Data

This plugin sends nothing to any external service. Everything stays in
the conversation and in whatever you export yourself; there is no
backend, account system, or publisher-controlled storage behind it.
'''
    with open(os.path.join(DST, "README.md"), "w") as f:
        f.write(readme)


def build_skills():
    skills_src = os.path.join(SRC, "skills")
    skills_dst = os.path.join(DST, "skills")
    os.makedirs(skills_dst)

    with open(os.path.join(SRC, "shared", "global-rules.md")) as f:
        global_rules_full = f.read()
    # Strip the skill-style frontmatter -- this becomes a plain reference
    # file inside each skill, not a skill in its own right.
    global_rules_body = re.sub(r"^---\n.*?\n---\n\n", "", global_rules_full, flags=re.S)

    for skill_name in sorted(os.listdir(skills_src)):
        skill_path = os.path.join(skills_src, skill_name)
        if not os.path.isdir(skill_path):
            continue
        dst_skill = os.path.join(skills_dst, skill_name)
        shutil.copytree(skill_path, dst_skill)

        refs_dir = os.path.join(dst_skill, "references")
        os.makedirs(refs_dir, exist_ok=True)
        with open(os.path.join(refs_dir, "global-rules.md"), "w") as f:
            f.write("# AI Story Studio -- Global Rules\n\n" + global_rules_body)

        skill_md_path = os.path.join(dst_skill, "SKILL.md")
        with open(skill_md_path) as f:
            content = f.read()
        content = content.replace(
            "`shared/global-rules.md`",
            "`references/global-rules.md`",
        )
        with open(skill_md_path, "w") as f:
            f.write(content)


if __name__ == "__main__":
    main()
