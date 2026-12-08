def xor_encrypt(data:bytes,key:int)->bytes:
    encrypted_numbers=[]

    for byte in data:
        encrypted_numbers.append(byte^key)
    return bytes(encrypted_numbers)

message="你好，密码学!"
key=42

message_bytes=message.encode("utf-8")
ciphertext=xor_encrypt(message_bytes,key)
recovered_bytes=xor_encrypt(ciphertext,key)
recovered_message=recovered_bytes.decode("utf-8")

print("明文：",message)
print("明文字节：",message_bytes)
print("密文十六进制：",ciphertext.hex())
print("恢复结果：",recovered_message)
print("是否恢复成功：",recovered_message==message)

wrong_key=7
wrong_recovered_bytes=xor_encrypt(message_bytes,wrong_key)
wrong_recovered_message=wrong_recovered_bytes.decode("utf-8")

print("恢复结果（字节）：",wrong_recovered_bytes)
print("恢复结果（十六进制）：",wrong_recovered_bytes.hex())
print("恢复结果（字符串）：",wrong_recovered_message)
print("是否恢复成功：",wrong_recovered_message==message)