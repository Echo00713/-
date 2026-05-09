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
