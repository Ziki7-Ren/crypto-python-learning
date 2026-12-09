import hashlib     

def sha256_text(text:str)->str:
    data=text.encode("utf-8")
    return hashlib.sha256(data).hexdigest() #hashlib.sha256() 会计算 SHA-256
                                            #.hexdigest() 把摘要字节写成十六进制字符串。

def bit_different(hex_a:str,hex_b:str)->int:
    value_a=int(hex_a,16)      #int(hex_a, 16) 把十六进制字符串转换成整数。
    value_b=int(hex_b,16)
    return (value_a^value_b).bit_count()  #.bit_count() 统计结果中有多少个 1

hash_a=sha256_text("hello")
hash_b=sha256_text("Hello")

print("hello的SHA-256:",hash_a)
print("Hello的SHA-256:",hash_b)
print("不同的比特数：",bit_different(hash_a,hash_b))
