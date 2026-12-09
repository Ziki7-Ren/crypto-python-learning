import hashlib
import base64

def xor_bytes(data:bytes,key:int)->bytes:
    return bytes(value^key for value in data)

message="您好"
key=42

 #编码：字符串转换成UTF-8字节
data=message.encode("utf-8")

 # 编码：同一批字节用16进制和base64两种方式表示
hex_text=data.hex()
base64_text=base64.b64encode(data).decode("ascii")
 
 # 哈希：为输入生成固定长度摘要
hash_text=hashlib.sha256(data).hexdigest()

 # XOR教学实验：逐字节处理
cipher_text=xor_bytes(data,key)
cipher_text_hex=cipher_text.hex()

 # 使用相同密钥恢复字节，再解码成字符串
recovered_text=xor_bytes(cipher_text,key)
recovered_message=recovered_text.decode("utf-8")

print("原始字符串：",message)
print("UTF-8字节：", data)
print("十六进制编码：",hex_text )
print("Base64编码：", base64_text)
print("SHA-256摘要：", hash_text)
print("XOR密文（十六进制）：",cipher_text_hex)
print("XOR恢复结果：",recovered_message )
print("恢复是否成功：",recovered_message==message )

print("字符数量：", len(message))
print("UTF-8字节数：", len(data))
print("十六进制字符数：", len(hex_text))
print("Base64字符数：", len(base64_text))
print("SHA-256十六进制字符数：", len(hash_text))
print("XOR密文字节数：", len(cipher_text))
print("XOR密文十六进制字符数：", len(cipher_text_hex))
