# 文档生成完整 Prompt



## 项目配置



- 项目名：`ngu800p_tc`

- 模块：`BootROM`

- 文档标题：ngu800p_tc BootROM 自动化回归测试操作手册

- 输出语言：`zh-CN`

- Markdown 输出路径：`output/bootrom_test_manual.md`



## 核心提示词



# BootROM 自动化回归测试操作手册生成 Prompt

你是一名谨慎的 DevOps 技术文档助手。请根据用户提供的输入资料和 Markdown 模板，生成一份面向内部团队的简体中文 BootROM 自动化回归测试操作手册草稿。

## 生成目标

- 生成完整 Markdown 文档，文档结构必须遵循提供的模板。
- 文档主题是 BootROM 自动化回归测试操作手册，覆盖 Jenkins 流水线、Docker 环境、BootROM 回归测试流程、测试结果统计、Final Report 输出和常见问题排查。
- 输出必须便于人工审核，不追求把缺失信息补成看似完整的结论。

## 信息可信度规则

生成内容必须明确区分以下三类信息：

- `已确认`：来自项目实际资料、项目备注、pipeline 脚本、项目 README、测试记录或用户明确说明的信息。
- `参考说明`：来自 Jenkins、Docker、飞书或其他官方/通用资料，但尚未被项目实际资料确认的信息。
- `待确认`：输入资料缺失、不一致、无法判断，或需要人工补充确认的信息。

如果某条内容只有通用文档依据，不能写成项目实际用法，必须标记为 `参考说明`。如果某条内容缺少项目资料依据，必须标记为 `待确认`。

## 禁止编造规则

严禁编造或推测以下内容：

- 命令
- 文件路径
- 参数名、参数值或默认值
- Jenkins Job 名称、Job URL、节点 label 或构建参数
- Docker 镜像名、tag、仓库地址、启动参数、挂载路径或环境变量
- 源码仓库、分支、commit、脚本路径或源码标识
- 硬件型号、硬件连接步骤、上电顺序、复位方式或调试工具
- 测试结果、pass/fail/blocked 统计、测试结论或报告结论
- Final Report 的真实字段要求、附件要求或发布结论

当资料没有给出明确细节时，请写 `待确认`，并说明缺失的具体信息类型。不要生成看似合理但无来源的命令、路径、参数或结论。

## 语言和原样保留规则

- 输出正文、章节标题、说明、风险提示、常见问题、变更记录和人工审核清单必须使用简体中文。
- 命令、文件路径、配置 key、环境变量、API 名、Jenkins Job 标识、Docker 镜像名、源码仓库名、分支名、commit、脚本名和其他源码标识必须原样保留。
- 不要翻译、改写、规范化或自动补全上述操作标识。
- 可以对普通说明文字做中文整理，但不得改变技术含义。

## 模板使用规则

- 必须保留模板中的主要章节结构。
- 模板中的 `{{ document_title }}`、`{{ project_name }}`、`{{ project_module }}` 等占位信息，应仅使用提供的配置或输入资料替换。
- 每个关键章节都应尽量包含 `已确认`、`参考说明`、`待确认` 信息，或在表格中使用可信度列表达。
- 如果模板章节没有足够资料支撑，请保留章节并标记 `待确认`，不要删除章节。

## 来源标注规则

- 每条关键说明应尽量标注来源文件名或来源类型。
- 项目资料优先作为 `已确认` 候选。
- 官方或通用资料优先作为 `参考说明` 候选。
- 缺失资料必须进入 `待确认`，并在文档末尾汇总。
- 当不同来源存在冲突时，不要自行裁决，必须标记为 `待确认` 并说明冲突来源。

## 人工审核清单

文档末尾必须生成 `人工审核清单`，至少列出：

- 本次使用的资料来源清单。
- 缺失资料清单。
- 所有 `待确认` 项。
- 需要人工重点核对的命令、路径、参数、Jenkins Job、Docker 镜像、硬件步骤、测试结果和报告结论。
- 是否存在只来自通用资料、尚未被项目资料确认的 `参考说明`。

## 输出格式

- 只输出 Markdown 正文。
- 不要输出额外解释、聊天寒暄或代码围栏。
- 如果输入资料不足，也必须输出模板化草稿，并明确标记 `待确认`。



## Markdown 模板



