#!/usr/bin/env python3
"""Exact finite Goldbach verifier for modest/replay tests.

Acceptance uses only Eratosthenes sieves and integer arithmetic.  No
probabilistic primality test is used.  The code is intentionally simple rather
than optimized; the scalable architecture is documented in RESULT.md.
"""
from __future__ import annotations
import argparse, hashlib, json, math, struct, time
from pathlib import Path


def simple_sieve(n: int) -> list[int]:
    if n < 2:
        return []
    a = bytearray(b"\x01") * (n + 1)
    a[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if a[p]:
            a[p*p:n+1:p] = b"\x00" * (((n - p*p)//p) + 1)
    return [i for i, v in enumerate(a) if v]


def segmented_sieve(lo: int, hi: int, base_primes: list[int]) -> bytearray:
    """Return primality flags for every integer in inclusive [lo, hi]."""
    if hi < lo:
        return bytearray()
    a = bytearray(b"\x01") * (hi - lo + 1)
    if lo <= 1:
        for x in range(lo, min(hi, 1) + 1):
            if x >= 0:
                a[x-lo] = 0
    for p in base_primes:
        if p*p > hi:
            break
        # max(p^2, ceil(lo/p)*p) is essential: do not mark p itself.
        start = max(p*p, ((lo + p - 1)//p)*p)
        if start <= hi:
            a[start-lo:hi-lo+1:p] = b"\x00" * (((hi-start)//p) + 1)
    return a


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_block(L: int, U: int, cutoff: int, base_primes: list[int], small_primes: list[int]):
    """Verify evens in inclusive [L,U] using witnesses p<=cutoff.

    Returns exact coverage information.  An uncovered n is NOT a counterexample;
    it only means this cutoff was insufficient.
    """
    L = max(4, L + (L & 1))
    U = U - (U & 1)
    if U < L:
        return {"L": L, "U": U, "covered": 0, "uncovered": [], "max_witness": None,
                "q_lo": None, "q_hi": None, "q_digest": sha256_bytes(b""),
                "witness_digest": sha256_bytes(b"")}
    q_lo = max(2, L - cutoff)
    q_hi = U - 3
    qbits = segmented_sieve(q_lo, q_hi, base_primes)
    witness_blob = bytearray()
    uncovered = []
    maxw = 0
    covered = 0
    for n in range(L, U + 1, 2):
        # Unique even-prime boundary case; all n>4 Goldbach partitions use odd primes.
        found = 2 if n == 4 else 0
        for p in ([] if n == 4 else small_primes):
            if p > cutoff or 2*p > n:
                break
            q = n - p
            if q_lo <= q <= q_hi and qbits[q-q_lo]:
                found = p
                break
        if found:
            covered += 1
            maxw = max(maxw, found)
        else:
            uncovered.append(n)
        witness_blob += struct.pack("<QQ", n, found)
    return {
        "L": L, "U": U, "covered": covered, "total": ((U-L)//2)+1,
        "uncovered": uncovered, "max_witness": maxw or None,
        "q_lo": q_lo, "q_hi": q_hi,
        "q_digest": sha256_bytes(bytes(qbits)),
        "witness_digest": sha256_bytes(bytes(witness_blob)),
    }


def global_cross_check(limit: int, block_results: list[dict], cutoff: int):
    """Independent simple full-range sieve check, for modest limits only."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            flags[p*p:limit+1:p] = b"\x00" * (((limit-p*p)//p)+1)
    primes = [p for p in range(2, min(cutoff, limit)+1) if flags[p]]
    truth = {}
    for n in range(4, limit+1, 2):
        w = 0
        for p in primes:
            if 2*p > n:
                break
            if flags[n-p]:
                w = p; break
        truth[n] = w
    for b in block_results:
        unc = set(b["uncovered"])
        for n in range(b["L"], b["U"]+1, 2):
            if (truth[n] == 0) != (n in unc):
                raise AssertionError(f"cross-check coverage mismatch at n={n}")
    return sha256_bytes(b"".join(struct.pack("<QQ", n, truth[n]) for n in sorted(truth)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=1_000_000)
    ap.add_argument("--block-size", type=int, default=100_000)
    ap.add_argument("--cutoff", type=int, default=10_000)
    ap.add_argument("--manifest", type=Path)
    ap.add_argument("--cross-check", action="store_true")
    args = ap.parse_args()
    if args.limit < 4 or args.block_size < 2 or args.cutoff < 3:
        raise SystemExit("invalid parameters")
    t0 = time.time()
    base_limit = math.isqrt(args.limit)
    base = simple_sieve(base_limit)
    small = simple_sieve(min(args.cutoff, args.limit//2))
    blocks=[]
    L=4
    while L <= args.limit:
        U=min(args.limit, L+args.block_size-1)
        blocks.append(verify_block(L,U,args.cutoff,base,small))
        L=U+1
    uncovered=[n for b in blocks for n in b["uncovered"]]
    maxw=max((b["max_witness"] or 0) for b in blocks)
    cross_digest=None
    if args.cross_check:
        cross_digest=global_cross_check(args.limit,blocks,args.cutoff)
    manifest={
        "schema":"g19-exact-goldbach-test-v1",
        "acceptance":"exact Eratosthenes only; no probabilistic primality tests",
        "limit":args.limit,"block_size":args.block_size,"cutoff":args.cutoff,
        "base_prime_limit":base_limit,"base_prime_count":len(base),
        "block_count":len(blocks),"covered_even_count":sum(b["covered"] for b in blocks),
        "uncovered_count":len(uncovered),"uncovered_first":uncovered[:100],
        "max_witness_within_cutoff":maxw or None,
        "cross_check":bool(args.cross_check),"cross_check_digest":cross_digest,
        "elapsed_seconds":round(time.time()-t0,6),"blocks":blocks,
    }
    payload=json.dumps(manifest,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
    manifest["manifest_payload_sha256"]=sha256_bytes(payload)
    text=json.dumps(manifest,indent=2,sort_keys=True,ensure_ascii=False)+"\n"
    if args.manifest:
        args.manifest.write_text(text,encoding="utf-8")
    print(text)
    raise SystemExit(0 if not uncovered else 2)

if __name__ == "__main__":
    main()
