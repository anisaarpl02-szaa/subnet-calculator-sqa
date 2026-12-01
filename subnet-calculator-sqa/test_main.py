import pytest
from main import alokasi_vlsm


def test_alokasi_vlsm_urutan_dan_blok():
    hasil = alokasi_vlsm("192.168.10.0/24", [10, 50, 2])
    assert len(hasil) == 3
    assert hasil[0]["prefix"] == 26
    assert hasil[1]["prefix"] == 28
    assert hasil[2]["prefix"] == 30


def test_alokasi_vlsm_kapasitas_tidak_cukup():
    with pytest.raises(ValueError):
        alokasi_vlsm("192.168.1.0/30", [10])


def test_alokasi_vlsm_cidr_tidak_valid():
    with pytest.raises(ValueError):
        alokasi_vlsm("bukan-cidr", [10])