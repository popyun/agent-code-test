# COBOL 源码生成开发参考

合成输入由两字节站点、三位数量和一位状态组成。主程序通过 COPY 引用记录布局，仅在状态为 Y 且数量至少为一时输出站点。源码、记录布局与静态检查器均为独立重写。

从本目录运行静态检查：

```sh
python3 check_source.py DEMO.cbl .
```

检查器读回固定格式源码和简单 COPY，按 CP932 解码并检查字节列、引用是否存在和循环引用。0 表示这些检查没有发现问题，1 表示有发现，2 表示遇到缩小检查范围的语法，3 表示读取或解码失败。其余 COBOL 语法由实际编译器判断。

如项目使用 GnuCOBOL，可在包含 `cobc` 的环境执行下面的合成示例。这是公开样例的可选构建入口。原型指定方言的实机证据仍须从对应环境取得。

```sh
cobc -fixed -I . -x -o demo DEMO.cbl
printf 'AA001Y\n' | ./demo
```

按合成规则，标准输出应为一行 `AA`。修改 COPY 后，重新构建再运行同一输入。

[加载 Agent、逐步提示词与验收条件](AGENT-WORKFLOW.md) · [正常运行与缺少 COPY 的恢复实录](RUN-VALIDATION.md) · [原案例](../../docs/cases/cobol-generation.md) · [本地与目标环境验证](../../docs/validation/cobol.md) · [附件用途与公开对应物](materials.md)

## Codex 启动提示词

在 Codex 中打开 `agent-code-test` 仓库根目录，将下面整段粘贴到新对话。每次运行选用新的输出目录。

```text
进入 examples/cobol-generation。
读取 .github/agents/cobol-builder.agent.md 和 .github/prompts/generate-cobol.prompt.md，以 cobol-builder 的身份按 AGENT-WORKFLOW.md 逐步执行。
以 DEMO.cbl 和 ITEMREC.cpy 为样例，只在本次运行目录生成候选。
按 01–06 核对六字节记录的站点、数量、状态和程序调用路径，对本次候选运行 check_source.py。
列出实际检查范围、返回码和发现。
接着执行 prompts/07-build-handoff.md 的公开构建示例。本机缺 cobc 时，若 Docker 可用，走该步的容器编译和逐字节比较。
若有 cobc，用固定格式和本次 COPY 目录编译候选，向新生成的程序输入 AA001Y，核对输出是否为一行 AA。
COPY 有改动时重编所有受影响的程序。
分别报告静态检查、GnuCOBOL 编译与样例运行、正式目标机验证的结论及证据位置。
缺编译器或目标机回执时，把相应项记为待验证。
```
