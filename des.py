import pyDes

def padded_text(s):
    while len(s) % 8 != 0:
        s += ' '
    return s


def enc_des(text, key):
    text = padded_text(text)
    key = key[:8]
    k_ecb = pyDes.des(key, pyDes.ECB)
    e_ecb = k_ecb.encrypt(text)
    encrypted = e_ecb.hex()
    return encrypted


def dec_des(text, key):
    key = key[:8]
    k_ecb = pyDes.des(key, pyDes.ECB)
    e_ecb = bytes.fromhex(text)
    d_ecb = k_ecb.decrypt(e_ecb)
    decrypted = d_ecb.decode('utf-8')
    return decrypted
