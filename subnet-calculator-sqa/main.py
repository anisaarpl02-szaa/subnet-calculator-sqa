import ipaddress
import math


def alokasi_vlsm(cidr: str, kebutuhan_host: list[int]) -> list[str]:
    if not kebutuhan_host:
        raise ValueError("Kebutuhan host tidak boleh kosong")
    for h in kebutuhan_host:
        if not isinstance(h, int) or isinstance(h, bool) or h <= 0:
            raise ValueError("Kebutuhan host harus bilangan bulat positif")

    try:
        induk = ipaddress.ip_network(cidr, strict=False)
    except ValueError as exc:
        raise ValueError("CIDR tidak valid") from exc

    if induk.version != 4 or induk.prefixlen > 30:
        raise ValueError("Subnet induk tidak cukup")

    cursor = int(induk.network_address)
    batas_akhir = int(induk.broadcast_address)
    hasil = []

    for host in sorted(kebutuhan_host, reverse=True):
        pangkat = max(2, math.ceil(math.log2(host + 2)))
        prefix = max(induk.prefixlen, min(30, 32 - pangkat))
        ukuran_blok = 2 ** (32 - prefix)

        if cursor + ukuran_blok - 1 > batas_akhir:
            raise ValueError("Kapasitas subnet induk tidak mencukupi")

        hasil.append(str(ipaddress.IPv4Network((cursor, prefix))))
        cursor += ukuran_blok

    return hasil