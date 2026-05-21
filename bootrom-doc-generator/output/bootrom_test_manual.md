# ngu800p_tc BootROM 自动化回归测试操作手册

## 1. 文档目的

### 已确认

| 内容 | 来源 |
|---|---|
| 本文档用于形成 `ngu800p_tc` 项目 `BootROM` 自动化回归测试操作手册草稿。 | `config.yaml`、`input/project_notes.md` |

### 参考说明

| 内容 | 来源 |
|---|---|
| Jenkins Declarative Pipeline 可用于描述流水线执行结构，通常包含 `agent`、`stages`、`stage`、`steps`、`post`、`parameters` 等结构。 | `input/jenkins_reference.md` |
| Jenkins Pipeline 支持通过 Docker agent 在容器环境中执行 Pipeline 或 stage。 | `input/jenkins_reference.md` |
| Docker 可用于提供容器化执行环境，并通过 bind mount 或 volume 处理数据共享与持久化。 | `input/docker_reference.md` |

### 待确认

- 文档最终使用人群、发布范围和维护责任人。
- 本手册是否覆盖 `ngu800p_tc` 的全部 BootROM 回归场景。
- 项目是否确实使用 Jenkins Declarative Pipeline、Docker agent 或独立 `docker run` 流程执行 BootROM 回归。

## 2. 适用范围

| 项目 | 内容 | 可信度 | 来源 |
|---|---|---|---|
| 项目名 | `ngu800p_tc` | 待确认 | `config.yaml`、`input/project_notes.md` |
| 模块 | `BootROM` | 待确认 | `config.yaml`、`input/project_notes.md` |
| 文档类型 | BootROM 自动化回归测试操作手册 | 待确认 | `input/project_notes.md` |
| 测试目标 | BootROM 自动化回归 | 待确认 | `input/test_record.md` |

## 3. 前置条件

### 3.1 权限要求

| 要求 | 可信度 | 来源 |
|---|---|---|
| Jenkins 访问权限 | 待确认 | `input/project_notes.md` |
| 项目仓访问权限 | 待确认 | `input/project_notes.md` |
| 测试硬件访问权限 | 待确认 | `input/project_notes.md` |
| Docker 镜像仓库或运行环境权限 | 待确认 | `input/project_notes.md`、`input/docker_reference.md` |

### 3.2 代码仓要求

- 待确认：项目仓地址、分支策略、pipeline 脚本位置、源码标识和 commit 获取方式。
- 待确认：BootROM 回归相关脚本是否位于项目仓、`DevOps_Common` 或其他内部仓库。

### 3.3 Jenkins Job 要求

- 参考说明：Jenkins Declarative Pipeline 支持在顶层或 stage 级别声明 `agent`。
- 参考说明：Jenkins Declarative Pipeline 支持 `parameters`，可声明 `string`、`text`、`booleanParam`、`choice`、`password` 等参数类型。
- 待确认：真实 Jenkins Job 名称、入口 URL、节点 label、参数列表、默认值、触发方式、失败重跑方式和归档策略。

### 3.4 Docker 镜像要求

- 参考说明：Jenkins Pipeline 可通过 Docker agent 指定镜像、label、运行参数、registry 地址和凭证。
- 参考说明：`docker run` 可基于镜像创建并运行容器，bind mount 可把宿主机文件或目录挂载到容器中。
- 待确认：项目真实 Docker 镜像名、tag、仓库地址、启动参数、挂载路径、环境变量、缓存目录和 workspace 行为。

### 3.5 硬件连接要求

- 待确认：板卡型号、连接方式、上电顺序、复位方式、串口或调试工具。
- 待确认：BootROM 回归执行前是否需要人工切换拨码、烧录固件、连接电源或打开串口日志。

## 4. Jenkins 流水线说明

### 已确认

| 内容 | 来源 |
|---|---|
| 当前资料尚未提供项目真实 Jenkins Job、`Jenkinsfile`、pipeline 脚本或构建记录。 | `input/project_notes.md`、`input/test_record.md` |

### 参考说明

| 内容 | 来源 |
|---|---|
| Declarative Pipeline 必须包含在 `pipeline {}` 顶层块中。 | `input/jenkins_reference.md` |
| `agent` 用于指定整个 Pipeline 或某个 stage 的执行位置。 | `input/jenkins_reference.md` |
| `agent any`、`agent none`、`agent { label 'xxx' }`、`agent { docker 'image:tag' }`、`agent { dockerfile true }` 是 Jenkins 官方语法中常见的执行环境写法。 | `input/jenkins_reference.md` |
| `stages` 组织一个或多个 `stage`，`steps` 中放实际执行动作。 | `input/jenkins_reference.md` |
| `post` 可在 Pipeline 或 stage 完成后按 `always`、`failure`、`success`、`unstable`、`cleanup` 等条件执行额外步骤。 | `input/jenkins_reference.md` |
| 顶层 `agent` 与 stage 级 `agent` 在 `timeout` 等 `options` 的计时范围上存在差异。 | `input/jenkins_reference.md` |

