# ngu800p_tc BootROM 自动化回归测试操作手册

## 1. 文档目的

### 已确认

| 内容 | 来源 |
|---|---|
| 本文档用于形成 `ngu800p_tc` 项目 `BootROM` 自动化回归测试操作手册草稿。 | `config.yaml`、`input/project_notes.md` |

### 参考说明

| 内容 | 来源 |
|---|---|
| Jenkins Pipeline 可用于组织构建、测试和归档等阶段。 | `input/jenkins_reference.md` |
| Docker 可用于提供容器化执行环境。 | `input/docker_reference.md` |

### 待确认

- 文档最终使用人群和发布范围。
- 本手册是否覆盖全部 BootROM 回归场景。
- 是否存在 DevOps_Common 或项目仓中的真实操作入口。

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

### 3.2 代码仓要求

- 待确认：项目仓地址、分支策略、pipeline 脚本位置、源码标识和 commit 获取方式。

### 3.3 Jenkins Job 要求

- 待确认：Jenkins Job 名称、入口 URL、节点 label、参数列表、默认值和失败重跑方式。

### 3.4 Docker 镜像要求

- 待确认：Docker 镜像名、tag、仓库地址、启动参数、挂载路径和环境变量。

### 3.5 硬件连接要求

- 待确认：板卡型号、连接方式、上电顺序、复位方式、串口或调试工具。

## 4. Jenkins 流水线说明

### 已确认

| 内容 | 来源 |
|---|---|
| 当前资料尚未提供项目真实 Jenkins Job、pipeline 脚本或构建记录。 | `input/project_notes.md`、`input/test_record.md` |

### 参考说明

| 内容 | 来源 |
|---|---|
| Jenkins Declarative Pipeline 通常写在 `pipeline {}` 块中。 | `input/jenkins_reference.md` |
| 常见结构包括 `agent`、`stages`、`stage`、`steps`、`post`、`environment`、`options`、`parameters`、`triggers`。 | `input/jenkins_reference.md` |
| `agent { label 'xxx' }` 可指定匹配 label 的节点；`agent { docker 'image:tag' }` 可在 Docker 容器中执行。 | `input/jenkins_reference.md` |
| `parameters` 可声明 string、text、booleanParam、choice、password 等构建参数。 | `input/jenkins_reference.md` |

### 待确认

- Job 名称。
- Job URL。
- 参数名和默认值。
- 执行节点或 Docker agent。
- 失败重跑方式。
- 构建产物和日志归档方式。

## 5. Docker 环境说明

### 已确认

| 内容 | 来源 |
|---|---|
| 当前资料尚未提供项目真实 Docker 镜像、tag、启动参数、挂载路径或环境变量。 | `input/project_notes.md`、`input/test_record.md` |

### 参考说明

| 内容 | 来源 |
|---|---|
| `docker run` 用于基于镜像创建并运行容器。 | `input/docker_reference.md` |
| 通用形式为 `docker run [OPTIONS] IMAGE[:TAG|@DIGEST] [COMMAND] [ARG...]`。 | `input/docker_reference.md` |
| bind mount 可用于在宿主机和容器之间共享源码、构建产物或配置文件。 | `input/docker_reference.md` |
| `--mount` 写法更显式；`-v <host-path>:<container-path> IMAGE` 是另一种常见写法。 | `input/docker_reference.md` |
| Volume 是 Docker 管理的持久化数据存储。 | `input/docker_reference.md` |

### 待确认

- Docker 镜像名和 tag。
- 容器启动命令。
- 宿主机挂载路径和容器挂载路径。
- 环境变量。
- 日志输出路径。
- 是否使用 volume 保存长期数据。

## 6. BootROM 回归测试流程

### 6.1 拉取代码

- 待确认：代码仓地址、分支、commit 获取方式和源码标识。

### 6.2 准备测试环境

- 待确认：Docker 环境、硬件环境、工具链路径、依赖安装方式。

