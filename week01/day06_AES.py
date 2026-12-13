#字节转状态矩阵
def data_to_state(data:bytes)->list:
    if not len(data)==16:
        raise  ValueError("AES block must be exactly 16 bytes.")
    state=[]
    for row in range(4):
        current_row=[]
        for column in range(4):
            index=column*4+row
            current_row.append(data[index])
        state.append(current_row)

    return state
#ShiftROW()
def shift_rows(state:list[list[int]])->list[list[int]]:
    shifted_state=[]
    for row_index in range(4):
        row=state[row_index]
        shifted_row=row[row_index:]+row[:row_index]
        shifted_state.append(shifted_row)
    return shifted_state

#InvShiftRows()
def inv_shift_rows(state:list[list[int]])->list[list[int]]:
    restored_state=[]
    for row_index in range(4):
        row=state[row_index]
        restored_row=row[-row_index:]+row[:-row_index]
        restored_state.append(restored_row)
    return restored_state

#AddRoundKey()
def add_round_key(state:list[list[int]],round_key:list[list[int]])->list[list[int]]:
    add_result=[]
    for row_index in range(4):
        new_row=[]
        for column_index in range(4):
           value=state[row_index][column_index] ^ round_key[row_index][column_index]
           new_row.append(value)
        add_result.append(new_row)
    return add_result

# #SubBytes()
# def sub_bytes(state:list[list[int]])->list[list[int]]:
#     sub_bytes_result=[]
#     for row in state:
#         new_row=[]
#         for byte in row:
#             new_byte=S_box[byte]
#             new_row.append(new_byte)
#         sub_bytes_result.append(new_row)

#MixColumn()
def multiply_by_02(value:int)->int:
    shifted=(value<<1 )& 0xFF
    if value&0x80:
        return shifted^0x1B
    return shifted

def multiply_by_03(value:int)->int:
    return multiply_by_02(value)^value

def mix_single_column(column: list[int]) -> list[int]:
    if len(column) != 4:
        raise ValueError("A column must contain exactly 4 bytes")

    a0, a1, a2, a3 = column

    b0 = multiply_by_02(a0) ^ multiply_by_03(a1) ^ a2 ^ a3
    b1 = a0 ^ multiply_by_02(a1) ^ multiply_by_03(a2) ^ a3
    b2 = a0 ^ a1 ^ multiply_by_02(a2) ^ multiply_by_03(a3)
    b3 = multiply_by_03(a0) ^ a1 ^ a2 ^ multiply_by_02(a3)

    return [b0, b1, b2, b3]


def mix_columns(state: list[list[int]]) -> list[list[int]]:
    mix_result = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    for column_index in range(4):
        column = [
            state[row_index][column_index]
            for row_index in range(4)
        ]

        mixed_column = mix_single_column(column)

        for row_index in range(4):
            mix_result[row_index][column_index] = mixed_column[row_index]

    return mix_result


round_key=data_to_state(range(16))    
state=data_to_state(range(16))
shifted_state=shift_rows(state)
restored_state=inv_shift_rows(shifted_state)
add_result=add_round_key(restored_state,round_key)
mix_result=mix_columns(state)
# sub_bytes_result=sub_bytes(state)
number=multiply_by_02(0x57)
print("状态矩阵为：",state)
print("ShiftRows后的矩阵为:",shifted_state)
print("InvShiftRows后的矩阵为:",restored_state)
print("AddAroundKey后的矩阵为:",add_result)
#print("SubBytes后的矩阵为:",sub_bytes_result)
print(f"number = {number} ({number:#04x})")
print("MixColumn后的矩阵为:",mix_result)