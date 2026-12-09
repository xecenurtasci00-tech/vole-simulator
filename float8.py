def unpack(byte):
    sign = (byte>>7)&1
    stored_exp = (byte>>4)&7
    mantissa= byte&15
    return sign, stored_exp, mantissa
if __name__ == "__main__":
    print(unpack(88))