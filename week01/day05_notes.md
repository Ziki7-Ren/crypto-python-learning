# Day 05：函数、模块、异常处理与测试

## 今日学习目标

今天把已有的消息处理程序从“能运行的脚本”往更清楚、可维护的项目结构推进，学习了：

- 函数的参数、返回值和局部变量
- `print()` 与 `return` 的区别
- 类型提示的作用
- Python 文件作为模块被导入
- `if __name__ == "__main__":` 的作用
- `raise`、`try`、`except`、`else` 和 `finally`
- 使用 `assert` 编写自动测试
- 对合法边界和非法输入进行测试
- 排查实际项目中的条件判断错误

---

## 一、函数：参数、处理过程与返回值

函数可以把一项操作封装起来，方便重复使用。

### `return` 和 `print()` 的区别

```text
print()
→ 把内容显示出来，主要给人看

return
→ 把结果交还给调用者，让程序后续继续使用
```
只有 `print()`、没有 `return` 的函数，默认返回 `None`：

### 函数调用的数据流

```text
主程序中的参数
    │
    │ 调用函数时传入
    ▼
函数参数接收数据
    │
    ▼
函数内部执行计算
    │
    │ return
    ▼
调用位置接收结果
    │
    ▼
继续用于打印、比较或其他计算
```

### 局部变量

函数里面创建的变量通常是局部变量，只能在函数内部使用：

`return result` 返回的是它当前保存的值，不会把变量名 `result` 本身带出函数。

---

## 二、类型提示

函数定义中可以写类型提示：

```python
def xor_bytes(data: bytes, key: int) -> bytes:
    ...
```

含义是：

```text
data: bytes
→ 预期 data 是 bytes

key: int
→ 预期 key 是 int

-> bytes
→ 预期函数返回 bytes
```

类型提示能够帮助程序员、编辑器和类型检查工具理解函数的使用方式。

但在普通 Python 运行时，类型提示本身通常不会自动强制检查参数类型。函数仍需要必要的输入验证。

例如，下面的提示不会自动阻止调用者传入字符串：

```python
xor_bytes("AB", 1)
```

实际项目需要通过测试、检查逻辑或其他工具确保调用方式正确。

---

## 三、把工具函数拆分到不同模块

一个 `.py` 文件可以作为 Python 模块被其他文件导入。

今天的项目按职责拆成三个文件：

```text
day05_2_message_tools.py
负责用户输入、显示结果、组织主流程

            │ 调用
            ▼

day05_1_crypto_utils.py
负责数据处理函数，例如 XOR、编码、哈希和比较

            ▲ 被测试
            │

day05_3_test_crypto_utils.py
负责检查工具函数是否符合预期
```

可以从工具模块导入函数：

```python
from day05_1_crypto_utils import xor_bytes
```

之后当前文件就可以调用：

```python
encrypted = xor_bytes(data, key)
```

函数实际定义仍然在 `day05_1_crypto_utils.py` 中；调用方只是获得了使用它的能力。

### 模块导入时会发生什么？

导入一个模块时：

- 模块顶层代码会执行。
- 函数定义会被载入，但函数体不会因为定义而自动执行。
- 函数体只有在被调用时才执行。

例如：

```python
# crypto_utils.py

print("A")

def test():
    print("B")
```

另一个文件执行：

```python
from crypto_utils import test
print("D")
test()
```

输出顺序是：

```text
A
D
B
```

原因：

```text
导入 crypto_utils
    ↓
执行模块顶层的 print("A")
    ↓
导入完成
    ↓
执行调用方的 print("D")
    ↓
调用 test()
    ↓
执行函数体里的 print("B")
```

### `if __name__ == "__main__":`

常见写法：

```python
def main() -> None:
    print("运行主程序")


if __name__ == "__main__":
    main()
```

它检查当前文件是否作为程序入口被直接运行。

直接运行文件：

```bash
python crypto_utils.py
```

此时：

```python
__name__ == "__main__"
```

条件成立，`main()` 会执行。

从其他文件导入：

```python
import crypto_utils
```

此时 `crypto_utils.py` 是作为模块导入，`__name__` 通常是模块名而非 `"__main__"`，因此这个条件不成立，`main()` 不会自动执行。

可以记成：

```text
模块顶层代码
→ 直接运行和 import 时都会执行

函数体
→ 只有调用函数时才执行

if __name__ == "__main__" 里面的代码
→ 当前文件作为程序入口直接运行时才执行
```

