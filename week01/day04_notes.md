# Day 04：交互式消息处理工具

## 用户输入

- `input()` 接收用户输入，返回值类型是 `str`。
- `int()` 可以把数字字符串转换成整数。
- XOR 是整数位运算，所以密钥必须转换成 `int`。

## 输入检查

XOR 函数逐字节处理数据，因此密钥范围为 `0～255`。

```python
if 0 <= key <= 255:
    print("密钥有效")
```

使用 `try/except` 处理无法转换成整数的输入：

```python
try:
    key = int(key_text)
except ValueError:
    print("错误：密钥必须是整数")
```

## 程序功能

交互式工具能够输出：

- 原始消息
- UTF-8 字节
- 十六进制编码
- Base64 编码
- SHA-256 摘要
- XOR 密文
- XOR 恢复结果

## 函数

```python
def xor_bytes(data: bytes, key: int) -> bytes:
    return bytes(byte ^ key for byte in data)


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()
```

## 测试结果

测试了以下输入：

- 中文和英文消息
- 密钥 `0`、`42` 和 `255`
- 超出范围的密钥 `300`
- 非整数密钥 `abc`
- 空字符串
- 只包含一个空格的字符串

空字符串的字节是 `b''`，一个空格的字节是 `b' '`。它们是不同的输入，因此 SHA-256 摘要不同。

## 安全性说明

固定单字节 XOR 会重复使用同一个密钥字节，容易泄露数据规律。这个程序用于学习字节、XOR、编码和哈希，不能用于保护真实敏感数据。