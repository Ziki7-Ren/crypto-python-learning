## 一、综合复习与掌握度测试
1.第一关：概念判断   
    ↓        #需要加强“数据内容”和“Python 数据类型”的区分：“十六进制”描述的是数值或字节的表示形式，不是一种 Python 数据类型，类型是int
    ↓        # hex_text = data.hex()  #hex_text 是是十六进制内容的 str，不是“十六进制字节”。
第二关：代码预测     #原始字节 b"AB"
    ↓                   ├── XOR 42 ───────→ b"kh"
    ↓                   ├── .hex() ───────→ "4142"
    ↓                   ├── Base64 ───────→ "QUI="
    ↓                   └── SHA-256 ──────→ 64 个十六进制字符
    ↓
第三关：找错并修复  #沿着“输入类型→函数参数→处理逻辑→返回类型→程序入口”主动检查程序
    ↓
第四关：独立完成一个小功能
message
str
    │ UTF-8 encode
    ▼
原始字节
bytes
    │ XOR key
    ▼
密文字节
bytes
    │ 再次 XOR 同一个 key
    ▼
恢复字节
bytes
    │ 与原始字节比较
    ▼
True 或 False

## 二、正确性与安全性
程序正确性
→ 能否按照设计正常计算、恢复和处理错误

程序可靠性
→ 能否验证输入、处理异常和边界值

密码学安全性
→ 攻击者是否难以恢复明文、密钥或篡改数据

## 三、AES

## (1).AES整体认识
├── 对称加密：加密和解密使用同一把秘密密钥
├── 分组密码：按固定大小的数据块处理
└── 现代密码：通过多轮复杂变换提供安全性
# 1.AES的分组大小
AES 每次处理：128 bit = 16 byte    注意：AES 的分组大小始终是 128 bit，不会因为密钥长度变化而改变。
# 2.AES 的密钥长度
|   名称  |      密钥长度      |  轮数 |
| AES-128 | 128 bit = 16 byte | 10 轮 |  #这里的 AES-128 中的 128 主要表示密钥长度。
| AES-192 | 192 bit = 24 byte | 12 轮 |
| AES-256 | 256 bit = 32 byte | 14 轮 |
# 3.AES-128的整体结构  
                          #AES 不是“使用更长密钥做一次 XOR” 。 AES 确实会使用 XOR，但它还会进行多轮不同的变换。
16 字节明文
    ↓
排列成 4 × 4 字节状态矩阵
    ↓
初始 AddRoundKey
    ↓
第 1～9 轮
├── SubBytes
├── ShiftRows
├── MixColumns
└── AddRoundKey
    ↓
第 10 轮           #最后一轮没有 MixColumns。
├── SubBytes
├── ShiftRows
└── AddRoundKey
    ↓
16 字节密文
# 4.每一步的大致作用
SubBytes
→ 把每个字节替换成另一个字节
→ 引入非线性，使关系不容易用简单公式逆推

ShiftRows          #ShiftRows 会将每一行向左循环移动不同距离：第 0 行：不移动；第 1 行：左移 1 格；第 2 行：左移 2 格；第3行：左移3位
→ 移动矩阵中的各行   #“循环移动”意味着从左边移出去的元素会回到右边，不会丢失。                                                 
→ 打乱字节位置                                                           

MixColumns
→ 混合每一列中的字节
→ 让一个字节的变化影响更多位置

AddRoundKey
→ 将状态与本轮轮密钥进行 XOR
→ 把秘密密钥真正加入计算
# 5.这些操作产生的重要效果
混淆
→ 隐藏密钥与密文之间的关系

扩散
→ 让明文的一点变化传播到许多密文字节
# 6.雪崩效应
明文改变 1 bit → 密文中大量 bit 发生变化 → 雪崩效应（avalanche effect）
# 7.状态矩阵
AES 每次处理：128 bit = 16 byte，这 16 个字节在 AES 内部会排列成一个4 行 × 4 列的状态矩阵，英文叫 State。
 #注意，每个格子存放的是一个字节，AES 按列放入字节

输入字节序列                        输入索引 0、1、2、3   → 第一列
    ↓                              输入索引 4、5、6、7   → 第 2 列
