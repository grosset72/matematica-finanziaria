"""Logo dell'Università di Padova per le slide Beamer: ricolora il logo
(PNG RGBA a 8 bit, estratto dal pptx) mantenendo la trasparenza e ne ritaglia
il sigillo, cioè la figura a sinistra. Usa solo la libreria standard.

Uso, dalla cartella economia/:
    python3 strumenti/logo_unipd.py ricolora origine.png destinazione.png B3071B
    python3 strumenti/logo_unipd.py sigillo origine.png destinazione.png
"""
import struct
import sys
import zlib


def leggi(percorso):
    """Larghezza, altezza e righe (bytearray RGBA) di un PNG RGBA a 8 bit."""
    b = open(percorso, 'rb').read()
    assert b[:8] == b'\x89PNG\r\n\x1a\n', 'non è un PNG'
    pos, idat, ihdr = 8, b'', None
    while pos < len(b):
        n = struct.unpack('>I', b[pos:pos + 4])[0]
        tipo, dati = b[pos + 4:pos + 8], b[pos + 8:pos + 8 + n]
        if tipo == b'IHDR':
            ihdr = dati
        elif tipo == b'IDAT':
            idat += dati
        pos += 12 + n
    w, h, bit, tipo_colore, _, _, interlacciato = struct.unpack('>IIBBBBB', ihdr)
    assert (bit, tipo_colore, interlacciato) == (8, 6, 0), \
        'serve un PNG RGBA a 8 bit non interlacciato'
    grezzo, bpp = zlib.decompress(idat), 4
    passo, righe, prec, i = w * bpp, [], bytearray(w * bpp), 0
    for _ in range(h):
        filtro, r = grezzo[i], bytearray(grezzo[i + 1:i + 1 + passo])
        i += 1 + passo
        for x in range(passo):
            a = r[x - bpp] if x >= bpp else 0
            su = prec[x]
            c = prec[x - bpp] if x >= bpp else 0
            if filtro == 1:
                r[x] = (r[x] + a) & 255
            elif filtro == 2:
                r[x] = (r[x] + su) & 255
            elif filtro == 3:
                r[x] = (r[x] + (a + su) // 2) & 255
            elif filtro == 4:
                p = a + su - c
                pa, pb, pc = abs(p - a), abs(p - su), abs(p - c)
                r[x] = (r[x] + (a if pa <= pb and pa <= pc else su if pb <= pc else c)) & 255
        righe.append(r)
        prec = r
    return w, h, righe


def scrivi(percorso, w, h, righe):
    def blocco(tipo, dati):
        return (struct.pack('>I', len(dati)) + tipo + dati
                + struct.pack('>I', zlib.crc32(tipo + dati) & 0xffffffff))
    grezzo = b''.join(b'\x00' + bytes(r) for r in righe)
    open(percorso, 'wb').write(b'\x89PNG\r\n\x1a\n'
        + blocco(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0))
        + blocco(b'IDAT', zlib.compress(grezzo, 9)) + blocco(b'IEND', b''))


def ricolora(righe, colore):
    """Dà a ogni pixel il colore esadecimale indicato, lasciando la trasparenza."""
    rgb = bytes.fromhex(colore)
    for r in righe:
        for x in range(0, len(r), 4):
            r[x:x + 3] = rgb
    return righe


def sigillo(w, righe, stacco=30):
    """Ritaglia la prima figura da sinistra: finisce dove cominciano almeno
    `stacco` colonne trasparenti. Restituisce larghezza, altezza e righe."""
    piene = [any(r[4 * x + 3] for r in righe) for x in range(w)]
    inizio = piene.index(True)
    fine = inizio
    while fine < w and any(piene[fine:fine + stacco]):
        fine += 1
    usate = [y for y, r in enumerate(righe)
             if any(r[4 * x + 3] for x in range(inizio, fine))]
    alto, basso = usate[0], usate[-1] + 1
    return fine - inizio, basso - alto, [r[4 * inizio:4 * fine] for r in righe[alto:basso]]


if __name__ == '__main__':
    comando, origine, destinazione = sys.argv[1:4]
    w, h, righe = leggi(origine)
    if comando == 'ricolora':
        ricolora(righe, sys.argv[4])
    elif comando == 'sigillo':
        w, h, righe = sigillo(w, righe)
    else:
        sys.exit(__doc__)
    scrivi(destinazione, w, h, righe)
    print(destinazione, w, 'x', h)
