# Jenkins 通用参考资料

## 资料状态

- 资料来源：Jenkins 官方文档
- 建议可信度：`参考说明`
- 官方链接：
  - https://www.jenkins.io/doc/book/pipeline/syntax/

## Pipeline 基本结构

Jenkins Declarative Pipeline 通常写在 `pipeline {}` 块中。常见结构包括 `agent`、`stages`、`stage`、`steps`、`post`、`environment`、`options`、`parameters`、`triggers` 等部分。

## Agent

`agent` 用于指定 Pipeline 或某个 stage 在哪里执行。常见形式包括：

- `agent any`：在任意可用 agent 上执行
- `agent none`：顶层不分配全局 agent，每个 stage 自己指定
- `agent { label 'xxx' }`：在匹配 label 的节点上执行
- `agent { docker 'image:tag' }`：在 Docker 容器中执行

## Stages 与 Steps

`stages` 用来组织多个阶段，每个 `stage` 表示一个工作阶段。`steps` 中放实际执行动作，例如 shell 命令、构建命令、测试命令、归档命令等。

## Parameters

`parameters` 可用于声明构建参数。Jenkins 支持 string、text、booleanParam、choice、password 等参数类型。参数值可通过 `params` 对象或环境变量方式在 Pipeline 中使用。

## Docker Agent

Jenkins Pipeline 支持通过 Docker agent 在指定镜像中执行 stage。Docker agent 可配置镜像、label、运行参数、registry 地址和凭证等。

## 对 BootROM 文档生成的使用建议

- 如果来自 Jenkins 官方文档，但没有项目 Jenkins Job 证据，写入手册时标记为 `参考说明`。
- Job 名称、参数名、默认值、节点 label、Docker 镜像名、脚本路径必须来自项目资料；缺失时标记为 `待确认`。
- 不根据官方示例编造项目实际 Pipeline。