每连续 4 个字节组成一列              输入索引 8、9、10、11 → 第 3 列
    ↓                              输入索引 12～15       → 第 4 列
4 列组成 AES 状态矩阵
# 8.为什么 ShiftRows 后面再执行 MixColumns，比始终在原来的列中混合更有利于扩散？
因为 ShiftRows → 把原本位于同一列的字节分散到不同列
     MixColumns→ 再混合每个新列中的字节
     多轮重复→ 一个局部变化逐渐传播到整个状态矩阵

# (2)与Python 连接起来
# 1.用 Python 表示状态矩阵
Python 可以用“列表里面放列表”表示矩阵：
state = [
    [0x00, 0x04, 0x08, 0x0C],
    [0x01, 0x05, 0x09, 0x0D],
    [0x02, 0x06, 0x0A, 0x0E],
    [0x03, 0x07, 0x0B, 0x0F],
]
state[行索引][列索引]   #索引仍然从 0 开始
# 2.从16字节构造状态矩阵
AES 的对应公式是：state[row][column] = data[4 × column + row]

函数运行流程:
检查 data 是否正好是 16 字节
    ↓
创建空状态矩阵 state
    ↓
row 从 0 到 3
    ↓
为当前行创建 current_row
    ↓
column 从 0 到 3
    ↓
计算输入索引：4 × column + row
    ↓
把对应字节加入 current_row
    ↓
一行完成后加入 state
    ↓
四行完成后 return state

注：1.状态矩阵是“外层列表中包含四个内层列表”：只使用一个索引state[0]， 取出外层列表中的第一个元素。由于这个元素本身是一个列表，所以结果是整行：[0, 4, 8, 12]；使用两个索引state[行][列]，才会取出一个具体格子。
2.为什么 AES 判断分组长度时应检查编码后的 bytes，不能只检查原字符串的字符数？
因为UTF-8 中，一个字符可能占不同数量的字节。AES 处理的是字节，而不是人看到的字符，所以必须检查：len(message.encode("utf-8"))
3.state[1][2] 的类型是什么？
int 因为状态矩阵里的每个格子保存的是一个字节的数值。在 Python 中，单个字节被取出来时表现为整数。

整个字节序列 b"AB" → bytes
从 bytes 取一个字节  → int

整个矩阵行             → list
从矩阵取一个格子       → int
# 3.用 Python 实现 ShiftRows
通用写法：shifted_row = row[shift:] + row[:shift]  其中 shift 表示左移几格

函数执行流程：
接收原状态矩阵
    ↓
创建空列表 shifted_state
    ↓
取第 0 行，左移 0 格
    ↓
取第 1 行，左移 1 格
    ↓
取第 2 行，左移 2 格
    ↓
取第 3 行，左移 3 格
    ↓
把每个新行加入 shifted_state
    ↓
返回新状态矩阵

注:执行这个函数后，原来的 state 会不会被修改？
原矩阵不会被修改.它不会修改原来的 state，而是创建并返回一个新矩阵。
原矩阵 state                 
    │ 读取每一行
    ▼
通过切片产生新行
    │
    ▼
加入新矩阵 shifted_state
    │
    ▼
返回新矩阵

原矩阵没有被改写

shift_rows(state)→ 不修改原矩阵→ 返回一个新矩阵
shift_rows_in_place(state)→ 直接修改原矩阵→ 返回 None
# 4.InvShiftRows：把行恢复原位
右移不同距离:row[-shift:] + row[:-shift]
# 5.AddRoundKey：加入轮密钥
AES 的状态矩阵和轮密钥矩阵都是 4 × 4，对应位置的字节执行 XOR：状态矩阵字节 XOR 轮密钥字节 = 新状态字节
AES 并不是每轮直接使用完全相同的原始密钥,每一轮都会使用由原始密钥推导出的对应轮密钥。

函数执行流程：
接收状态矩阵和轮密钥矩阵
    ↓
取相同位置的两个字节
    ↓
执行 XOR
    ↓
把结果加入新行
    ↓
把新行加入结果矩阵
    ↓
返回新的状态矩阵

AddRoundKey 自身可逆,同一个轮密钥再 XOR 一次，就能撤销这一次 AddRoundKey.
# 6.SubBytes：字节替换
SubBytes 会把状态矩阵里的每个字节，通过一张固定的替换表换成另一个字节。这张表叫：S-box（Substitution box，替换盒）

