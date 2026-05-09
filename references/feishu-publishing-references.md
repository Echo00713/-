# 飞书发布相关参考仓库

本文件记录后续二阶段“Markdown 发布到飞书”可参考的仓库。当前第一阶段仍只做 AI Prompt 版 Markdown 生成，不接飞书 API。

## 1. cso1z/Feishu-Skill

- GitHub: https://github.com/cso1z/Feishu-Skill.git
- README: https://github.com/cso1z/Feishu-Skill/blob/main/README.md
- 文档规则: https://github.com/cso1z/Feishu-Skill/blob/main/DOC_RULE.md
- Skill 定义: https://github.com/cso1z/Feishu-Skill/blob/main/feishu-skill/SKILL.md
- Reference 目录: https://github.com/cso1z/Feishu-Skill/tree/main/feishu-skill/reference

### 可借鉴点

- 文档组织规范：共用说明、类型定义、工具列表、常见工作流。
- 飞书 CLI 调用前检查：命令可用性、配置、授权状态。
- 调用工具前先阅读对应 reference 文档。
- stdout / stderr 分离，以及统一错误处理建议。

## 2. rosalynYANG/feishu-doc-creator-skill

- GitHub: https://github.com/rosalynYANG/feishu-doc-creator-skill.git
- README: https://github.com/rosalynYANG/feishu-doc-creator-skill/blob/main/README.md
- Skill 定义: https://github.com/rosalynYANG/feishu-doc-creator-skill/blob/main/SKILL.md
- 主编排模块: https://github.com/rosalynYANG/feishu-doc-creator-skill/tree/main/feishu-doc-orchestrator
- Markdown 解析模块: https://github.com/rosalynYANG/feishu-doc-creator-skill/tree/main/feishu-md-parser

### 可借鉴点

- Markdown 到飞书文档的完整发布流水线：
  1. Markdown 解析为飞书 blocks
  2. 创建飞书文档并处理权限
  3. 批量添加 blocks
  4. Playwright 验证文档
  5. 记录创建日志
- 模块拆分清晰：parser、creator、block-adder、verifier、logger、orchestrator。
- 对二阶段 `add-feishu-markdown-publishing` 很有参考价值。

### 注意点

- 仓库提到自动添加协作者和转移所有权；我们的二阶段默认策略应更保守。
- 建议默认 `private`：不自动添加协作者、不自动转移所有权、不自动开启链接分享。

## 3. Shuai-DaiDai/feishu-doc-manager

- GitHub: https://github.com/Shuai-DaiDai/feishu-doc-manager.git

### 待查看内容

- 仓库结构
- README
- 是否包含 Markdown 转飞书、权限控制、文档更新、日志记录或同步管理逻辑
- 与 `feishu-doc-creator-skill` 的差异

### 初步用途

- 作为二阶段飞书文档管理能力的候选参考。
- 重点关注它是否更适合“更新已有飞书文档”或“管理多份项目文档”。

## 当前阶段边界

- 不安装这些仓库。
- 不调用飞书 API。
- 不创建、不更新、不共享飞书文档。
- 第一阶段只用这些仓库启发模板、prompt 和后续二阶段设计。
