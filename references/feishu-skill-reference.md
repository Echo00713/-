# Feishu-Skill 参考资料

## 仓库地址

- GitHub: https://github.com/cso1z/Feishu-Skill.git
- README: https://github.com/cso1z/Feishu-Skill/blob/main/README.md
- 文档规则: https://github.com/cso1z/Feishu-Skill/blob/main/DOC_RULE.md
- Skill 定义: https://github.com/cso1z/Feishu-Skill/blob/main/feishu-skill/SKILL.md
- Reference 目录: https://github.com/cso1z/Feishu-Skill/tree/main/feishu-skill/reference

## 已查看内容

- `DOC_RULE.md`
- `feishu-skill/SKILL.md`
- `feishu-skill/reference/` 目录结构

## 第一阶段可借鉴点

当前阶段只做 AI Prompt 版 Markdown 生成，不接飞书 API。可以借鉴 `DOC_RULE.md` 的文档组织方式：

1. 共用说明
2. 类型定义
3. 工具列表
4. 常见工作流

对应到 BootROM 文档生成器，可以转换为：

1. 共用说明：项目名、模块名、环境名、路径约定
2. 类型定义：测试结果、Jenkins Job 参数、Final Report 字段
3. 操作步骤：Jenkins、Docker、BootROM 回归、结果统计、报告输出
4. 常见工作流：完整回归、失败重跑、日志收集、Final Report 生成

## 第二阶段可借鉴点

后续如果单独做飞书发布，可以参考 `feishu-skill/SKILL.md` 的流程设计：

- 调用前检查 CLI 是否可用
- 检查配置和授权状态
- 调用工具前先读取对应 reference 文档
- stdout 用于结果，stderr 用于日志和授权提示
- 统一错误格式和处理建议
- 按 Document、Task、Member、CLI 模块拆分参考文档

## 当前阶段边界

- 不安装 `Feishu-Skill`
- 不调用飞书 API
- 不创建、不更新、不共享飞书文档
- 只把它作为模板结构和后续飞书发布设计参考
