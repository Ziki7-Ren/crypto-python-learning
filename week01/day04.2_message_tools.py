import base64
import hashlib

def get_valid_key()->int:
    while True:
        key_text=input("请输入0~255之间的XOR密钥：")

        try:
            key=int(key_text)
        except ValueError:
                print("错误：密钥必须是整数。")
                continue
        
        if 0<=key<=255:
             return key
       
        print("错误：密钥必须在0-255之间。")

def str_to_bytes(data:str)->bytes:
    return data.encode("utf-8")
def bytes_to_hex(data:bytes)->str:
     return data.hex()
def encodebase64(data:bytes)->str:
    encoded=base64.b64encode(data).decode("ascii")
    return encoded
def calculate_sha256(data:bytes)->str:
    digest=hashlib.sha256(data).hexdigest()
    return digest
def xor_text(data:bytes,key:int)->bytes:
    return bytes(byte^key for byte in data)
def bytes_to_str(data:bytes)->str:
    return data.decode("utf-8")
def is_same(original:str,recovered:str)->bool:
     return original==recovered
def run_tests() -> None:
    assert bytes_to_hex(b"AB") == "4142"
    assert xor_text(xor_text(b"AB", 1), 1) == b"AB"
    assert is_same(b"AB", b"AB")
    assert not is_same(b"AB", b"AC")

    print("所有测试通过")

def main()->None:
    message=input("请输入原始消息：")
    key_text=get_valid_key()

    message_bytes=str_to_bytes(message)
    message_hex=bytes_to_hex(message_bytes)
    message_base64=encodebase64(message_bytes)
    digest=calculate_sha256(message_bytes)

    cipher_text=xor_text(message_bytes,key_text)
    recovered_data=xor_text(cipher_text,key_text)
    recovered_message=bytes_to_str(recovered_data)
    print("原始消息：",message)
    print("utf-8字节：",message_bytes)
    print("16进制编码：",message_hex)
    print("base64编码：",message_base64)
    print("SHA-256摘要：",digest)
    print("XOR密文(十六进制)：",bytes_to_hex(cipher_text))
    print("恢复结果：",recovered_message)
    print("是否恢复成功：",is_same(recovered_message,message))
if __name__=="__main__":
    run_tests()
    main()