## Why

BootROM 自动化相关知识目前分散在 Jenkins 官方手册、Docker 使用说明、DevOps_Common 文档、项目仓 README / pipeline 脚本、硬件操作备注、测试执行记录和 Final Report 约定里。第一阶段需要一个小型半自动 Markdown 文档生成流程，把这些资料整理成保守、可审核的中文操作手册。

这个变更的重点不是追求一次性全自动，而是先保证资料边界清楚：哪些内容来自项目实际资料，哪些只是官方参考说明，哪些还需要人工确认。

## What Changes

- 新增 BootROM DevOps 文档生成流程：读取本地资料，生成结构化 Markdown 操作手册。
- 默认生成简体中文文档；命令、路径、变量名、API 名、源码标识等保持原文，不翻译。
- 生成内容必须标记为 `已确认`、`参考说明` 或 `待确认`，避免 AI 把不确定内容写成确定结论。
- 第一阶段只输出本地 Markdown，不接入飞书发布。
- 生成结果必须带审核摘要，方便人工检查后再决定是否手动复制或后续接入发布流程。
- 提供可复用模板，覆盖 BootROM 自动化回归、Jenkins 流水线、Docker 环境、问题排查、测试结果统计和 Final Report 输出说明。

## Capabilities

### New Capabilities

- `bootrom-doc-generation`：根据官方资料和项目实际资料，生成保守可信的 BootROM DevOps 中文操作手册。

### Modified Capabilities

无。

## Impact

- 新增文档生成相关文件：输入资料目录、模板目录、输出目录、配置文件、AI 提示词组装逻辑和本地 Markdown 生成脚本。
- 可能引入 Python 运行环境、AI provider 客户端、YAML 解析和 Markdown 处理相关依赖。
- 第一版不修改现有 BootROM、Jenkins、Docker、DevOps_Common 或项目仓行为。
- 飞书 OpenAPI 发布不属于本阶段范围，后续可以单独建 OpenSpec 变更。
