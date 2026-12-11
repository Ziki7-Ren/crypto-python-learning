from day05_1_crypto_utils import xor_bytes, bytes_to_hex, is_same


def test_xor_bytes() -> None:
    encrypted = xor_bytes(b"AB", 1)
    recovered = xor_bytes(encrypted, 1)

    assert encrypted == b"@C"
    assert recovered == b"AB"


def test_bytes_to_hex() -> None:
    assert bytes_to_hex(b"AB") == "4142"


def test_is_same() -> None:
    assert is_same(b"AB", b"AB")
    assert not is_same(b"AB", b"AC")

def test_xor_boundaries() -> None:
    data = b"AB"

    assert xor_bytes(data, 0) == data

    encrypted = xor_bytes(data, 255)
    recovered = xor_bytes(encrypted, 255)

    assert recovered == data


def test_invalid_key() -> None:
    try:
        xor_bytes(b"AB", 256)
    except ValueError as error:
        assert str(error) == "key must be between 0 and 255"
    else:
        raise AssertionError("256 should raise ValueError")


if __name__ == "__main__":
    test_xor_bytes()
    test_bytes_to_hex()
    test_is_same()
    test_xor_boundaries()
    test_invalid_key()

    print("所有测试通过")