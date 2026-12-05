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
