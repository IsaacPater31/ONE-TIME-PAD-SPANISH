"""
otp/logic.py — Pure cipher logic, no UI dependencies.
Alphabet: A–Z + Ñ = 27 symbols
Encrypt:  C = (M + K) mod 27
Decrypt:  M = (C - K) mod 27
"""

ALPHABET = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
MOD      = 27

_L2N = {ch: i  for i, ch in enumerate(ALPHABET)}
_N2L = {i: ch  for i, ch in enumerate(ALPHABET)}


def normalize(text: str) -> str:
    """Strip non-alphabet chars and uppercase."""
    return "".join(c for c in text.upper() if c in _L2N)


def letter_to_num(ch: str) -> int:
    return _L2N[ch]


def num_to_letter(n: int) -> str:
    return _N2L[n % MOD]


def otp_encrypt(message: str, key: str) -> tuple[str, list[dict]]:
    """
    Returns (ciphertext, steps).
    Each step dict: m_ch, m_n, k_ch, k_n, raw, result, c_ch, op('+')
    """
    steps, out = [], []
    for mc, kc in zip(message, key):
        mn, kn  = _L2N[mc], _L2N[kc]
        raw     = mn + kn
        result  = raw % MOD
        c_ch    = _N2L[result]
        out.append(c_ch)
        steps.append(dict(
            m_ch=mc, m_n=mn,
            k_ch=kc, k_n=kn,
            raw=raw, result=result,
            c_ch=c_ch, op="+"
        ))
    return "".join(out), steps


def otp_decrypt(cipher: str, key: str) -> tuple[str, list[dict]]:
    """
    Returns (plaintext, steps).
    Python's % handles negative values correctly.
    Each step dict: m_ch, m_n, k_ch, k_n, raw, result, c_ch, op('−')
    """
    steps, out = [], []
    for cc, kc in zip(cipher, key):
        cn, kn  = _L2N[cc], _L2N[kc]
        raw     = cn - kn
        result  = raw % MOD
        c_ch    = _N2L[result]
        out.append(c_ch)
        steps.append(dict(
            m_ch=cc, m_n=cn,
            k_ch=kc, k_n=kn,
            raw=raw, result=result,
            c_ch=c_ch, op="−"
        ))
    return "".join(out), steps
