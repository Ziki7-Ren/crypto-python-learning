def xor_byte(value,key):
    return value^key

message=65
key=23
ciphertext=xor_byte(message,key)
recovered=xor_byte(ciphertext,key)

print("明文十进制：",message)
print("密钥十进制：",key)
print("密文十进制：",ciphertext)
print("恢复结果十进制：",recovered)

print("明文二进制：",format(message,"08b"))
print("密钥二进制：",format(key,"08b"))
print("密文二进制：",format(ciphertext,"08b"))
print("恢复结果二进制：",format(recovered,"08b"))

print("恢复结果是否与原明文一致：",recovered==message)

wrong_key = 7
wrong_recovered = xor_byte(ciphertext, wrong_key)

print("错误密钥：", wrong_key)
print("错误密钥解密结果：", wrong_recovered)
print("错误密钥解密（二进制）：", format(wrong_recovered, "08b"))