注意：`if __name__ == "__main__":` 不会阻止模块的所有代码运行；它只控制这个条件块里的代码。

---

## 四、异常处理：`raise`、`try` 和 `except`

单字节 XOR 的密钥范围是：

```text
0～255，包含 0 和 255
```

工具函数应该拒绝超范围的密钥：

```python
def xor_bytes(data: bytes, key: int) -> bytes:
    if not 0 <= key <= 255:
        raise ValueError("key must be between 0 and 255")

    return bytes([byte ^ key for byte in data])
```

这里：

```python
raise ValueError(...)
```

是主动抛出异常，表示传入的值不符合函数要求。

调用者可以使用 `try/except` 处理异常：

```python
try:
    result = xor_bytes(b"AB", 300)
    print("加密结果：", result)
except ValueError as error:
    print("加密失败：", error)

print("程序结束")
```

因为 `300` 超出范围，执行顺序是：

```text
调用 xor_bytes()
    ↓
检测到密钥不合法
    ↓
raise ValueError
    ↓
函数剩余的正常流程中断
    ↓
try 中剩余代码不再执行
    ↓
跳到匹配的 except
    ↓
显示错误信息
    ↓
异常被处理，继续执行 try/except 后面的代码
```

输出类似：

```text
加密失败： key must be between 0 and 255
程序结束
```

### `try / except / else / finally`

```python
try:
    result = xor_bytes(b"AB", 255)
    print("A")
except ValueError:
    print("B")
else:
    print("C")
finally:
    print("D")

print("E")
```

如果密钥为 `255`，没有异常，输出顺序是：

```text
A
C
D
E
```

如果密钥改成 `300`，产生 `ValueError`，输出顺序是：

```text
B
D
E
```

各部分作用：

```text
try
→ 尝试执行可能产生异常的代码

except
→ 发生匹配类型的异常时执行

else
→ try 中没有发生异常时执行

finally
→ 无论 try 是否发生异常，都会执行
```

发生异常时，`try` 中异常位置之后的代码不会继续执行。异常被 `except` 捕获并处理后，程序通常可以继续执行整个异常处理结构之后的代码。

### 用户输入检查与工具函数验证

用户输入时检查一次密钥，是为了给用户清楚的提示：

```text
输入是否是整数？
密钥是否在 0～255 之间？
```

`xor_bytes()` 内部再检查一次，是为了保护工具函数本身。以后其他程序也可能直接调用它，不应该依赖所有调用者都永远传入合法值。

```text
get_valid_key()
→ 检查并引导用户输入

xor_bytes()
→ 确保任何调用者传进来的 key 都合法
```

---

## 五、自动测试与 `assert`

测试文件可以用 `assert` 检查实际结果是否符合预期：

```python
assert bytes_to_hex(b"AB") == "4142"
```

如果条件成立，程序继续执行；如果不成立，Python 会抛出 `AssertionError`，测试失败。

例如：

```python
def test_xor_bytes() -> None:
    encrypted = xor_bytes(b"AB", 1)
    recovered = xor_bytes(encrypted, 1)

    assert encrypted == b"@C"
    assert recovered == b"AB"
```

这检查两件事：

1. `b"AB"` 与密钥 `1` 做 XOR 后得到预期密文。
2. 对密文再次使用相同密钥做 XOR，可以恢复原字节。

XOR 可逆的原因：

```text
(P XOR K) XOR K
= P XOR (K XOR K)
= P XOR 0
= P
```

### 测试边界值

密钥范围是 `0～255`，因此测试不应该只使用普通值 `1` 或 `42`，还要测试边界：

```python
def test_xor_boundaries() -> None:
    data = b"AB"

    assert xor_bytes(data, 0) == data

    encrypted = xor_bytes(data, 255)
    recovered = xor_bytes(encrypted, 255)

    assert recovered == data
```

原因：

```text
0    → 合法的最小边界
255  → 合法的最大边界
```

如果程序错误地只允许 `0 < key < 255`，普通值可能通过，但 `0` 和 `255` 会被错误拒绝。

### 测试非法值与预期异常

还应测试边界外的值：

```text
-1  → 小于最小值
256 → 大于最大值
```

测试函数可以这样写：

```python
def test_invalid_key() -> None:
    try:
        xor_bytes(b"AB", 256)
    except ValueError as error:
        assert str(error) == "key must be between 0 and 255"
    else:
        raise AssertionError("256 should raise ValueError")
```

逻辑是：

