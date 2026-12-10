message=input("请输入消息：")
key_text=input("请输入0~255之间的XOR密钥：")

try:
    key=int(key_text)

    if key>=0 and key<=255:  
        print("密钥有效")
        print("原始消息：",message)
        print("密钥：",key)
    else:
        print("错误：密钥必须在0-255之间")

except ValueError:
    print("错误：密钥必须是整数")