### 6.3 启动测试

- 待确认：启动命令、Jenkins 参数、脚本路径、运行入口。

### 6.4 收集日志

- 待确认：日志路径、归档规则、失败现场保留方式。

### 6.5 统计结果

- 待确认：统计脚本、结果文件路径、pass/fail/blocked 判定规则。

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

### 必填字段

| 字段 | 是否必填 | 可信度 | 来源 |
|---|---|---|---|
| 项目名 | 待确认 | 待确认 | `input/test_record.md` |
| 模块 | 待确认 | 待确认 | `input/test_record.md` |
| 测试结论 | 待确认 | 待确认 | `input/test_record.md` |
| 结果统计 | 待确认 | 待确认 | `input/test_record.md` |
| 日志链接 | 待确认 | 待确认 | `input/test_record.md` |
| Final Report 结论 | 待确认 | 待确认 | `input/test_record.md` |

## 9. 常见问题与排查

| 问题 | 可能原因 | 排查方式 | 可信度 | 来源 |
|---|---|---|---|---|
| Jenkins 构建失败 | 待确认 | 待确认：需查看真实 Job 配置、构建日志和参数。 | 待确认 | `input/project_notes.md` |
| Docker 启动失败 | 待确认 | 待确认：需查看真实镜像、启动参数、挂载路径和环境变量。 | 待确认 | `input/docker_reference.md` |
| 硬件连接异常 | 待确认 | 待确认：需补充板卡、连接、上电、复位和调试工具步骤。 | 待确认 | `input/project_notes.md` |
| 测试结果为空 | 待确认 | 待确认：需补充结果文件路径、统计脚本和日志归档路径。 | 待确认 | `input/test_record.md` |
| 报告生成失败 | 待确认 | 待确认：需补充 Final Report 模板、必填字段和生成入口。 | 待确认 | `input/test_record.md` |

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
- DevOps_Common 中与 BootROM 回归相关的脚本、命令和路径。
- 项目仓 README、pipeline 脚本、配置文件路径。
- Docker 镜像名称、tag、启动参数、挂载路径、环境变量。
- 硬件连接、上电、复位、串口或调试工具操作步骤。
- 测试结果统计脚本、结果文件路径、日志归档路径。
- 真实 Jenkins 构建记录、测试日志摘要、结果统计和报告结论。
- Final Report 必填字段和结论编写规则。

### 10.3 所有待确认项

- 文档最终使用人群和发布范围。
- `ngu800p_tc`、`BootROM`、BootROM 自动化回归测试目标是否与项目仓和 Jenkins Job 一致。
- Jenkins 访问权限、项目仓访问权限、测试硬件访问权限。
- 项目仓地址、分支策略、pipeline 脚本位置、commit 获取方式。
- Jenkins Job 名称、入口 URL、节点 label、参数列表、默认值、失败重跑方式。
- Docker 镜像名、tag、仓库地址、启动参数、挂载路径、环境变量、日志输出路径。
- 板卡型号、连接方式、上电顺序、复位方式、串口或调试工具。
- BootROM 回归测试启动命令、脚本路径、运行入口。
- 日志路径、归档规则、失败现场保留方式。
- 统计脚本、结果文件路径、pass/fail/blocked 判定规则。
- 测试日期、测试人员、代码分支、Commit ID、Docker 镜像、结果文件路径、日志归档路径。
- Final Report 模板、章节结构、附件要求、必填字段和报告结论。

### 10.4 参考说明核对

- Jenkins Pipeline 和 Docker 相关内容仅来自通用参考资料，尚未被项目实际资料确认。
- 文档中没有写入真实 Job 名称、真实 Docker 镜像名、真实硬件步骤或真实测试结论。

## 11. 变更记录

| 日期 | 版本 | 修改人 | 修改内容 |
|---|---|---|---|
| 待确认 | v0.1 | 待确认 | 初始草稿 |