基本流程：  
 输入字节
    ↓
查 AES S-box
    ↓
获得替换后的字节

注意：
- SubBytes 不改变字节的位置。
- 它只替换每个位置上的字节值。
- S-box 是公开的，不是密钥。
- 它不是简单的加法或 XOR。

AES S-box 有 256 个输出，因为一个字节共有：0～255，也就是：0x00～0xff
S-box 通常排成 16 × 16：高位十六进制数字 → 行；低位十六进制数字 → 列
用十进制理解：row = byte// 16；column = byte % 16

SubBytes 的主要作用是引入：非线性，这有助于实现“混淆”，让密钥、明文和密文之间的关系更难分析。

完整查表流程：
输入字节 0x53
    ↓
十进制为 83
    ↓
83 // 16 = 5  → 行
83 % 16  = 3  → 列
    ↓
查 S-box 第 5 行第 3 列
    ↓
输出 0xed

SubBytes 仍然可逆。AES 解密需要恢复原数据，因此 S-box 必须是一对一的：每个输入字节→ 对应一个唯一输出字节
解密使用另一张表：Inverse S-box
原字节
    │ S-box
    ▼
替换后的字节
    │ Inverse S-box
    ▼
原字节

整个函数流程：假设完整的 S-box 已经保存在列表 S_BOX 中：
读取状态矩阵中的一个字节
    ↓
用字节值作为 S-box 索引
    ↓
获得替换后的字节
    ↓
加入新矩阵相同位置
# 7.MixColumns：把一列中的字节混合起来
AES 会把每一列的 4 个字节一起处理。它不是简单地把相邻字节交换，而是用固定规则计算出一列新的 4 个字节。

乘以 02规则：最高位是 0→ 左移一位；最高位是 1→ 左移一位，保留低 8 位，再 XOR 0x1b
这个 0x1b 是 AES 有限域运算中的约简常数。它在计算中的作用：让结果仍然保持在一个字节范围内。
AES 中乘以 03 可以用乘以 02 加 XOR 原字节来算：byte × 03 = (byte × 02) XOR byte

AES 规定输出的四个字节这样计算：
b0 = (02 × a0) XOR (03 × a1) XOR a2 XOR a3
b1 = a0 XOR (02 × a1) XOR (03 × a2) XOR a3
b2 = a0 XOR a1 XOR (02 × a2) XOR (03 × a3)
b3 = (03 × a0) XOR a1 XOR a2 XOR (02 × a3)

mix_columns(state)和 mix_single_column()的配合流程：
mix_columns(state)
    │
    ├─ 取第 0 列 → mix_single_column() → 放回 result 第 0 列
    ├─ 取第 1 列 → mix_single_column() → 放回 result 第 1 列
    ├─ 取第 2 列 → mix_single_column() → 放回 result 第 2 列
    └─ 取第 3 列 → mix_single_column() → 放回 result 第 3 列

MixColumns 流程:
一个状态矩阵
    ↓
按列取出 4 个字节
    ↓
mix_single_column(column)
    ↓
通过 AES 规则计算出 4 个新字节
    ↓
把结果放回新矩阵的同一列
    ↓
处理完全部 4 列
    ↓
返回新矩阵

# 8.AES加密流程
16 字节明文
    ↓
初始 AddRoundKey
    ↓
第 1～9 轮：每轮依次执行
SubBytes → ShiftRows → MixColumns → AddRoundKey
    ↓
第 10 轮：依次执行
SubBytes → ShiftRows → AddRoundKey
    ↓
16 字节密文
# 9.轮密钥
AddRoundKey 一共执行 11 次：初始阶段 1 次，加上 10 轮各 1 次。这意味着 AES-128 需要准备 11 个轮密钥：

原始密钥
    ↓ 密钥扩展（Key Expansion）
轮密钥 0：初始 AddRoundKey
轮密钥 1：第 1 轮
轮密钥 2：第 2 轮
...
轮密钥 10：第 10 轮

每个 AES 轮密钥都是 16 字节，因此 AES-128 的密钥扩展会生成：11 × 16 = 176 字节