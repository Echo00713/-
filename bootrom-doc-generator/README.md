# 文档生成器

第一阶段是 AI Prompt 版，只负责整理资料、套用模板并生成完整 prompt。

## 当前边界

- 只生成本地 Markdown 草稿。
- 不接入飞书 API。
- 不调用真实 AI API。
- 不创建、不更新、不共享飞书文档。

## 预期流程

1. 把项目资料放到 `input/`。
2. 把文档模板放到 `templates/`。
3. 选择配置文件运行 `python3 build_prompt.py --config <config-file>` 生成完整 prompt。
4. 将生成的 prompt 交给 AI。
5. 将 AI 生成的 Markdown 保存到配置文件指定的输出路径。

## 当前模板

### BootROM 自动化回归测试操作手册

- 配置：`config.yaml`
- 模板：`templates/bootrom_test_manual_template.md`
- Prompt：`prompts/bootrom_doc_prompt.md`
- Prompt 输出：`output/bootrom_doc_generation_prompt.md`
- Markdown 输出：`output/bootrom_test_manual.md`

### 代码仓库通用 README

- 配置：`config.repository-readme.yaml`
- 模板：`templates/repository_readme_template.md`
- Prompt：`prompts/repository_readme_prompt.md`
- Prompt 输出：`output/repository_readme_generation_prompt.md`
- Markdown 输出：`output/README.generated.md`

## 人工生成 Markdown 草稿

```bash
python3 build_prompt.py --config config.yaml
python3 build_prompt.py --config config.repository-readme.yaml
```

运行完成后，把配置文件中 `outputs.prompt` 指定的完整 prompt 交给 AI。AI 返回 Markdown 后，人工审核 `已确认`、`参考说明`、`待确认` 标记，再保存为 `outputs.markdown` 指定的 Markdown 文件。

真实生成文件是否提交到仓库，按团队规则处理；默认建议先本地审核，不直接发布。

## 目录说明

- `input/`：Jenkins、Docker、项目备注、仓库说明、测试记录等输入资料。
- `templates/`：Markdown 文档模板。
- `prompts/`：核心提示词。
- `output/`：生成的 prompt 和 Markdown 草稿。
