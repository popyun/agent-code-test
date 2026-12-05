# 09　从保存的输入读回条件

从已保存文件重读，验证每条记录的顺序、键、字节、精度以及能否触发指定条件。

**输入**　实际将传给作业的物理输入、第 07 步条件和字段定义。

**工具与操作**　读取第 08 步登记的路径，再与第 07 步的用例条件逐条比较。这段命令适用于本例的三条边界用例，发现内容或顺序变化时返回 1。正式文件调用项目解码器，将展开结果放在本次运行目录。

```sh
python3 - <<'PY'
from pathlib import Path
run = Path("artifacts/demo-01")
source = Path((run / "input.path").read_text(encoding="utf-8").strip())
rows = source.read_bytes().splitlines()
print(source, rows)
raise SystemExit(0 if rows == [b"99.99", b"100.00", b"100.01"] else 1)
PY
```

**交付**　每个用例的读回值、检查方法、异常与是否可执行。

**通过条件**　读回结果与确认过的用例一致；例如第二条确为 100.00。

**失败或资料不足**　若第二条实为 100.01，退回 08。保留读回差异，修正生成逻辑后再读。

[步骤顺序与交接方式](../AGENT-WORKFLOW.md) · [附件用途对照](../materials.md)（J10）