### 待确认

- Job 名称。
- Job URL。
- Job 类型：Pipeline、Multibranch Pipeline、Freestyle 或其他。
- Jenkinsfile 或 pipeline 脚本路径。
- 构建参数名、默认值、可选值和含义。
- 执行节点 label、Docker agent 镜像或 `docker run` 命令。
- 是否允许从 stage 重启。
- 失败后是否自动重跑或人工重跑。
- 构建产物、测试日志和 Final Report 的归档方式。

## 5. Docker 环境说明

### 已确认

| 内容 | 来源 |
|---|---|
| 当前资料尚未提供项目真实 Docker 镜像、tag、启动参数、挂载路径或环境变量。 | `input/project_notes.md`、`input/test_record.md` |

### 参考说明

| 内容 | 来源 |
|---|---|
| Jenkins Pipeline 支持在 Docker 容器环境中执行 Pipeline 或 stage。 | `input/jenkins_reference.md` |
| Jenkins Docker Pipeline 文档覆盖 workspace 同步、缓存目录、多个容器、使用 `Dockerfile`、指定 Docker label、远程 Docker server、自定义 registry 等主题。 | `input/jenkins_reference.md` |
| `docker run` 用于基于镜像创建并运行容器。 | `input/docker_reference.md` |
| `docker run` 通用形式为 `docker run [OPTIONS] IMAGE[:TAG|@DIGEST] [COMMAND] [ARG...]`。 | `input/docker_reference.md` |
| bind mount 可用于在宿主机和容器之间共享源码、构建产物或配置文件。 | `input/docker_reference.md` |
| Volume 是 Docker 管理的持久化数据存储。 | `input/docker_reference.md` |

### 待确认

- BootROM 回归是否通过 Jenkins Docker agent、独立 `docker run`，还是其他执行环境运行。
- Docker 镜像名和 tag。
- registry 地址和凭证 ID。
- 容器启动命令。
- 宿主机挂载路径和容器挂载路径。
- 环境变量。
- 缓存目录。
- 日志输出路径。
- 是否使用 volume 保存长期数据。

## 6. BootROM 回归测试流程

### 6.1 拉取代码

- 待确认：代码仓地址、分支、commit 获取方式和源码标识。
- 待确认：Jenkins 是否自动 checkout，或是否需要人工提前拉取代码。

### 6.2 准备测试环境

- 参考说明：如果项目使用 Jenkins stage 级 Docker agent，需要确认 stage 是否复用 workspace、是否指定 label、是否有 registry 凭证。
- 参考说明：如果项目使用 `docker run`，需要确认镜像、挂载、环境变量和容器内执行命令。
- 待确认：Docker 环境、硬件环境、工具链路径、依赖安装方式。

### 6.3 启动测试

- 待确认：启动命令、Jenkins 参数、脚本路径、运行入口。
- 待确认：BootROM 回归是否分为构建、烧录、执行、采集、统计、报告等阶段。

### 6.4 收集日志

- 参考说明：Jenkins `post` 可用于在构建完成后执行归档、清理或通知类步骤。
- 待确认：日志路径、归档规则、失败现场保留方式、串口日志采集方式。

### 6.5 统计结果

- 待确认：统计脚本、结果文件路径、pass/fail/blocked 判定规则。
- 待确认：统计结果是否由 Jenkins 构建产物、测试框架输出或人工汇总生成。

## 7. 测试结果统计

| 字段 | 定义 | 可信度 | 来源 |
|---|---|---|---|
| pass | 待确认 | 待确认 | `input/test_record.md` |
| fail | 待确认 | 待确认 | `input/test_record.md` |
| blocked | 待确认 | 待确认 | `input/test_record.md` |
| 测试日期 | 待确认 | 待确认 | `input/test_record.md` |
| 测试人员 | 待确认 | 待确认 | `input/test_record.md` |
| Jenkins Job | 待确认 | 待确认 | `input/test_record.md` |
| 代码分支 | 待确认 | 待确认 | `input/test_record.md` |
| Commit ID | 待确认 | 待确认 | `input/test_record.md` |
| Docker 镜像 | 待确认 | 待确认 | `input/test_record.md` |
| 结果文件路径 | 待确认 | 待确认 | `input/test_record.md` |
| 日志归档路径 | 待确认 | 待确认 | `input/test_record.md` |

## 8. Final Report 输出

### 报告结构

- 待确认：报告模板、章节结构、附件要求和归档路径。
- 待确认：Final Report 是由 Jenkins 自动生成、脚本生成，还是人工整理。

### 必填字段