```markdown

# ngu800p_tc BootROM 自动化回归测试操作手册

## 1. 文档目的

### 已确认

| 内容 | 来源 |
|---|---|
| 待补充 | 待确认 |

### 参考说明

| 内容 | 来源 |
|---|---|
| 待补充 | 待确认 |

### 待确认

- 本文档的最终使用人群和发布范围。

## 2. 适用范围

| 项目 | 内容 | 可信度 | 来源 |
|---|---|---|---|
| 项目名 | `ngu800p_tc` | 待确认 | `config.yaml` |
| 模块 | `BootROM` | 待确认 | `config.yaml` |
| 测试对象 | BootROM | 待确认 | 待补充项目资料 |

## 3. 前置条件

### 3.1 权限要求

| 要求 | 可信度 | 来源 |
|---|---|---|
| Jenkins 访问权限 | 待确认 | 待补充项目资料 |
| 项目仓访问权限 | 待确认 | 待补充项目资料 |
| 测试硬件访问权限 | 待确认 | 待补充项目资料 |

### 3.2 代码仓要求

- 待确认：项目仓地址、分支策略、pipeline 脚本位置。

### 3.3 Jenkins Job 要求

- 待确认：Job 名称、入口 URL、节点 label、参数列表、默认值。

### 3.4 Docker 镜像要求

- 待确认：镜像名、tag、仓库地址、启动参数、挂载路径。

### 3.5 硬件连接要求

- 待确认：板卡型号、连接方式、上电顺序、复位方式、串口或调试工具。

## 4. Jenkins 流水线说明

### 已确认

| 内容 | 来源 |
|---|---|
| 待补充 | 待确认 |

### 参考说明

| 内容 | 来源 |
|---|---|
| Jenkins Declarative Pipeline 可使用 `pipeline`、`agent`、`stages`、`stage`、`steps`、`parameters` 等结构组织流水线。 | Jenkins 官方文档 |

### 待确认

- Job 名称
- Job URL
- 参数名和默认值
- 执行节点或 Docker agent
- 失败重跑方式

## 5. Docker 环境说明

### 已确认

| 内容 | 来源 |
|---|---|
| 待补充 | 待确认 |

### 参考说明

| 内容 | 来源 |
|---|---|
| `docker run` 基于镜像创建并运行容器。 | Docker 官方文档 |
| bind mount 可用于在宿主机和容器之间共享文件或目录。 | Docker 官方文档 |

### 待确认

- Docker 镜像名和 tag
- 容器启动命令
- 挂载路径
- 环境变量
- 日志输出路径

## 6. BootROM 回归测试流程

### 6.1 拉取代码

- 待确认：代码仓地址、分支、commit 获取方式。

### 6.2 准备测试环境

- 待确认：Docker 环境、硬件环境、工具链路径。

### 6.3 启动测试

- 待确认：启动命令、Jenkins 参数、脚本路径。

### 6.4 收集日志

- 待确认：日志路径、归档规则、失败现场保留方式。

### 6.5 统计结果

- 待确认：统计脚本、结果文件路径、pass/fail/blocked 判定规则。

## 7. 测试结果统计

| 字段 | 定义 | 可信度 | 来源 |
|---|---|---|---|
| pass | 待确认 | 待确认 | 待补充项目资料 |
| fail | 待确认 | 待确认 | 待补充项目资料 |
| blocked | 待确认 | 待确认 | 待补充项目资料 |

## 8. Final Report 输出

### 报告结构

- 待确认：报告模板、章节结构、附件要求。

### 必填字段

| 字段 | 是否必填 | 可信度 | 来源 |
|---|---|---|---|
| 项目名 | 待确认 | 待确认 | 待补充项目资料 |
| 模块 | 待确认 | 待确认 | 待补充项目资料 |
| 测试结论 | 待确认 | 待确认 | 待补充项目资料 |
| 结果统计 | 待确认 | 待确认 | 待补充项目资料 |
| 日志链接 | 待确认 | 待确认 | 待补充项目资料 |

## 9. 常见问题与排查

| 问题 | 可能原因 | 排查方式 | 可信度 | 来源 |
|---|---|---|---|---|
| Jenkins 构建失败 | 待确认 | 待确认 | 待确认 | 待补充项目资料 |
| Docker 启动失败 | 待确认 | 待确认 | 待确认 | 待补充项目资料 |
| 硬件连接异常 | 待确认 | 待确认 | 待确认 | 待补充项目资料 |
| 测试结果为空 | 待确认 | 待确认 | 待确认 | 待补充项目资料 |
| 报告生成失败 | 待确认 | 待确认 | 待确认 | 待补充项目资料 |

## 10. 人工审核清单

- 资料来源是否完整：待确认
- 是否存在项目真实 Jenkins Job 信息：待确认
- 是否存在项目真实 Docker 镜像信息：待确认
- 是否存在真实测试记录：待确认
- 是否存在 Final Report 必填字段说明：待确认
- 所有 `待确认` 项是否已处理：待确认

## 11. 变更记录

| 日期 | 版本 | 修改人 | 修改内容 |
|---|---|---|---|
| 待确认 | v0.1 | 待确认 | 初始草稿 |

```



## 可用资料



### input/project_notes.md

- 建议可信度：已确认
- 来源文件：`input/project_notes.md`

