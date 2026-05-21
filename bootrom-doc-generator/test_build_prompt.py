import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("build_prompt.py")


def write_file(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


class BuildPromptCliTest(unittest.TestCase):
    def test_uses_configured_prompt_path_for_repository_readme(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_file(root / "prompts" / "bootrom_doc_prompt.md", "BootROM 专用提示词")
            write_file(root / "prompts" / "repository_readme_prompt.md", "仓库 README 生成提示词")
            write_file(root / "templates" / "repository_readme.md", "# {{ document_title }}\n## 仓库说明\n")
            write_file(root / "input" / "repository_notes.md", "代码模块：src/app.py")
            write_file(
                root / "config.yaml",
                "\n".join(
                    [
                        "project:",
                        "  name: demo_repo",
                        "  module: core",
                        "  document_title: demo_repo README",
                        "generation:",
                        "  language: zh-CN",
                        "prompt:",
                        "  path: prompts/repository_readme_prompt.md",
                        "inputs:",
                        "  files:",
                        "    - input/repository_notes.md",
                        "template:",
                        "  path: templates/repository_readme.md",
                        "outputs:",
                        "  prompt: output/repository_readme_prompt.md",
                        "  markdown: output/README.generated.md",
                    ]
                ),
            )

            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--config", "config.yaml"],
                cwd=root,
                text=True,
                capture_output=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            generated = (root / "output" / "repository_readme_prompt.md").read_text(encoding="utf-8")
            self.assertIn("仓库 README 生成提示词", generated)
            self.assertIn("## 仓库说明", generated)
            self.assertIn("代码模块：src/app.py", generated)
            self.assertIn("Markdown 输出路径：`output/README.generated.md`", generated)
            self.assertNotIn("BootROM 专用提示词", generated)

    def test_generates_prompt_with_sources_template_and_language_rules(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_file(root / "prompts" / "bootrom_doc_prompt.md", "核心提示词\n必须使用简体中文。\n")
            write_file(root / "templates" / "manual.md", "# {{ document_title }}\n项目：{{ project_name }}\n")
            write_file(root / "input" / "project_notes.md", "项目实际资料")
            write_file(root / "input" / "docker_reference.md", "Docker 通用资料")
            write_file(
                root / "config.yaml",
                "\n".join(
                    [
                        "project:",
                        "  name: demo_project",
                        "  module: BootROM",
                        "  document_title: Demo BootROM 手册",
                        "generation:",
                        "  language: zh-CN",
                        "inputs:",
                        "  files:",
                        "    - input/project_notes.md",
                        "    - input/docker_reference.md",
                        "template:",
                        "  path: templates/manual.md",
                        "outputs:",
                        "  prompt: output/generated_prompt.md",
                        "  markdown: output/manual.md",
                    ]
                ),
            )

            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--config", "config.yaml"],
                cwd=root,
                text=True,
                capture_output=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            generated = (root / "output" / "generated_prompt.md").read_text(encoding="utf-8")
            self.assertIn("核心提示词", generated)
            self.assertIn("# Demo BootROM 手册", generated)
            self.assertIn("project_notes.md", generated)
            self.assertIn("建议可信度：已确认", generated)
            self.assertIn("docker_reference.md", generated)
            self.assertIn("建议可信度：参考说明", generated)
            self.assertIn("缺失资料", generated)
            self.assertIn("无", generated)
            self.assertIn("简体中文", generated)

    def test_lists_missing_inputs_without_failing_when_some_sources_exist(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_file(root / "prompts" / "bootrom_doc_prompt.md", "核心提示词")
            write_file(root / "templates" / "manual.md", "# {{ document_title }}")
            write_file(root / "input" / "project_notes.md", "项目实际资料")
            write_file(
                root / "config.yaml",
                "\n".join(
                    [
                        "project:",
                        "  name: demo_project",
                        "  module: BootROM",
                        "  document_title: Demo BootROM 手册",
                        "generation:",
                        "  language: zh-CN",
                        "inputs:",
                        "  files:",
                        "    - input/project_notes.md",
                        "    - input/missing.md",
                        "template:",
                        "  path: templates/manual.md",
                        "outputs:",
                        "  prompt: output/generated_prompt.md",
                        "  markdown: output/manual.md",
                    ]
                ),
            )

            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--config", "config.yaml"],
                cwd=root,
                text=True,
                capture_output=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            generated = (root / "output" / "generated_prompt.md").read_text(encoding="utf-8")
            self.assertIn("input/missing.md", generated)
            self.assertIn("待确认", generated)

    def test_fails_when_all_inputs_are_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_file(root / "prompts" / "bootrom_doc_prompt.md", "核心提示词")
            write_file(root / "templates" / "manual.md", "# {{ document_title }}")
            write_file(
                root / "config.yaml",
                "\n".join(
                    [
                        "project:",
                        "  name: demo_project",
                        "  module: BootROM",
                        "  document_title: Demo BootROM 手册",
                        "generation:",
                        "  language: zh-CN",
                        "inputs:",
                        "  files:",
                        "    - input/missing_one.md",
                        "    - input/missing_two.md",
                        "template:",
                        "  path: templates/manual.md",
                        "outputs:",
                        "  prompt: output/generated_prompt.md",
                        "  markdown: output/manual.md",
                    ]
                ),
            )

            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--config", "config.yaml"],
                cwd=root,
                text=True,
                capture_output=True,
                check=False,
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("先补充资料", result.stderr)
            self.assertFalse((root / "output" / "generated_prompt.md").exists())


if __name__ == "__main__":
    unittest.main()
