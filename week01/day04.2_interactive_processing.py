import base64
import hashlib

def xor_text(data:bytes,key:int)->bytes:
    return bytes(byte^key for byte in data)
def sha256_hex(data:bytes)->str:
    return hashlib.sha256(data).hexdigest()

message=input("请输入原始消息：")
key_text=input("请输入0-255的XOR密钥：")

try:
    key=int(key_text)

    if 0<=key<=255:
        data=message.encode("utf-8")
        hex_text=data.hex()
        base64_text=base64.b64encode(data).decode("ascii")
        digest=sha256_hex(data)

        cipher_text=xor_text(data,key)
        recovered_data=xor_text(cipher_text,key)
        recovered_message=recovered_data.decode("utf-8")

        print("原始消息：",message)
        print("utf-8字节：",data)
        print("16进制编码：",hex_text)
        print("base64编码：",base64_text)
        print("SHA-256摘要：",digest)
        print("XOR密文(十六进制)：",cipher_text.hex())
        print("恢复结果：",recovered_message)
        print("是否恢复成功：",recovered_message==message)
    else:
        print("错误：密钥必须在0-255之间")

except ValueError:
    print("错误：密钥必须是整数")