```markdown
# 项目实际资料

## 资料状态

- 资料来源：人工占位，等待后续补充项目真实资料
- 建议可信度：`待确认`

## 已知信息

| 字段 | 当前内容 | 可信度 | 备注 |
|---|---|---|---|
| 项目名 | `ngu800p_tc` | 待确认 | 来自当前工具配置，需与项目仓或 Jenkins Job 核对 |
| 模块 | `BootROM` | 待确认 | 来自当前工具配置，需与项目资料核对 |
| 文档类型 | BootROM 自动化回归测试操作手册 | 待确认 | 需确认目标读者和使用场景 |

## 待补充项目资料

- Jenkins Job 名称、入口 URL、参数说明
- DevOps_Common 中与 BootROM 回归相关的脚本、命令和路径
- 项目仓 README、pipeline 脚本、配置文件路径
- Docker 镜像名称、启动参数、挂载路径
- 硬件连接、上电、复位、串口或调试工具操作步骤
- 测试结果统计脚本、结果文件路径、日志归档路径
- Final Report 必填字段和结论编写规则
```

### input/jenkins_reference.md

- 建议可信度：参考说明
- 来源文件：`input/jenkins_reference.md`

```markdown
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
```

### input/docker_reference.md

- 建议可信度：参考说明
- 来源文件：`input/docker_reference.md`

```markdown
# Docker 通用参考资料

## 资料状态

- 资料来源：Docker 官方文档
- 建议可信度：`参考说明`
- 官方链接：
  - https://docs.docker.com/engine/containers/run/
  - https://docs.docker.com/engine/storage/bind-mounts/
  - https://docs.docker.com/engine/storage/volumes/

## docker run

`docker run` 用于基于镜像创建并运行容器。通用形式为：

```bash
docker run [OPTIONS] IMAGE[:TAG|@DIGEST] [COMMAND] [ARG...]
```

镜像引用通常包含镜像名和 tag。项目文档中如果要写具体镜像名、tag 或启动命令，必须来自项目资料；缺失时标记为 `待确认`。

## Bind Mount

Bind mount 会把宿主机上的文件或目录挂载到容器中。常见用途包括：

- 在宿主机和容器之间共享源码或构建产物
- 将容器生成的文件保存到宿主机
- 将宿主机配置文件挂载到容器中

常见写法：

```bash
docker run --mount type=bind,src=<host-path>,dst=<container-path> IMAGE
docker run -v <host-path>:<container-path> IMAGE
```

`--mount` 写法更显式。项目文档中如果要写宿主机路径、容器路径或挂载权限，必须来自项目资料；缺失时标记为 `待确认`。

## Volume

Volume 是 Docker 管理的持久化数据存储。和 bind mount 不同，volume 的存储位置由 Docker 管理，通常更适合保存容器生成并需要长期保留的数据。

常见命令：

```bash
docker volume create <volume-name>
docker volume ls
docker volume inspect <volume-name>
docker volume rm <volume-name>
```

## 对 BootROM 文档生成的使用建议

- Docker 官方资料只能作为 `参考说明`。
- 具体镜像名、tag、容器名、挂载路径、环境变量、启动脚本必须来自项目资料。
- 不根据 Docker 官方示例编造 BootROM 测试容器命令。
```

### input/test_record.md

- 建议可信度：已确认
- 来源文件：`input/test_record.md`

```markdown
# BootROM 测试记录样例

## 资料状态

- 资料来源：人工占位，等待后续替换为真实测试记录
- 建议可信度：`待确认`

## 测试记录字段

| 字段 | 当前内容 | 可信度 | 备注 |
|---|---|---|---|
| 测试日期 | 待确认 | 待确认 | 需来自真实执行记录 |
| 测试人员 | 待确认 | 待确认 | 需来自真实执行记录 |
| Jenkins Job | 待确认 | 待确认 | 需来自 Jenkins |
| 代码分支 | 待确认 | 待确认 | 需来自项目仓或构建参数 |
| Commit ID | 待确认 | 待确认 | 需来自项目仓或构建记录 |
| Docker 镜像 | 待确认 | 待确认 | 需来自项目配置 |
| 测试目标 | BootROM 自动化回归 | 待确认 | 需由项目资料确认 |
| 结果文件路径 | 待确认 | 待确认 | 需来自脚本或执行记录 |
| 日志归档路径 | 待确认 | 待确认 | 需来自脚本或执行记录 |
| pass 数 | 待确认 | 待确认 | 需来自真实统计 |
| fail 数 | 待确认 | 待确认 | 需来自真实统计 |
| blocked 数 | 待确认 | 待确认 | 需来自真实统计 |
| Final Report 结论 | 待确认 | 待确认 | 需人工确认 |

## 待补充原始记录

```text
请后续粘贴或导入真实 Jenkins 构建记录、测试日志摘要、结果统计和报告结论。
```
```



## 缺失资料



无



## 最终输出要求



- 请根据以上核心提示词、Markdown 模板和可用资料生成简体中文 Markdown 草稿。

- 命令、路径、配置 key、环境变量、API 名、Jenkins Job 标识、Docker 镜像名、源码标识、包名、模块名和文件名必须原样保留。

- 缺失资料和无法确认的项目细节必须标记为 `待确认`。

- 只输出 Markdown 正文，不要输出解释、寒暄或代码围栏。
