from day05_1_crypto_utils import (
    str_to_bytes,
    bytes_to_str,
    xor_bytes,
    bytes_to_hex,
    encode_base64,
    calculate_sha256,
    is_same,
)

def get_valid_key()->int:
    while True:
        key_text=input("请输入0~255之间的XOR密钥:")

        try:
            key=int(key_text)
        except ValueError:
                print("错误：密钥必须是整数。")
                continue
        
        if 0<=key<=255:
             return key
       
        print("错误:密钥必须在0-255之间。")

def main()->None:
    message=input("请输入原始消息：")
    key=get_valid_key()

    message_bytes=str_to_bytes(message)
    message_hex=bytes_to_hex(message_bytes)
    message_base64=encode_base64(message_bytes)
    digest=calculate_sha256(message_bytes)

    cipher_text=xor_bytes(message_bytes,key)
    recovered_data=xor_bytes(cipher_text,key)
    recovered_message=bytes_to_str(recovered_data)
    print("原始消息：",message)
    print("utf-8字节:",message_bytes)
    print("16进制编码:",message_hex)
    print("base64编码:",message_base64)
    print("SHA-256摘要:",digest)
    print("XOR密文(十六进制):",bytes_to_hex(cipher_text))
    print("恢复结果：",recovered_message)
    print("是否恢复成功：",is_same(recovered_data,message_bytes))
if __name__=="__main__":
    main()