| 字段 | 是否必填 | 可信度 | 来源 |
|---|---|---|---|
| 项目名 | 待确认 | 待确认 | `input/test_record.md` |
| 模块 | 待确认 | 待确认 | `input/test_record.md` |
| 测试结论 | 待确认 | 待确认 | `input/test_record.md` |
| 结果统计 | 待确认 | 待确认 | `input/test_record.md` |
| 日志链接 | 待确认 | 待确认 | `input/test_record.md` |
| Jenkins 构建链接 | 待确认 | 待确认 | `input/test_record.md` |
| Final Report 结论 | 待确认 | 待确认 | `input/test_record.md` |

## 9. 常见问题与排查

| 问题 | 可能原因 | 排查方式 | 可信度 | 来源 |
|---|---|---|---|---|
| Jenkins 构建失败 | Job 配置、节点、参数、脚本或权限异常 | 待确认：需查看真实 Job 配置、构建日志、节点状态和参数。 | 待确认 | `input/project_notes.md`、`input/jenkins_reference.md` |
| Jenkins stage 超时 | stage 级 `agent` 分配耗时可能被计入 `timeout` | 参考说明：核对 Pipeline 中 `agent` 与 `options { timeout(...) }` 的位置；项目是否存在该配置待确认。 | 参考说明 | `input/jenkins_reference.md` |
| Docker 启动失败 | 镜像、registry、凭证、启动参数、挂载路径或环境变量异常 | 待确认：需查看真实镜像、启动参数、挂载路径和环境变量。 | 待确认 | `input/docker_reference.md` |
| 硬件连接异常 | 板卡、电源、复位、串口或调试工具异常 | 待确认：需补充板卡、连接、上电、复位和调试工具步骤。 | 待确认 | `input/project_notes.md` |
| 测试结果为空 | 结果文件未生成、统计脚本未执行、路径配置错误或日志缺失 | 待确认：需补充结果文件路径、统计脚本和日志归档路径。 | 待确认 | `input/test_record.md` |
| 报告生成失败 | Final Report 模板、必填字段或生成入口缺失 | 待确认：需补充 Final Report 模板、必填字段和生成入口。 | 待确认 | `input/test_record.md` |

## 10. 人工审核清单

### 10.1 资料来源清单

- `config.yaml`
- `input/project_notes.md`
- `input/jenkins_reference.md`
- `input/docker_reference.md`
- `input/test_record.md`
- `templates/bootrom_test_manual_template.md`
- `prompts/bootrom_doc_prompt.md`

### 10.2 缺失资料清单

- 项目真实 Jenkins Job 名称、入口 URL、参数说明、节点 label。
- Jenkinsfile、pipeline 脚本或 DevOps_Common 中与 BootROM 回归相关的脚本、命令和路径。
- 项目仓 README、配置文件路径和分支策略。
- Docker 镜像名称、tag、registry、凭证 ID、启动参数、挂载路径、环境变量。
- 硬件连接、上电、复位、串口或调试工具操作步骤。
- 测试结果统计脚本、结果文件路径、日志归档路径。
- 真实 Jenkins 构建记录、测试日志摘要、结果统计和报告结论。
- Final Report 必填字段、附件要求、归档路径和结论编写规则。

### 10.3 所有待确认项

- 文档最终使用人群、发布范围和维护责任人。
- `ngu800p_tc`、`BootROM`、BootROM 自动化回归测试目标是否与项目仓和 Jenkins Job 一致。
- Jenkins 访问权限、项目仓访问权限、测试硬件访问权限、Docker 运行或镜像仓权限。
- 项目仓地址、分支策略、pipeline 脚本位置、commit 获取方式。
- Jenkins Job 名称、入口 URL、Job 类型、节点 label、参数列表、默认值、触发方式、失败重跑方式。
- 是否使用 Jenkins Declarative Pipeline、Docker agent、`docker run` 或其他执行方式。
- Docker 镜像名、tag、registry、凭证 ID、启动参数、挂载路径、环境变量、缓存目录、日志输出路径。
- 板卡型号、连接方式、上电顺序、复位方式、串口或调试工具。
- BootROM 回归测试启动命令、脚本路径、运行入口和阶段划分。
- 日志路径、归档规则、失败现场保留方式。
- 统计脚本、结果文件路径、pass/fail/blocked 判定规则。
- 测试日期、测试人员、代码分支、Commit ID、Docker 镜像、结果文件路径、日志归档路径。
- Final Report 模板、章节结构、附件要求、必填字段、归档路径和报告结论。

### 10.4 参考说明核对

- Jenkins Pipeline 结构、`agent`、`parameters`、`post`、Docker agent、运行与重跑相关内容只来自 Jenkins 官方资料，尚未被项目实际资料确认。
- Docker `docker run`、bind mount、volume 相关内容只来自 Docker 通用资料，尚未被项目实际资料确认。
- 文档中没有写入真实 Job 名称、真实 Docker 镜像名、真实硬件步骤或真实测试结论。

## 11. 变更记录

| 日期 | 版本 | 修改人 | 修改内容 |
|---|---|---|---|
| 待确认 | v0.1 | 待确认 | 基于项目占位资料、Jenkins 官方参考资料和 Docker 通用参考资料生成初始草稿 |
