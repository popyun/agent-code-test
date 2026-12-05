# 07　按需交接目标编译和运行

这是生成流程结束后的执行交接。以实际构建单元为范围，修改共享 COPY 后重编所有受影响的程序，按目标需要链接。

**输入**　目标方言、构建或链接任务、源码和 COPY 修订、独立输入与预期。

**工具与操作**　绑定 05 检查过的源码和 COPY。在本次候选目录中运行编译器可避免从上层工程捡到同名成员。下面示例假定源码与成员同目录；成员单独存放时传入 03 登记的目录，并核对实际搜索顺序。每轮构建用新的输出目录。部署工程替换为授权的目标构建和运行入口。

```sh
# 从项目目录运行，按本次记录替换候选位置。
run_dir=artifacts/demo-01
candidate="$run_dir/candidate"
build_dir="$PWD/$run_dir/build-01"
mkdir "$build_dir" &&
  printf 'AA\n' > "$build_dir/expected" &&
  (cd "$candidate" && cobc -fixed -I . -x -o "$build_dir/demo" DEMO.cbl) &&
  printf 'AA001Y\n' | "$build_dir/demo" > "$build_dir/actual" &&
  cmp "$build_dir/expected" "$build_dir/actual"
```

退出状态和逐项断言分别存档。直接核对仓库自带源码时把 `candidate` 设为 `.`。

若本机缺 `cobc` 且可以使用 Docker，从本项目目录执行下面的容器示例。把 `run_dir` 换成本次通过静态检查的批次。容器从 Debian 软件源安装 GnuCOBOL，只读挂载候选目录，将日志、可执行文件与实际输出写入新的构建目录。如果已有可用的 GnuCOBOL 环境，也可在其中运行上面的本机命令。

```sh
run_dir=artifacts/demo-01
candidate=$(cd "$run_dir/candidate" && pwd) &&
build_dir="$PWD/$run_dir/build-container-01" &&
mkdir "$build_dir" &&
printf 'AA001Y\n' > "$build_dir/input" &&
printf 'AA\n' > "$build_dir/expected" &&
docker run --rm --workdir /src \
  --mount "type=bind,source=$candidate,target=/src,readonly" \
  --mount "type=bind,source=$build_dir,target=/out" \
  debian:bookworm-slim sh -ec '
    apt-get update > /out/packages.log 2>&1
    apt-get install -y --no-install-recommends gnucobol >> /out/packages.log 2>&1
    cobc -V > /out/compiler.txt
    cobc -fixed -I . -x -o /out/demo DEMO.cbl > /out/compile.log 2>&1
    /out/demo < /out/input > /out/actual 2> /out/run.log
    cmp /out/expected /out/actual
  '
```

容器退出 0 表示本轮安装、编译、执行与逐字节比较均成功。失败时从相应日志定位，保留本轮目录，用新目录复验。

**交付**　记录编译器及方言、选项、成员查找顺序、日志和新产物；执行记录含返回码与输出。

**通过条件**　合成例用新产物运行成功并输出单行 AA。目标环境的结论须有该环境自身的成功构建与运行证据。

**失败或资料不足**　缺工具仅能交付候选。构建失败保留日志并阻断运行；对产物版本有疑问时重新构建。

[步骤顺序与交接方式](../AGENT-WORKFLOW.md) · [附件用途对照](../materials.md)（C11、C12、C16（公开扩展））
