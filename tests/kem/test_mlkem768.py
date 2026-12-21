# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""ML-KEM-768 smoke test."""

from ratchetkit.algorithms.kem.mlkem_base import Mlkem768


def test_mlkem768_encapsulate_roundtrip():
    kem = Mlkem768()
    pair = kem.generate_keypair()
    secret, ct = kem.encapsulate(pair.public)
    assert kem.decapsulate(pair, ct) == secret
