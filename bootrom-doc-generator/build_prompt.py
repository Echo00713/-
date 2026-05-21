#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

import yaml


DEFAULT_PROMPT_PATH = Path("prompts/bootrom_doc_prompt.md")


def load_yaml(path):
    with path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"配置文件格式无效：{path}")
    return data


def read_text(path):
    return path.read_text(encoding="utf-8")


def render_template(template, config):
    project = config.get("project", {})
    replacements = {
        "{{ document_title }}": str(project.get("document_title", "")),
        "{{ project_name }}": str(project.get("name", "")),
        "{{ project_module }}": str(project.get("module", "")),
    }
    rendered = template
    for placeholder, value in replacements.items():
        rendered = rendered.replace(placeholder, value)
    return rendered


def configured_prompt_path(config):
    prompt_config = config.get("prompt", {})
    if isinstance(prompt_config, dict) and prompt_config.get("path"):
        return Path(str(prompt_config["path"]))
    return DEFAULT_PROMPT_PATH


def trust_label(source_path):
    name = source_path.name.lower()
    if any(marker in name for marker in ("reference", "official", "jenkins", "docker", "feishu")):
        return "参考说明"
    return "已确认"


def collect_sources(root, configured_paths):
    available = []
    missing = []

    for configured_path in configured_paths:
        source_path = root / configured_path
        if source_path.exists() and source_path.is_file():
            available.append(
                {
                    "configured_path": configured_path,
                    "path": source_path,
                    "trust": trust_label(source_path),
                    "content": read_text(source_path).strip(),
                }
            )
        else:
            missing.append(configured_path)

    return available, missing


def format_sources(sources):
    sections = []
    for source in sources:
        sections.append(
            "\n".join(
                [
                    f"### {source['configured_path']}",
                    "",
                    f"- 建议可信度：{source['trust']}",
                    f"- 来源文件：`{source['configured_path']}`",
                    "",
                    "```markdown",
                    source["content"],
                    "```",
                ]
            )
        )
    return "\n\n".join(sections)


def format_missing(missing):
    if not missing:
        return "无"
    return "\n".join(f"- `{path}`：待确认" for path in missing)


def build_prompt(config_path):
    root = config_path.parent
    config = load_yaml(config_path)

    input_files = config.get("inputs", {}).get("files", [])
    if not isinstance(input_files, list):
        raise ValueError("配置项 inputs.files 必须是列表")

    core_prompt = read_text(root / configured_prompt_path(config)).strip()
    template_path = root / config["template"]["path"]
    template = render_template(read_text(template_path).strip(), config)
    available_sources, missing_sources = collect_sources(root, input_files)

    if not available_sources:
        missing_text = ", ".join(missing_sources) or "未配置输入资料"
        raise RuntimeError(f"所有输入资料都缺失，请先补充资料：{missing_text}")

    project = config.get("project", {})
    generation = config.get("generation", {})
    prompt_config = config.get("prompt", {})
    outputs = config.get("outputs", {})
    prompt_title = "文档生成完整 Prompt"
    if isinstance(prompt_config, dict) and prompt_config.get("title"):
        prompt_title = str(prompt_config["title"])

    return "\n\n".join(
        [
            f"# {prompt_title}",
            "",
            "## 项目配置",
            "",
            f"- 项目名：`{project.get('name', '')}`",
            f"- 模块：`{project.get('module', '')}`",
            f"- 文档标题：{project.get('document_title', '')}",
            f"- 输出语言：`{generation.get('language', 'zh-CN')}`",
            f"- Markdown 输出路径：`{outputs.get('markdown', '')}`",
            "",
            "## 核心提示词",
            "",
            core_prompt,
            "",
            "## Markdown 模板",
            "",
            "```markdown",
            template,
            "```",
            "",
            "## 可用资料",
            "",
            format_sources(available_sources),
            "",
            "## 缺失资料",
            "",
            format_missing(missing_sources),
            "",
            "## 最终输出要求",
            "",
            "- 请根据以上核心提示词、Markdown 模板和可用资料生成简体中文 Markdown 草稿。",
            "- 命令、路径、配置 key、环境变量、API 名、Jenkins Job 标识、Docker 镜像名、源码标识、包名、模块名和文件名必须原样保留。",
            "- 缺失资料和无法确认的项目细节必须标记为 `待确认`。",
            "- 只输出 Markdown 正文，不要输出解释、寒暄或代码围栏。",
        ]
    )


def parse_args(argv):
    parser = argparse.ArgumentParser(description="Build a complete documentation prompt.")
    parser.add_argument("--config", required=True, help="Path to config.yaml")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv or sys.argv[1:])
    config_path = Path(args.config).resolve()

    try:
        config = load_yaml(config_path)
        output_path = config_path.parent / config["outputs"]["prompt"]
        prompt = build_prompt(config_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(prompt + "\n", encoding="utf-8")
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        return 1

    print(f"Wrote prompt: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
