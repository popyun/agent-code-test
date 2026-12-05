# 11　执行本次构建的批处理

先核对产物与输入版本，再从真实入口运行，分别保存标准输出、错误输出和进程返回码。

**输入**　本次有效 class、已读回输入、作业入口、本次独立输出位置。

**工具与操作**　在工程根目录重新读取第 08 步登记的输入路径，核对摘要仍与第 09 步一致。合成命令如下。重试前保留上次的输出、错误、返回码和差异记录，为新尝试选择独立的输出目录。

```sh
(
  input_path=$(cat artifacts/demo-01/input.path) && \
    java -cp target/classes example.FeeBatch "$input_path" > artifacts/demo-01/actual.txt 2> artifacts/demo-01/job.err
  job_rc=$?
  printf '%s\n' "$job_rc" > artifacts/demo-01/job.rc
  exit "$job_rc"
)
```

从 `job.rc` 读回退出状态，只有符合本次用例的状态才能进入输出比较。

**交付**　用例范围、产物、输入、运行参数、实际输出和退出状态。

**通过条件**　所用版本正确，结束状态符合该用例的运行约定，要求产生的输出可定位。内容正确性留给 12。

**失败或资料不足**　启动失败时核对路径和依赖。预期异常须匹配约定的发生条件；空的 stdout 本身无法证明作业成功。

[步骤顺序与交接方式](../AGENT-WORKFLOW.md) · [附件用途对照](../materials.md)（J12、J29）
