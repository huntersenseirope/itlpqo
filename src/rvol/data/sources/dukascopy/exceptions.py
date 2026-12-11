# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Errors raised while downloading Dukascopy data."""


class FetchError(RuntimeError):
    """One hour could not be downloaded, after every attempt."""
