## ADDED Requirements

### Requirement: 本地资料读取
系统 SHALL 从配置的本地输入文件和目录读取文档资料，并且不得修改原始资料文件。

#### Scenario: 输入资料存在
- **WHEN** 用户使用已配置的输入路径运行生成器
- **THEN** 系统读取可用资料，并将这些资料纳入生成上下文

#### Scenario: 输入资料缺失
- **WHEN** 某个已配置的输入文件不存在
- **THEN** 系统将缺失资料记录为 `待确认`，并且在至少存在一个可用资料源时继续生成

### Requirement: 标准 BootROM 手册模板
系统 SHALL 使用标准模板生成 Markdown 文档，模板覆盖 BootROM 自动化回归、Jenkins 流水线使用、Docker 环境使用、问题排查、测试结果统计和 Final Report 输出说明。

#### Scenario: 生成 BootROM 回归手册
- **WHEN** 用户选择 BootROM 自动化回归操作手册模板
- **THEN** 输出文档包含文档目的、适用范围、前置条件、Jenkins 流水线、Docker 环境、BootROM 回归流程、结果统计、Final Report 输出、问题排查和变更记录等章节

### Requirement: 简体中文文档
系统 SHALL 默认使用简体中文生成面向用户的 Markdown 手册、模板正文和审核摘要。

#### Scenario: 生成手册正文
- **WHEN** 系统生成 Markdown 手册
- **THEN** 标题、说明文字、风险提示、审核摘要和问题排查说明均使用简体中文

#### Scenario: 存在操作标识
- **WHEN** 生成内容包含命令、文件路径、配置 key、环境变量、API 名、Jenkins Job 标识、Docker 镜像名或源码标识
- **THEN** 系统必须原样保留这些标识，不得翻译或改写

### Requirement: 信息可信度分类
系统 MUST 将生成内容分类标记为 `已确认`、`参考说明` 或 `待确认`。

#### Scenario: 存在项目资料依据
- **WHEN** 某条说明可以由 pipeline 脚本、项目 README、测试记录或用户备注等项目资料支撑
- **THEN** 系统将该说明标记为 `已确认`

#### Scenario: 只有官方通用依据
- **WHEN** 某条说明只来自 Jenkins、Docker、飞书或其他官方通用文档，尚未被项目资料确认
- **THEN** 系统将该说明标记为 `参考说明`

#### Scenario: 项目细节缺失
- **WHEN** 命令、路径、参数、Job 名称、镜像名称、硬件步骤、测试结论或报告字段无法从资料中确认
- **THEN** 系统使用 `待确认`，不得编造缺失细节

### Requirement: 保守生成规则
系统 MUST NOT 编造命令、文件路径、Jenkins Job 名称、Docker 镜像、测试结果、pass/fail 结论、硬件操作步骤或报告结论。

#### Scenario: 缺少明确命令
- **WHEN** 输入资料描述了某个操作，但没有提供明确命令
- **THEN** 生成文档必须将该命令标记为 `待确认`，不得生成看似合理但无依据的命令

### Requirement: 人工审核门禁
系统 SHALL 在生成结果中输出人工审核摘要，帮助用户检查本地 Markdown 文档。

#### Scenario: 需要人工审核
- **WHEN** 文档生成完成
- **THEN** 系统写出 Markdown 文件和审核摘要，并列出资料来源、缺失资料和 `待确认` 项
