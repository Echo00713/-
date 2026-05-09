## 1. 轻量目录和配置

- [x] 1.1 创建目录结构：`bootrom-doc-generator/`、`bootrom-doc-generator/input/`、`bootrom-doc-generator/templates/`、`bootrom-doc-generator/output/`、`bootrom-doc-generator/prompts/`。
- [x] 1.2 创建 `bootrom-doc-generator/config.yaml`，只包含项目名、模块名、文档标题、语言 `zh-CN`、输入资料文件列表、模板文件路径、prompt 输出路径和 Markdown 输出路径。
- [x] 1.3 创建 `bootrom-doc-generator/README.md`，说明第一阶段是 AI Prompt 版：脚本负责整理资料和生成 prompt，Markdown 由 AI 根据 prompt 生成后保存，不接飞书、不接真实 API。

## 2. 示例资料和 Markdown 模板

- [x] 2.1 创建 `bootrom-doc-generator/input/project_notes.md`，放非敏感项目实际说明，例如项目 `ngu800p_tc`、模块 `BootROM`、测试目标和已有流程备注。
- [x] 2.2 创建 `bootrom-doc-generator/input/jenkins_reference.md`，放 Jenkins 官方或通用说明摘录，用于验证 `参考说明`。
- [x] 2.3 创建 `bootrom-doc-generator/input/docker_reference.md`，放 Docker 通用说明摘录，用于验证 `参考说明`。
- [x] 2.4 创建 `bootrom-doc-generator/input/test_record.md`，放非敏感测试记录样例，并保留若干 `待确认` 字段。
- [x] 2.5 创建 `bootrom-doc-generator/templates/bootrom_test_manual_template.md`，章节包含：文档目的、适用范围、前置条件、Jenkins 流水线说明、Docker 环境说明、BootROM 回归测试流程、测试结果统计、Final Report 输出、常见问题与排查、变更记录。
- [x] 2.6 模板中每个关键章节都预留 `已确认`、`参考说明`、`待确认` 小节或表格列。

## 3. 核心 Prompt

- [x] 3.1 创建 `bootrom-doc-generator/prompts/bootrom_doc_prompt.md`，写入核心提示词：根据输入资料和模板生成中文 BootROM 自动化回归测试操作手册。
- [x] 3.2 Prompt 必须要求区分 `已确认`、`参考说明`、`待确认`。
- [x] 3.3 Prompt 必须要求不要编造命令、路径、参数、Job 名称、Docker 镜像名、硬件步骤、测试结果或报告结论。
- [x] 3.4 Prompt 必须要求输出简体中文，同时命令、路径、配置 key、环境变量、API 名、Jenkins Job 标识、Docker 镜像名和源码标识原样保留。
- [x] 3.5 Prompt 必须要求在文档末尾生成“人工审核清单”，列出资料来源、缺失信息和所有 `待确认` 项。

## 4. Prompt 拼接脚本

- [x] 4.1 创建 `bootrom-doc-generator/build_prompt.py`，实现 CLI：`python3 build_prompt.py --config config.yaml`。
- [x] 4.2 脚本读取 `config.yaml`、核心 prompt、模板和输入资料。
- [x] 4.3 脚本将资料按来源拼接，明确标注每份资料的文件名和建议可信度：项目资料优先作为 `已确认` 候选，官方通用资料作为 `参考说明` 候选，缺失资料作为 `待确认`。
- [x] 4.4 脚本输出完整 prompt 到 `bootrom-doc-generator/output/bootrom_doc_generation_prompt.md`。
- [x] 4.5 如果某个配置的输入文件缺失，脚本不中断，但必须在 prompt 的“缺失资料”区域列出。
- [x] 4.6 如果所有输入文件都缺失，脚本必须失败并提示先补充资料。

## 5. Markdown 草稿输出流程

- [x] 5.1 在 README 中写明人工流程：运行 `python3 build_prompt.py --config config.yaml`，把 `output/bootrom_doc_generation_prompt.md` 交给 AI，得到 Markdown 后保存为 `output/bootrom_test_manual.md`。
- [x] 5.2 创建 `bootrom-doc-generator/output/.gitkeep`，保留输出目录。
- [x] 5.3 创建一个示例输出占位文件 `bootrom-doc-generator/output/README.md`，说明真实生成文件不提交或按团队规则处理。

## 6. 验证

- [x] 6.1 运行 prompt 拼接：`cd bootrom-doc-generator && python3 build_prompt.py --config config.yaml`。
- [x] 6.2 检查 `output/bootrom_doc_generation_prompt.md` 包含核心提示词、模板、所有可用资料、缺失资料列表和中文输出要求。
- [x] 6.3 手动把生成的 prompt 交给 AI，生成 `output/bootrom_test_manual.md`。
- [x] 6.4 人工检查 Markdown 草稿包含必需章节、简体中文正文、原样保留操作标识，以及 `已确认` / `参考说明` / `待确认` 标记。
- [x] 6.5 人工检查文档末尾的“人工审核清单”是否列出资料来源、缺失信息和所有 `待确认` 项。
- [x] 6.6 运行 OpenSpec 校验：`openspec validate add-bootrom-doc-generator`。
