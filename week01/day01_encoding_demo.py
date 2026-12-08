name="上海大学"
data=name.encode("utf-8")
hex_text=data.hex()

restored_data=bytes.fromhex(hex_text)
restored_name=restored_data.decode("utf-8")

print("原字符串：",name)
print("utf-8字节:",data)
print("十六进制：",hex_text)
print("恢复后的字节：",restored_data)
print("恢复后的字符串：",restored_name)
print("是否恢复成功：",name==restored_name)
print("字符数量：",len(name))
print("字节数量：",len(data))