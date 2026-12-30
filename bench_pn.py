# bench_pn.py
# Simple timing experiment for p(n) at n = 10^6
#   • RAD  : exact Rademacher via python-flint (fmpz.npartitions)
#   • HR   : Hardy–Ramanujan single-term asymptotic (variable precision)
#
# Requires: python-flint ≥ 0.7, mpmath

from time import perf_counter
import flint                       # FLINT wrapper (v0.7+)
from flint import fmpz             # exposes .npartitions()
from mpmath import mp              # high-precision floats

def hr_as(n: int, bits: int = 256):
    """
    Hardy–Ramanujan single-term asymptotic for p(n).
    """
    mp.prec = bits
    from mpmath import pi, sqrt, exp, sqrtpi
    return (1 / (4 * n * mp.sqrt(3))) * mp.e**(pi * mp.sqrt(2 * n / 3))

def run_single(method: str, n: int = 10**6, bits: int = 256):
    """
    Return (runtime_seconds, value) for the chosen method.
    method = "RAD" or "HR"
    """
    if method == "RAD":
        t0 = perf_counter()
        val = fmpz.npartitions(n)       # exact integer result
        t1 = perf_counter()
        return t1 - t0, val
    elif method == "HR":
        t0 = perf_counter()
        val = hr_as(n, bits)
        t1 = perf_counter()
        return t1 - t0, val
    else:
        raise ValueError("method must be 'RAD' or 'HR'")

if __name__ == "__main__":
    N     = 10**6       # problem size
    BITS  = 256         # precision for HR–AS

    sec_rad, val_rad = run_single("RAD", N)
    sec_hr , val_hr  = run_single("HR" , N, bits=BITS)

    print(f"n = {N}")
    print(f"RAD-FLINT  (exact)            : {sec_rad:.4f} s")
    print(f"HR–AS ({BITS}-bit precision) : {sec_hr :.4f} s")
