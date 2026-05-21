# Jenkins 官方参考资料

## 资料状态

- 资料来源：Jenkins 官方文档
- 建议可信度：`参考说明`
- 官方链接：
  - https://www.jenkins.io/doc/book/pipeline/syntax/
  - https://www.jenkins.io/doc/book/pipeline/docker/
  - https://www.jenkins.io/doc/book/pipeline/running-pipelines/
  - https://www.jenkins.io/doc/pipeline/steps/

## Pipeline 基本结构

Jenkins Declarative Pipeline 必须包含在 `pipeline {}` 顶层块中。官方语法参考将 Declarative Pipeline 分为 Sections、Directives、Steps 等结构。常见结构包括 `agent`、`stages`、`stage`、`steps`、`post`、`environment`、`options`、`parameters`、`triggers`、`when` 等。

## Agent

`agent` 用于指定整个 Pipeline 或某个 stage 在哪里执行。常见形式包括：

- `agent any`：在任意可用 agent 上执行
- `agent none`：顶层不分配全局 agent，每个 stage 自己指定
- `agent { label 'xxx' }`：在匹配 label 的节点上执行
- `agent { docker 'image:tag' }`：在 Docker 容器中执行
- `agent { dockerfile true }`：基于源码仓中的 `Dockerfile` 构建执行环境

官方语法说明指出，顶层 `agent` 与 stage 级 `agent` 在 `timeout` 等 `options` 的计时范围上存在差异。顶层 `agent` 通常先分配 agent 再应用 `timeout`；stage 级 `agent` 的 `options` 会在分配 agent 前生效，因此可能包含 agent 分配耗时。

## Stages 与 Steps

`stages` 用来组织一个或多个 `stage`。官方文档建议 `stages` 至少包含与交付流程离散部分对应的阶段，例如 Build、Test、Deploy。`steps` 中放实际执行动作，例如 shell 命令、构建命令、测试命令、归档命令等。

具体可用步骤以 Jenkins Pipeline Steps Reference 和已安装插件为准。项目手册不能只根据通用步骤列表推断真实测试命令。

## Parameters

`parameters` 可用于声明构建参数。Jenkins Declarative Pipeline 支持 `string`、`text`、`booleanParam`、`choice`、`password` 等参数类型。项目文档中如果要写具体参数名、默认值、可选值或含义，必须来自项目 Jenkins Job、`Jenkinsfile`、pipeline 脚本或真实构建记录。

## Docker Agent

Jenkins Pipeline 支持通过 Docker 在指定容器环境中执行 Pipeline 或 stage。Docker agent 可配置镜像、label、运行参数、registry 地址和凭证等。Jenkins Docker Pipeline 文档还说明了 workspace 同步、缓存目录、多个容器、使用 `Dockerfile`、指定 Docker label、远程 Docker server、自定义 registry 等主题。

如果手册中出现 Docker 镜像名、tag、registry、凭证 ID、挂载参数、缓存目录或 workspace 行为，必须来自项目资料；仅凭 Jenkins 官方示例时只能标记为 `参考说明` 或 `待确认`。

## Post 与构建状态

`post` 可在 Pipeline 或 stage 完成后执行额外步骤。常见条件包括 `always`、`changed`、`fixed`、`regression`、`aborted`、`failure`、`success`、`unstable`、`unsuccessful`、`cleanup`。这些条件只说明 Jenkins 通用机制，不代表项目已有日志归档、通知或报告生成逻辑。

## 运行与重跑

Jenkins 官方 Running Pipelines 文档覆盖 Pipeline 运行、调度和重启等主题。对于 BootROM 手册，构建触发方式、是否允许从 stage 重启、失败后是否自动重跑、重跑需要哪些参数，都必须以项目 Jenkins Job 配置或团队流程为准。

## 对 BootROM 文档生成的使用建议

- 如果来自 Jenkins 官方文档，但没有项目 Jenkins Job 证据，写入手册时标记为 `参考说明`。
- Job 名称、参数名、默认值、节点 label、Docker 镜像名、脚本路径必须来自项目资料；缺失时标记为 `待确认`。
- 不根据官方示例编造项目实际 Pipeline。
- 对 `agent`、`parameters`、`post`、Docker agent、重跑策略等内容，只能说明 Jenkins 通用能力；项目是否采用这些能力需要人工核对。
