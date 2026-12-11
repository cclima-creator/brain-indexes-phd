# -*- coding: utf-8 -*-
"""The filter numbers written in the paper and in Risposte_dubbi (figure a01) must match the code.

Sine waves of known frequency go through the repository's own filter functions and the output
amplitude is measured. If someone changes a filter (band, order, type) this test fails until the
figure and the text are updated.
Run: pytest docs/methodology_paper/test_paper_filters.py
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import mne  # noqa: E402

from synchrony_criticality.phase import bandpass_filter  # noqa: E402
from photosensitive import config_ips_avalan, config_ips_sync  # noqa: E402
from edge_of_chaos import config_chaos  # noqa: E402

mne.set_log_level("ERROR")
FS = 250.0          # sampling rate stated in figure a01
DUR = 20.0          # long signal: no edge effects in the measured centre

# gain (output / input amplitude) stated in the answers document, at FS
FIR_EXPECTED = {10: 1.0, 40: 0.996, 45: 0.50, 48: 0.082, 50: 0.003}
BW_EXPECTED = {10: 1.0, 40: 0.77, 45: 0.50, 50: 0.25, 60: 0.04, 70: 0.005, 80: 0.001}


def _gain(filt, f):
    t = np.arange(int(DUR * FS)) / FS
    x = np.sin(2 * np.pi * f * t)[None, None]
    y = filt(x)[0, 0]
    m = slice(len(t) // 4, 3 * len(t) // 4)
    return y[m].std() / x[0, 0, m].std()


def _fir(x):   # = photosensitive/MAIN_IPS_AVALAN.band_filter for the broadband band
    lo, hi = config_ips_avalan.BANDS["broadband"]
    return mne.filter.filter_data(x.copy(), FS, lo, hi)


def _bw(x):    # = synchrony_criticality/phase.bandpass_filter as called by sync and chaos
    return bandpass_filter(x, FS, config_ips_sync.BANDS["broadband"], config_ips_sync.FILTER_ORDER)


def test_configs_are_the_ones_described():
    assert tuple(config_ips_avalan.BANDS["broadband"]) == (1.0, 40.0)
    assert tuple(config_ips_sync.BANDS["broadband"]) == (1.0, 45.0)
    assert tuple(config_chaos.BROADBAND) == (1.0, 45.0)
    assert config_ips_sync.FILTER_ORDER == 4 and config_chaos.FILTER_ORDER == 4


def test_fir_gains_match_answers_doc():
    for f, g in FIR_EXPECTED.items():
        assert abs(_gain(_fir, f) - g) < 0.01, f


def test_butterworth_gains_match_answers_doc():
    for f, g in BW_EXPECTED.items():
        assert abs(_gain(_bw, f) - g) < 0.01, f


def test_fir_stopband_below_minus_50_db():
    for f in (55, 60, 70, 80, 100):
        assert _gain(_fir, f) < 10 ** (-50 / 20), f


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