```text
如果 xor_bytes 正确抛出 ValueError
    ↓
进入 except
    ↓
检查错误信息

如果没有抛出 ValueError
    ↓
进入 else
    ↓
主动抛出 AssertionError
    ↓
测试失败
```

`pass` 表示“什么也不做”，常用于语法上需要一个代码块、但此处不需要额外处理的情况。

例如：

```python
except ValueError:
    pass
```

不过测试中也可以检查具体异常信息，让测试更有针对性。

---

## 六、今天的工具函数

今天整理了这些常用的数据处理函数：

```python
def str_to_bytes(data: str) -> bytes:
    return data.encode("utf-8")


def bytes_to_str(data: bytes) -> str:
    return data.decode("utf-8")


def xor_bytes(data: bytes, key: int) -> bytes:
    if not 0 <= key <= 255:
        raise ValueError("key must be between 0 and 255")

    return bytes([byte ^ key for byte in data])


def bytes_to_hex(data: bytes) -> str:
    return data.hex()


def encode_base64(data: bytes) -> str:
    encoded = base64.b64encode(data)
    return encoded.decode("ascii")


def calculate_sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_same(original: bytes, recovered: bytes) -> bool:
    return original == recovered
```

### 输入和输出类型整理

| 函数 | 输入 | 输出 | 用途 |
|---|---|---|---|
| `str_to_bytes` | `str` | `bytes` | 使用 UTF-8 将字符串转为字节 |
| `bytes_to_str` | `bytes` | `str` | 使用 UTF-8 将字节还原为字符串 |
| `xor_bytes` | `bytes` 和 `int` | `bytes` | 对每个字节执行 XOR |
| `bytes_to_hex` | `bytes` | `str` | 把字节表示为十六进制字符串 |
| `encode_base64` | `bytes` | `str` | Base64 编码并转为便于显示的字符串 |
| `calculate_sha256` | `bytes` | `str` | 返回 SHA-256 十六进制摘要 |
| `is_same` | 两个 `bytes` | `bool` | 比较两组字节是否完全相同 |

---

## 七、实际排错记录

今天运行消息工具时，输入合法密钥仍然触发了 `ValueError`。

检查 `xor_bytes()` 后发现条件写反了。

错误写法：

```python
if 0 <= key <= 255:
    raise ValueError("key must be between 0 and 255")
```

这会导致合法密钥反而报错。

正确写法：

```python
if not 0 <= key <= 255:
    raise ValueError("key must be between 0 and 255")
```

`not` 表示“条件不成立”。只有密钥不在 `0～255` 范围内时才抛出异常。

这次排错也说明了：

```text
看到 Traceback
    ↓
从最后几行确认异常类型和位置
    ↓
查看调用栈，找到出错函数
    ↓
检查函数收到的参数与判断条件
    ↓
修正后重新运行对应测试
```

另外，测试文件中的导入模块名必须和实际文件名一致。例如文件名是：

```text
day05_1_crypto_utils.py
```

就应写：

```python
from day05_1_crypto_utils import xor_bytes, bytes_to_hex, is_same
```

如果导入名与文件名不匹配，Python 可能找不到模块。

---

## 八、运行测试

在 `week01` 文件夹中运行：

```bash
python day05_3_test_crypto_utils.py
```

所有测试通过时，预期看到：

```text
所有测试通过
```

如果测试失败，先阅读 Traceback 的最后部分，确认失败的是哪一个测试、哪一行和哪种异常。

---

## 九、今日总结

今天的核心不是增加很多新算法，而是学习如何把程序组织得更清楚：

```text
消息工具接收用户输入
    ↓
主程序调用工具函数
    ↓
工具函数处理数据并 return 结果
    ↓
测试文件检查函数行为
```

需要记住的重点：

1. `print()` 显示结果；`return` 把结果交给程序继续使用。
2. 函数内部的局部变量不能在外部直接访问。
3. 类型提示说明预期类型，但本身通常不负责强制校验。
4. 导入模块会执行模块顶层代码，但函数体只有调用时才执行。
5. `if __name__ == "__main__":` 用来区分文件作为程序入口直接运行，还是作为模块被导入。
6. `raise` 主动报告错误；`try/except` 可以捕获并处理错误。
7. `else` 在没有异常时执行；`finally` 无论是否发生异常都会执行。
8. 测试要覆盖普通值、合法边界和非法边界。
9. 固定单字节 XOR 仅用于学习，不适合保护真实敏感信息。