#此文件职责：只负责处理数据    给数据 → 处理数据 → return 结果
import base64
import hashlib

def str_to_bytes(data:str)->bytes:
    return data.encode("utf-8")

def bytes_to_str(data:bytes)->str:
    return data.decode("utf-8")

def xor_bytes(data: bytes, key: int) -> bytes:
    if not 0<=key<=255:
        raise ValueError("key must be between 0 and 255")
    return bytes([b ^ key for b in data])


def bytes_to_hex(data: bytes) -> str:
    return data.hex()


def encode_base64(data: bytes) -> str:
    encoded = base64.b64encode(data)
    return encoded.decode("ascii")


def calculate_sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_same(original: bytes, recovered: bytes) -> bool:
    return original == recovered