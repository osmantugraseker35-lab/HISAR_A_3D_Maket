"""HISAR-A+ paletli otonom hava savunma araci (ACV-30 govde) - 1:72 basilabilir maket.
Boy 7.0 m, en 3.9 m (firlatma kutulari dahil), govde tavani 2.2 m. Diger oranlar 2021 teslimat
fotograflarindan oranlamadir.
Koordinatlar mm. X: arkadan buruna, Y: sol (+Y), Z: yukari, z=0 yer.
"""
import math, os, sys
import numpy as np
from manifold3d import Manifold, CrossSection
from ortak import *

L, HW, ROOF = 97.2, 20.8, 30.6
ZU = 13.0                                   # ust govde tabani
TW = 13.3                                   # alt tekne yari genisligi
WIN, WOUT = TW + 0.13, 20.0                 # palet ic ve dis yuzu
TEKER, TR, TZ, BANT = [19.6, 30.1, 40.6, 54.2, 64.7, 75.2], 4.9, 6.1, 1.2
AVARA, CER, UZ, UR = 10.4, 89.6, 8.0, 3.4   # arkada avara, onde cer disli
KX = 36.8                                   # firlatma kutularinin boyuna ortasi
RX = 3.0                                    # radar donme ekseni
J = []


def daire(u, v, r, n=64):
    return CrossSection.circle(r, n).translate([u, v])


# ------------------------------------------------------------ PALETLER (+Y kurulur)
def palet():
    disk = [daire(x, TZ, TR) for x in TEKER]
    uc = [daire(AVARA, UZ, UR), daire(CER, UZ, UR)]
    dis = CrossSection.batch_hull([d.offset(BANT, JoinType.Round, 2.0, 64) for d in disk + uc])
    ic = dis.offset(-BANT, JoinType.Round, 2.0, 64)
    nok = np.array(max(dis.to_polygons(), key=len))
    seg = np.roll(nok, -1, axis=0) - nok
    uz = np.linalg.norm(seg, axis=1)
    top = np.concatenate([[0], np.cumsum(uz)])

    def yer(s):
        i = min(int(np.searchsorted(top, s, "right")) - 1, len(nok) - 1)
        t = seg[i] / uz[i]
        return nok[i] + t * (s - top[i]), t

    dis_bosluk, baklava = CrossSection(), CrossSection()
    n = int(top[-1] // 2.0)
    for k in range(n):
        p, t = yer(k * top[-1] / n)
        a = np.degrees(np.arctan2(t[1], t[0]))
        dis_bosluk += CrossSection.square([0.6, 0.9], True).rotate(a).translate(p.tolist())
        q, t = yer((k + 0.5) * top[-1] / n)
        ic_n = np.array([-t[1], t[0]])                                  # dis halka saat yonu tersine
        baklava += daire(*(q + ic_n * 0.65).tolist(), 0.32, 12)
    bant = c_xz(dis - ic - dis_bosluk, WIN, WOUT) - c_xz(baklava, WOUT - 0.4, WOUT + 1)

    ag = c_xz(ic.offset(0.05), WIN, WIN + 3.0)
    teker, lastik = [], []
    for x in TEKER:
        t = c_xz(daire(x, TZ, TR), WIN, WOUT)
        oyma = (daire(x, TZ, 3.6) - daire(x, TZ, 3.0)) + (daire(x, TZ, 1.25) - daire(x, TZ, 0.75))
        for k in range(6):
            a = 2 * np.pi * k / 6
            oyma += daire(x + 2.15 * np.cos(a), TZ + 2.15 * np.sin(a), 0.32, 16)
        t -= c_xz(oyma, WOUT - 0.6, WOUT + 1)
        teker.append(t)
        lastik.append(t ^ c_xz(daire(x, TZ, TR + 0.1) - daire(x, TZ, 3.6), WIN + 3.0, WOUT))
    for x, disli in ((AVARA, False), (CER, True)):
        d = daire(x, UZ, UR)
        if disli:
            for k in range(14):
                a = 2 * np.pi * k / 14
                d -= daire(x + UR * np.cos(a), UZ + UR * np.sin(a), 0.4, 12)
        t = c_xz(d, WIN, WOUT)
        oyma = daire(x, UZ, 1.0) - daire(x, UZ, 0.55)
        for k in range(8):
            a = 2 * np.pi * (k + 0.5) / 8
            oyma += daire(x + 2.0 * np.cos(a), UZ + 2.0 * np.sin(a), 0.42, 16)
        teker.append(t - c_xz(oyma, WOUT - 0.6, WOUT + 1))
    for x in (47.4,):                                                    # donus makarasi
        r = c_xz(daire(x, UZ + UR - 1.0, 1.1), WIN, WOUT - 0.6)
        teker.append(r)
    teker, lastik = union(teker), union(lastik)
    arka = ag - teker - bant
    aralik = union(c_xz(daire(x, TZ, TR + 0.45) - daire(x, TZ, TR), WOUT - 0.6, WOUT + 1) for x in TEKER)
    bant -= aralik
    teker -= bant
    # bakla cukurunun arkasinda 0.25 cidar kaliyordu, ic kenar 0.2 kalinlasti
    bant += c_xz(ic - ic.offset(-0.2, JoinType.Round, 2.0, 64), WIN, WOUT) - teker - aralik
    return bant - arka, teker, lastik, arka


bant, teker, lastik, ag = palet()
birim, birim_renk = {}, {}
D_TEK, K_TEK = d_sect(2.0, 1.4), r_sect(5.0, 3.4)
for ad, s in (("palet_sol", 1), ("palet_sag", -1)):
    ayna = (lambda m: m) if s > 0 else (lambda m: m.mirror([0, 1, 0]))
    g = [yan_gecme(f"{ad}: arka D pim", ad, "alt_govde", D_TEK, 28.0, 9.4, TW, s, bosluk=0.13),
         yan_gecme(f"{ad}: on dikdortgen pim", ad, "alt_govde", K_TEK, 62.0, 9.4, TW, s, bosluk=0.13)]
    J += g
    pim = union(j.pin for j in g)
    govde_ = ayna(bant + teker + ag)
    birim[ad] = govde_ + pim
    koyu = ayna(ag) + pim
    las = ayna(lastik)
    birim_renk[ad] = {"lastik": las, "koyuyesil": ayna(teker) - las, "koyu": koyu - ayna(teker), "palet": ayna(bant) - ayna(teker) - koyu}

# ------------------------------------------------------------ ALT TEKNE
alt = xz([[2.0, ZU], [2.0, 9.0], [5.0, 6.2], [90.0, 6.2], [96.5, ZU]], -TW, TW)
for y in (-7.0, 7.0):                                               # on ceki mapalari
    alt += hull(box(91.5, 92.0, y - 1.0, y + 1.0, 8.6, 11.0), box(91.5, 95.4, y - 1.0, y + 1.0, 10.6, 11.6)) \
        - cylx(80, 100, y, 10.2, 0.01)
for x in (90.9, 93.9):                                               # alt on sac civatalari
    for y in np.arange(-10.0, 11.0, 4.0):
        z = 6.2 + (x - 90.0) * (ZU - 6.2) / 6.5
        alt -= cylz(x, y, z - 0.4, z + 0.6, 0.5, seg=16)

for y in (-10.6, 10.6):                                              # on alt kosedeki cer yuvasi kabarmasi
    alt += hull(cylx(90.0, 90.5, y, 9.4, 2.4), cylx(93.0, 95.2, y, 10.4, 1.9))
    pah = [(y + 1.9 * np.cos(t), 10.4 + 1.9 * np.sin(t)) for t in np.linspace(np.pi, 2 * np.pi, 25)]
    alt += Manifold.hull_points([(95.2, v, z) for v, z in pah] + [(101.4 - z, v, 6.2) for v, z in pah]
                               + [(x, y + s * 1.9, z) for x, z in ((90.0, 6.2), (91.6, 8.0)) for s in (-1, 1)])   # alti 45 derece
# ------------------------------------------------------------ UST GOVDE
GX = 74.5                                                            # egik on sacin baslangici


def zg(x):
    return ROOF - max(0.0, x - GX) * (ROOF - 17.0) / (L - GX)


PLAN = [[0, -HW], [90.0, -HW], [L, -18.0], [L, 18.0], [90.0, HW], [0, HW]]
govde = xz([[0, ZU], [L, ZU], [L, 17.0], [GX, ROOF], [0, ROOF]], -HW, HW) ^ xy(PLAN, 0, 60)

ek, oyuk, sonra, koyu, cam, krem, kirmizi = [], [], [], [], [], [], []


def egik(c, d0, d1):
    """Egik on sac yuzeyi: u = y, v = yukari/geri, d = disa dogru."""
    a, b = L - GX, ROOF - 17.0
    n = float(np.hypot(a, b))
    return c.extrude(d1 - d0).translate([0, 0, d0]).transform([[0, -a / n, b / n, L], [1, 0, 0, 0], [0, b / n, a / n, 17.0]])


def kutu(x0, x1, y0, y1, h, z=None):
    """z verilmezse egik saca gomulu baslar."""
    y0, y1 = sorted((y0, y1))
    if z is None:
        return box(x0, x1, y0, y1, zg(x1) - 0.8, h)
    return box(x0, x1, y0, y1, z - 0.05, z + h)


# motor kapagi (sag) ve panjur
kapak = CrossSection.square([13.0, 13.0], True).offset(-2.0, JT).offset(2.0, JoinType.Round, 2.0, 32).translate([-5.0, 10.0])
ek.append(egik(kapak, -0.1, 0.45))
for v in np.arange(5.0, 15.0, 1.6):
    oyuk.append(egik(rect(-10.0, v, -1.0, v + 0.55), 0.05, 1.0))
# surucu kapagi (sol) ve periskoplar
ek.append(egik(daire(8.0, 14.0, 3.4), -0.1, 0.7) - egik(daire(8.0, 14.0, 2.8) - daire(8.0, 14.0, 2.3), 0.25, 2))
for y in (5.2, 8.0, 10.8):
    ek.append(kutu(76.0, 77.8, y - 1.0, y + 1.0, zg(76.0) + 1.3))
    cam.append(box(77.3, 77.8, y - 0.7, y + 0.7, zg(76.0) + 0.3, zg(76.0) + 1.0))
# on sac dipleri: sac hatti ve civatalar
oyuk.append(egik(rect(-19.0, 3.0, 19.0, 3.5), -0.35, 1))
for y in np.arange(-16.0, 17.0, 4.0):
    ek.append(egik(daire(y, 1.6, 0.5, 16), -0.1, 0.4))
# sis havani tupleri
for y in np.arange(-10.5, 11.0, 3.0):
    tup = cylz(0, 0, -0.8, 3.6, 1.0, seg=24) - cylz(0, 0, 2.6, 5, 0.5, seg=16)
    ek.append(tup.rotate([0, 35, 0]).translate([78.6, y, zg(78.6)]))
    koyu.append(cylz(0, 0, 2.0, 3.6, 1.05, seg=24).rotate([0, 35, 0]).translate([78.6, y, zg(78.6)]))


def on_kabarti(y0, y1, z0, z1, h=0.6, x=L):
    y0, y1 = sorted((y0, y1))
    return hull(box(x - 1.0, x, y0, y1, z0 - h, z1), box(x - 0.1, x + h, y0, y1, z0, z1))


# farlar ve burun ayrintilari
for s in (1, -1):
    ek.append(on_kabarti(s * 14.0, s * 17.6, 14.4, 17.6, 1.4))
    ek.append(cylx(L + 0.5, L + 2.0, s * 15.8, 16.1, 1.45, 32))
    krem.append(cylx(L + 1.6, L + 2.0, s * 15.8, 16.1, 1.0, 32))
for y in np.arange(-10.0, 11.0, 5.0):
    ek.append(cylx(L - 0.1, L + 0.45, y, 15.0, 0.55, 16))
ek.append(on_kabarti(-3.0, 3.0, 14.2, 16.0, 0.45))

# sol on: silah istasyonu govdesi (silahsiz) ve iki pencereli nisan kutusu
ist = kutu(81.0, 90.0, 12.0, 19.6, zg(81.0) + 2.2)
ist += cylz(85.0, 15.6, zg(81.0) + 2.1, zg(81.0) + 3.6, 2.6)
ist += kutu(82.0, 88.4, 12.8, 18.4, zg(81.0) + 7.2)
ist += box(83.0, 86.5, 10.8, 13.0, zg(81.0) + 3.5, zg(81.0) + 6.0) ^ hull(
    box(83.0, 86.5, 12.7, 13.0, zg(81.0) + 3.5, zg(81.0) + 6.0), box(83.0, 86.5, 10.8, 13.0, zg(81.0) + 5.6, zg(81.0) + 6.0))
ek.append(ist)
for y in (14.0, 17.2):
    cam.append(box(87.9, 88.4, y - 1.1, y + 1.1, zg(81.0) + 4.4, zg(81.0) + 6.4))
    oyuk.append(box(87.9, 89.0, y - 1.1, y + 1.1, zg(81.0) + 4.4, zg(81.0) + 6.4))
    sonra.append(box(87.3, 88.0, y - 1.1, y + 1.1, zg(81.0) + 4.4, zg(81.0) + 6.4))
# sag on: kamera ve lamba yigini
yig = kutu(83.0, 90.0, -19.6, -13.0, zg(83.0) + 2.0)
yig += box(83.6, 88.0, -18.8, -13.8, zg(83.0) + 1.9, zg(83.0) + 4.6)
yig += hull(box(84.0, 87.0, -18.0, -14.6, zg(83.0) + 4.5, zg(83.0) + 4.6), box(84.0, 89.0, -18.6, -14.0, zg(83.0) + 6.0, zg(83.0) + 7.6))
ek.append(yig)
for y in (-17.4, -15.2):
    oyuk.append(cylx(88.3, 90, y, zg(83.0) + 6.7, 0.8, 24))
    cam.append(cylx(88.0, 88.4, y, zg(83.0) + 6.7, 0.8, 24))

# on kose kutularindaki yuvarlak farlar
for y in (-18.0, 18.0):
    x0 = 90.0
    ek.append(hull(box(x0 - 0.2, x0, y - 1.0, y + 1.0, zg(x0) - 0.8, zg(x0) + 0.2), cylx(x0, x0 + 1.4, y, zg(81.0) - 1.6, 1.5, 32)))
    ek.append(box(x0 - 3.0, x0 + 0.1, y - 1.2, y + 1.2, zg(x0) - 0.8, zg(81.0) - 1.4))
    krem.append(cylx(x0 + 1.0, x0 + 1.4, y, zg(81.0) - 1.6, 1.0, 32))
    oyuk.append(cylx(x0 + 1.0, x0 + 2, y, zg(81.0) - 1.6, 1.0, 32))
    sonra.append(cylx(x0 + 0.6, x0 + 1.1, y, zg(81.0) - 1.6, 1.0, 32))
# yan duvarda egik saca kosut sac eki
for s in (1, -1):
    oyuk.append(xz([[L - 3.0, 14.6], [L - 2.4, 14.6], [GX - 3.0, ROOF - 3.0], [GX - 3.6, ROOF - 3.0]], *sorted((s * (HW - 0.35), s * (HW + 1)))))

# yan duvar: sac ekleri, civata sutunlari, adim tutamaklari
for s in (1, -1):
    for x in (15.0, 52.0, 73.0):
        oyuk.append(box(x, x + 0.5, s * (HW - 0.35), s * (HW + 1), ZU + 0.8, ROOF + 1))
    for x in (4.0, 11.0, 18.5, 24.0, 50.0, 56.0, 63.0, 70.0, 78.0, 84.0):
        for z in (15.0, 19.5, 24.0):
            if z < zg(x) - 2.0:
                ek.append(cylx(-0.1, 0.45, 0, 0, 0.45, 16).rotate([0, 0, s * 90]).translate([x, s * HW, z]))
    oyuk.append(box(-1, 89.0, s * (HW - 0.3), s * (HW + 1), ZU + 1.6, ZU + 2.1) - box(25.0, 49.0, -40, 40, 0, 60))

# arka yuz: rampa, kapi, kutular, stoplar
rampa = rect(-9.5, 14.2, 9.5, 27.6)
oyuk.append(c_yz(rampa - rampa.offset(-0.6, JT), -1, 0.4))
kapi = rect(-4.5, 16.0, 4.5, 25.5)
oyuk.append(c_yz(kapi - kapi.offset(-0.5, JT), -1, 0.35))


def arka(y0, y1, z0, z1, h=0.6):
    y0, y1 = sorted((y0, y1))
    return hull(box(0, 0.6, y0, y1, z0 - h, z1), box(-h, 0.1, y0, y1, z0, z1))


ek.append(arka(2.0, 3.6, 20.0, 21.4, 0.8))
for y in (-7.0, 7.0):                                                # rampa menteseleri
    ek.append(arka(y - 1.6, y + 1.6, 13.8, 14.8, 0.7))
for s in (1, -1):
    ek.append(arka(s * 11.0, s * 19.6, 22.6, 27.4, 2.6))
    ek.append(arka(s * 11.0, s * 19.6, 16.4, 17.4, 2.2))
    ek.append(arka(s * 14.5, s * 17.0, 17.3, 20.6, 1.4))
    kirmizi.append(box(-2.65, -2.1, *sorted((s * 17.2, s * 18.9)), 23.4, 25.4))
    ek.append(box(-2.65, -2.1, *sorted((s * 17.2, s * 18.9)), 23.4, 25.4))
    for z in (15.0, 25.5):
        ek.append(arka(s * 9.7, s * 10.9, z, z + 1.4, 0.9))

# tavan
T = ROOF


def tkutu(x0, x1, y0, y1, h=0.8):
    return box(x0, x1, y0, y1, T - 0.05, T + h)


for x, y, r in ((62.0, 9.0, 4.2), (60.0, -8.5, 3.6)):                # yuvarlak kapaklar
    k = cylz(x, y, T - 0.05, T + 1.1, r, r - 0.25) - (cylz(x, y, T + 0.7, T + 2, r - 0.7) - cylz(x, y, T, T + 3, r - 1.2))
    ek.append(k + tkutu(x - r - 0.4, x - r + 0.8, y - 1.2, y + 1.2, 1.0))
    for i in range(8):
        a = 2 * np.pi * i / 8
        ek.append(cylz(x + (r + 0.9) * np.cos(a), y + (r + 0.9) * np.sin(a), T - 0.05, T + 0.4, 0.4, seg=12))
ek.append(tkutu(28.0, 45.0, -8.0, 8.0, 1.2) - box(36.2, 36.8, -9, 9, T + 0.7, T + 3))      # kutular arasi donanim
ek.append(tkutu(29.5, 34.0, -6.0, -1.0, 3.4) + tkutu(39.0, 43.5, 1.5, 6.5, 2.6))
for y in (-4.5, 4.5):                                                # iki dik kutu
    ek.append(tkutu(47.5, 49.8, y - 1.4, y + 1.4, 5.5 if y < 0 else 7.5))
    koyu.append(box(47.5, 49.8, y - 1.4, y + 1.4, T + 3.8, T + 8.0))
ek.append(cylx(49.6, 57.0, 0.0, T + 0.9, 1.2) + tkutu(50.0, 56.6, -0.8, 0.8, 0.9))
for x0, x1, y in ((51.0, 70.0, 18.6), (51.0, 70.0, -18.6), (3.0, 20.0, -18.6)):            # kenar korkuluklari
    ray = tkutu(x0, x1, y - 0.4, y + 0.4, 1.7)
    for a in np.arange(x0 + 0.8, x1 - 2.4, 3.2):
        ray -= xz([[a, T - 0.1], [a + 2.4, T - 0.1], [a + 2.4, T + 0.4], [a + 1.8, T + 1.0], [a + 0.6, T + 1.0], [a, T + 0.4]], -30, 30)
    ek.append(ray)
ek.append(tkutu(66.0, 72.5, -17.0, -11.0, 2.0) + tkutu(20.0, 26.0, 8.0, 15.0, 1.6))
for x in np.arange(21.0, 25.5, 1.4):
    oyuk.append(box(x, x + 0.6, 8.6, 14.4, T + 1.1, T + 3))
# antenler (tek parca, 1.2 mm)
for x, y, z1 in ((70.5, -14.0, 52.0), (22.0, -15.0, 50.0)):
    ek.append(cylz(x, y, T - 0.05, T + 2.6, 1.3, 1.0, 24) + cylz(x, y, T + 2.5, z1, 0.6, seg=16))
    koyu.append(cylz(x, y, T + 2.6, z1, 0.7, seg=16))
# on sag ayna benzeri gorus kutusu
ek.append(tkutu(72.0, 73.6, 14.4, 16.0, 2.4) + hull(box(72.0, 73.6, 14.4, 16.0, T + 2.3, T + 2.4), box(72.0, 73.6, 13.4, 17.0, T + 3.4, T + 5.2)))

govde += union(ek)
govde -= union(oyuk)
govde += union(sonra)

# ------------------------------------------------------------ FIRLATMA KUTULARI (+Y kurulur)
KY0 = HW + 0.13
KY1 = KY0 + 5.9
Z0, Z1 = 13.8, 74.0                          # boy, govde boyunun 0.62'si
BANTLAR = [Z0 + 0.2, Z0 + 0.26 * (Z1 - Z0), Z0 + 0.49 * (Z1 - Z0), Z0 + 0.73 * (Z1 - Z0), Z1 - 2.0]
kutu_, ok_ = [], []
for x0 in (KX - 9.8, KX + 0.2):
    x1 = x0 + 9.6
    k = box(x0, x1, KY0, KY1, Z0, Z1)
    for z in BANTLAR:
        k += box(x0 - 0.45 if x0 < KX else x0, x1 + 0.45 if x0 > KX else x1, KY0, KY1, z, z + 1.6)
        for dz in (0.0, 1.15):
            k -= box(x0 - 1, x1 + 1, KY1 - 0.3, KY1 + 1, z + dz, z + dz + 0.45)
    for u in (x0 + 1.2, x0 + 3.1, x1 - 3.6, x1 - 1.7):                # sac oluklari
        k -= box(u, u + 0.5, KY1 - 0.3, KY1 + 1, Z0 + 2.2, Z1 - 2.3)
    xm = x0 + 4.8
    k -= box(xm - 0.3, xm + 0.3, KY0 - 1, KY1 + 1, Z1 - 0.5, Z1 + 1)          # kapak cizgisi
    ok = c_xz(cs([(xm - 0.4, 45.0), (xm + 0.4, 45.0), (xm + 0.4, 48.0), (xm + 1.3, 48.0), (xm, 50.2), (xm - 1.3, 48.0), (xm - 0.4, 48.0)]),
              KY1 - 0.35, KY1 + 1)
    cer = rect(xm - 1.6, 19.0, xm + 1.6, 23.0)
    cer = c_xz(cer - cer.offset(-0.45, JT), KY1 - 0.35, KY1 + 1)
    k -= ok + cer
    ok_.append((ok + cer).translate([0, -0.05, 0]) ^ box(0, L, KY1 - 0.4, KY1 - 0.3, 0, 99))
    kutu_.append(k)
kutu_ = union(kutu_)
dikme = []
for x in (KX - 6.8, KX + 5.0):                                       # kaldirma kollari: ucgen yanaklar
    d = yz([[KY0, ROOF + 0.3], [HW - 7.5, ROOF + 0.3], [HW - 7.5, ROOF + 2.6], [KY0, 55.0]], x, x + 1.8)
    d -= yz([[HW - 3.6, ROOF + 2.4], [HW - 0.8, ROOF + 2.4], [HW - 0.8, ROOF + 11.0]], x - 1, x + 3)
    d -= cylx(x - 1, x + 3, HW - 5.6, ROOF + 2.0, 0.7, 24)
    dikme.append(d)
dikme.append(box(KX - 5.1, KX + 5.1, HW - 1.6, KY0 + 0.1, ROOF + 12.0, ROOF + 14.0))        # kol arasi travers
dikme.append(box(KX - 1.0, KX + 1.0, HW - 3.0, KY0 + 0.1, ROOF + 2.0, ROOF + 15.0))         # hidrolik
ic_ek = []
for x, z, w, h, d in ((KX - 3.6, 58.0, 7.2, 4.0, 1.6), (KX - 2.0, 64.0, 4.0, 3.0, 2.2), (KX - 9.0, 40.0, 2.4, 9.0, 1.2), (KX + 6.8, 36.0, 2.4, 7.0, 1.2)):
    ic_ek.append(box(x, x + w, KY0 - d, KY0 + 0.1, z, z + h))
for z in np.arange(50.0, 57.0, 2.2):
    ic_ek.append(box(KX - 8.5, KX + 8.5, KY0 - 0.6, KY0 + 0.1, z, z + 0.8))
mekanik = union(dikme) + union(ic_ek)
tek_kutu = kutu_ + mekanik

D_KUT, K_KUT = d_sect(2.0, 1.4), r_sect(5.0, 3.4)
kutular, kutu_renk, kutu_ana = {}, {}, {}
for ad, s in (("kutu_sol", 1), ("kutu_sag", -1)):
    ayna = (lambda m: m) if s > 0 else (lambda m: m.mirror([0, 1, 0]))
    za, zb = (18.6, 26.0) if s > 0 else (26.0, 18.6)                  # sol/sag karismasin
    g = [yan_gecme(f"{ad}: D pim", ad, "ust_govde", D_KUT, KX, za, HW, s, bosluk=0.13),
         yan_gecme(f"{ad}: dikdortgen pim", ad, "ust_govde", K_KUT, KX, zb, HW, s, bosluk=0.13)]
    J += g
    pim = union(j.pin for j in g)
    for j in g:
        govde -= j.yuva
    kutular[ad] = ayna(tek_kutu) + pim
    isaret = ayna(union(ok_))
    bantlar = ayna(union(box(0, L, KY1 - 1.0, KY1 + 1, z, z + 1.6) for z in BANTLAR))
    ana = ayna(kutu_)
    kutu_renk[ad] = {"koyuyesil": (ana ^ bantlar) - isaret, "kamyesil": ana - bantlar - isaret, "krem": ana ^ isaret,
                     "koyu": ayna(mekanik) - ana + pim}
    kutu_ana[ad] = ana

# ------------------------------------------------------------ DIREK (kule) ve elektro-optik baslik
kesit = cs([(-2.5, -2.5), (2.5, -2.5), (2.5, 0.9), (0.9, 2.5), (-2.5, 2.5)])
DX = 13.5
jd = dik_gecme("direk: kirik koseli pim", "direk", "ust_govde", kesit, DX, 0, ROOF)
J.append(jd)
govde += jd.pin
direk = box(8.0, 19.5, -5.5, 5.5, ROOF, ROOF + 6.0)


def kol_x(z):
    """Kol ekseninin z yuksekligindeki x'i: tabanda 10.5, dirsekte radar ekseni."""
    return 10.5 + (RX - 10.5) * (z - ROOF) / (76.0 - ROOF)


for s in (1, -1):
    direk += hull(box(kol_x(ROOF) - 2.4, kol_x(ROOF) + 2.4, s * 1.7, s * 4.4, ROOF + 1.5, ROOF + 1.6),
                  box(RX - 1.9, RX + 1.9, s * 1.2, s * 3.6, 75.9, 76.0))
    direk -= box(9.5, 14.5, s * 4.4, s * 7, ROOF + 1.4, ROOF + 4.6)


def cubuk(p0, p1, r):
    return hull(cylz(p0[0], p0[1], p0[2] - 0.3, p0[2] + 0.3, r, seg=24), cylz(p1[0], p1[1], p1[2] - 0.3, p1[2] + 0.3, r, seg=24))


# piston: one dogru tabandan kolun ust kismina
p0, pu = (16.5, 0, ROOF + 5.6), (kol_x(66.0) + 1.0, 0, 66.0)
orta = tuple((u + v) / 2 for u, v in zip(p0, pu))
direk += cubuk(p0, orta, 1.7) + cubuk(orta, pu, 1.1)
for z in (48.0, 66.0):
    direk += box(kol_x(z) - 1.6, kol_x(z) + 1.6, -2.4, 2.4, z - 1.0, z + 1.0)
for z0, yw in ((41.0, 2.8), (56.0, 2.6)):                             # kolun arkasindaki hidrolik kutulari
    x = kol_x(z0)
    direk += hull(box(x - 2.2, x - 1.2, -yw, yw, z0, z0 + 0.1), box(x - 3.8, x - 0.6, -yw, yw, z0 + 2.4, z0 + 6.0))
for z in (68.0, 70.4, 72.8):                                          # dirsek altindaki disli sira
    x = kol_x(z) + 1.6
    direk += hull(box(x - 0.6, x, -3.0, 3.0, z - 0.9, z - 0.8), box(x - 0.6, x + 0.9, -3.0, 3.0, z, z + 0.8))
# elektro-optik kutu: one tasar, alti 45 derece
EOZ = 86.0
eo = hull(box(RX - 2.4, RX + 2.4, -3.4, 3.4, 72.0, 72.1), box(RX - 5.0, RX + 10.0, -5.2, 5.2, 79.6, 79.7))
eo += box(RX - 5.0, RX + 10.0, -5.2, 5.2, 79.6, EOZ)
LENS = ((-3.0, 1.3), (0.4, 1.3), (3.6, 0.8))
for y, rr in LENS:
    eo -= cylx(RX + 9.2, RX + 12, y, 82.8, rr, 32)
eo_cam = union(cylx(RX + 8.9, RX + 9.2, y, 82.8, rr, 24) for y, rr in LENS)
for s in (1, -1):
    eo -= box(RX - 1.0, RX + 7.0, s * 4.85, s * 7, 80.6, 85.0) - box(RX - 0.5, RX + 6.5, -9, 9, 81.1, 84.5)
direk += eo
radar_yuva = cylz(RX, 0, EOZ - 5.0, EOZ + 0.1, 1.7) + cylz(RX, 0, EOZ - 0.4, EOZ + 0.1, 1.7, 2.1)
direk -= radar_yuva + jd.yuva
direk_koyu = direk ^ box(kol_x(48.0) + 2.6, 22, -1.8, 1.8, ROOF + 6.0, 62.0)

# ------------------------------------------------------------ RADAR (doner)
RUST = ROOF + 2 * (Z1 - ROOF)                # tavandan radar tepesi, tavandan kutu tepesinin 2 kati
RALT = RUST - 13.0
radar_pim = peg(CrossSection.circle(1.5, 48), 4.6, 0.4).mirror([0, 0, 1]).translate([RX, 0, EOZ])
boyun = cylz(RX, 0, EOZ, RALT - 5.0, 2.5)
boyun += cylz(RX, 0, EOZ + 5.0, EOZ + 6.4, 3.3) + cylz(RX, 0, EOZ + 6.3, EOZ + 7.3, 3.3, 2.5)
boyun += box(RX - 2.6, RX + 3.6, -4.2, 4.2, RALT - 6.0, RALT + 0.1)
for z in (RALT - 4.2, RALT - 2.4):
    boyun -= (box(RX - 9, RX + 9, -9, 9, z, z + 0.5) - box(RX - 2.25, RX + 3.25, -3.85, 3.85, z - 1, z + 1))
# kama bicimli bas: on yuz geriye yatik, ust dar, kose kirik
yan_profil = [(RX - 2.2, RALT), (RX + 3.4, RALT), (RX + 5.2, RALT + 1.8), (RX + 5.2, RALT + 3.6),
              (RX + 0.4, RUST), (RX - 3.4, RUST), (RX - 4.0, RUST - 1.2), (RX - 4.0, RALT + 1.6)]
on_profil = [(-8.4, RALT), (8.4, RALT), (9.5, RALT + 1.1), (9.5, RUST - 1.1), (8.4, RUST), (-8.4, RUST), (-9.5, RUST - 1.1), (-9.5, RALT + 1.1)]
panel = xz(yan_profil, -10, 10) ^ yz(on_profil, RX - 9, RX + 9)
panel -= box(RX - 9, RX - 3.6, -0.35, 0.35, RALT - 1, RUST + 1)                  # arka yuz iki goz
for y in (-7.8, 1.3):
    for z in (RALT + 3.0, RUST - 3.6):
        panel -= box(RX - 9, RX - 3.6, y, y + 6.5, z, z + 0.45)
# on yuz cercevesi: egik yuzeye paralel oyuk
egim = xz([(RX + 5.2 - 0.35, RALT + 3.6), (RX + 0.4 - 0.35, RUST), (RX + 9, RUST), (RX + 9, RALT + 3.6)], -8.2, 8.2)
panel -= egim ^ (box(RX - 9, RX + 9, -8.2, 8.2, RALT + 4.4, RUST - 0.8) - box(RX - 9, RX + 9, -7.7, 7.7, RALT + 4.9, RUST - 1.3))
radar = panel + boyun + radar_pim
J.append(Joint("radar: yuvarlak pim (doner)", "radar", "direk", radar_pim, radar_yuva, (0, 0, 1), 4.6))

# ------------------------------------------------------------ govde gecmeleri
D_GOV, K_GOV = d_sect(3.0, 2.0).rotate(90), r_sect(5.0, 8.0)
g = [dik_gecme("ust_govde: arka D pim", "ust_govde", "alt_govde", D_GOV, 24.0, 0, ZU),
     dik_gecme("ust_govde: on dikdortgen pim", "ust_govde", "alt_govde", K_GOV, 70.0, 0, ZU)]
J += g
for j in g:
    alt += j.pin
    govde -= j.yuva
for j in J:
    if j.es == "alt_govde" and j.parca.startswith("palet"):
        alt -= j.yuva

# ------------------------------------------------------------ parcalar


# ------------------------------------------------------------ kamuflaj
# Uc renk: yesil zemin, kahverengi ve siyah. Lekeler uc boyutlu, kenardan tavana donerek gecer.
# Yalniz govde ve firlatma kutulari; direk, radar ve yuruyus takimi duz. (x, y, z, rx, ry, rz)
KAHVE = [(3, -21, 24, 9, 8, 10), (46, -20, 13, 14, 8, 7), (86, -21, 15, 11, 8, 7),          # sag yan
         (14, 21, 17, 12, 8, 8), (58, 21, 25, 11, 8, 9), (93, 20, 18, 9, 8, 7),             # sol yan
         (61, 8, 31, 11, 10, 5), (15, -8, 31, 12, 10, 5), (95, 10, 17, 8, 9, 7), (0, 11, 26, 7, 9, 7),
         (44, -25, 47, 8, 6, 6), (30, -25, 57, 7, 6, 5), (44, 25, 47, 8, 6, 6), (30, 25, 57, 7, 6, 5)]
KARA = [(19, -21, 22, 12, 8, 9), (66, -21, 24, 11, 8, 11), (75, -21, 16, 9, 8, 6),
        (32, 21, 23, 11, 8, 9), (76, 21, 18, 12, 8, 8), (2, 21, 29, 7, 8, 6),
        (36, 12, 31, 10, 9, 5), (74, -10, 31, 10, 9, 5), (8, 10, 31, 8, 9, 5),
        (88, -4, 23, 9, 9, 8), (93, -15, 12, 7, 8, 7), (0, -8, 18, 7, 9, 8),
        (31, -25, 30, 9, 6, 6), (41, -25, 27, 7, 6, 6), (43, -25, 67, 9, 6, 6), (32, -25, 70, 7, 6, 5),
        (31, 25, 30, 9, 6, 6), (41, 25, 27, 7, 6, 6), (43, 25, 67, 9, 6, 6), (32, 25, 70, 7, 6, 5)]


def lekeler(lst):
    def alan(x, y, z):
        en = 4.0
        for a, b, c, p, q, t in lst:
            d = ((x - a) / p) ** 2 + ((y - b) / q) ** 2 + ((z - c) / t) ** 2
            if d < en:
                en = d
        return (1.0 - math.sqrt(en) + 0.2 * math.sin(0.33 * x + 0.25 * z + 1.0) * math.sin(0.31 * y - 0.29 * x)
                + 0.12 * math.sin(0.47 * z + 0.41 * y + 0.17 * x))
    return Manifold.level_set(alan, [-10, -34, 0, 108, 34, 80], 1.0)


kahve, kara = lekeler(KAHVE), lekeler(KARA)


def adalar(m, hacim, en_kucuk=8.0):
    """m yuzeyinde hacmin icinde veya disinda kalan kucuk boya adaciklarinin kutulari."""
    m = m.as_original()
    kutucuk = []
    for parca in (m ^ hacim, m - hacim):
        g = parca.to_mesh()
        v = np.asarray(g.vert_properties)[:, :3]
        t = np.asarray(g.tri_verts)
        yuz = np.zeros(len(t), bool)                                    # m'nin kendi yuzeyinden gelen ucgenler
        sinir = list(g.run_index)
        for i, kimlik in enumerate(g.run_original_id):
            if kimlik == m.original_id():
                yuz[sinir[i] // 3:sinir[i + 1] // 3] = True
        t = t[yuz]
        _, es = np.unique(v.round(3), axis=0, return_inverse=True)
        es = es.reshape(-1)
        kok = list(range(len(v)))

        def bul(i):
            while kok[i] != i:
                kok[i] = kok[kok[i]]
                i = kok[i]
            return i
        for a, b, c in es[t]:
            kok[bul(b)] = bul(a)
            kok[bul(c)] = bul(a)
        alan = np.linalg.norm(np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]), axis=1) / 2
        grup = np.array([bul(es[a]) for a in t[:, 0]])
        for k in np.unique(grup):
            if alan[grup == k].sum() < en_kucuk:
                p = v[t[grup == k]].reshape(-1, 3)
                lo, hi = p.min(0) - 0.05, p.max(0) + 0.05
                kutucuk.append(box(lo[0], hi[0], lo[1], hi[1], lo[2], hi[2]))
    return kutucuk


def temiz(m, hacim):
    """Kucuk adaciklari cevresindeki renge katar."""
    for _ in range(3):
        k = adalar(m, hacim)
        if not k:
            break
        k = union(k)
        hacim = (hacim - k) + (k - hacim)
    return hacim


def boya(m, ozel, ana="yesil", lekeli=False):
    out, kalan = {}, m
    for renk, hacim in ozel:
        p = kalan ^ hacim
        out[renk] = p
        kalan -= p
    if lekeli:
        for renk, hacim in (("kara", temiz(m, kara)), ("kahve", temiz(m, kahve - kara))):
            p = kalan ^ hacim
            out[renk] = p
            kalan -= p
    out[ana] = kalan
    return out


for ad, renk in kutu_renk.items():
    ana = kutu_ana[ad]
    for r, hacim in (("kara", temiz(ana, kara)), ("kahve", temiz(ana, kahve - kara))):
        p = renk["koyuyesil"] ^ hacim
        q = renk["kamyesil"] ^ hacim
        renk[r] = p + q
        renk["koyuyesil"] -= p
        renk["kamyesil"] -= q


ust_renk = boya(govde, [("cam", union(cam)), ("krem", union(krem)), ("kirmizi", union(kirmizi)), ("koyu", union(koyu) + jd.pin)],
                lekeli=True)
PARCALAR = {
    "alt_govde": (alt, boya(alt, [], lekeli=True)),
    "palet_sol": (birim["palet_sol"], birim_renk["palet_sol"]),
    "palet_sag": (birim["palet_sag"], birim_renk["palet_sag"]),
    "ust_govde": (govde, ust_renk),
    "kutu_sol": (kutular["kutu_sol"], kutu_renk["kutu_sol"]),
    "kutu_sag": (kutular["kutu_sag"], kutu_renk["kutu_sag"]),
    "direk": (direk, boya(direk, [("cam", eo_cam), ("koyu", direk_koyu)])),
    "radar": (radar, boya(radar, [("koyuyesil", boyun + radar_pim)])),
}
TERS_DUR = [[1, 0, 0], [0, -1, 0], [0, 0, -1]]
STL = {"1_alt_govde": (alt, DIK), "2_palet_sol": (birim["palet_sol"], YATIK(1)), "3_palet_sag": (birim["palet_sag"], YATIK(-1)),
       "4_ust_govde": (govde, DIK), "5_kutu_sol": (kutular["kutu_sol"], YATIK(1)), "6_kutu_sag": (kutular["kutu_sag"], YATIK(-1)),
       "7_direk": (direk, DIK), "8_radar": (radar, TERS_DUR)}

# ------------------------------------------------------------ stand
CUKUR, KAL = 1.0, 4.0
levha, kab = stand_levha(-8.0, 106.0, -36.0, 30.0, CUKUR, KAL, "HİSAR A+")
iz = (birim["palet_sol"] ^ box(-10, 120, WIN - 0.5, WOUT + 0.5, -1, CUKUR)).bounding_box()
for s in (1, -1):
    levha -= box(iz[0] - 0.25, iz[3] + 0.25, *sorted((s * (WIN - 0.25), s * (WOUT + 0.25))), 0.0, 5.0)
STL["9_stand"] = (levha + kab, DIK)


M = {"ad": "hisar_a", "parcalar": PARCALAR, "stl": STL, "stand_renk": {"stand": levha, "beyaz": kab}, "stand_alt": CUKUR - KAL - 0.02,
     "merkez": [48, 0, 52],
     "explode": {"alt_govde": [0, 0, 0], "palet_sol": [0, 24, 0], "palet_sag": [0, -24, 0], "ust_govde": [0, 0, 26],
                 "kutu_sol": [0, 34, 34], "kutu_sag": [0, -34, 34], "direk": [-14, 0, 48], "radar": [-14, 0, 70]},
     "shots": [["render_34.png", [350, 230, 175], [46, 0, 53], 82, 0, [1600, 1300], 1, 0],
               ["render_yan.png", [46, 600, 59], [46, 0, 59], 0, 165, [1600, 1300], 0, 0],
               ["render_on.png", [600, 0, 59], [46, 0, 59], 0, 132, [1400, 1400], 0, 0],
               ["render_arka.png", [-600, 0, 59], [46, 0, 59], 0, 132, [1400, 1400], 0, 0],
               ["render_ust.png", [48, 0, 600], [48, 0, 0], 0, 118, [1600, 900], 0, 0],
               ["render_stand.png", [320, -280, 205], [46, -3, 50], 76, 0, [1600, 1300], 1, 1],
               ["render_detay_on.png", [250, 120, 110], [80, 3, 28], 105, 0, [1600, 1100], 1, 0],
               ["render_detay_arka.png", [-235, -165, 165], [16, 0, 70], 72, 0, [1400, 1300], 1, 0]],
     "parcalar_cam": [[420, -410, 360], [40, 0, 82], 55],
     "kesitler": [(["alt_govde", "ust_govde"], box(-20, 140, 0, 60, -5, 80), 0, [0, 0, 0]),
                  (["alt_govde", "palet_sol", "palet_sag", "ust_govde"], box(27, 29, -40, 40, -5, 40), 90, [140, 0, 0]),
                  (["ust_govde", "kutu_sol", "kutu_sag"], box(KX - 0.5, KX + 0.5, -40, 40, 10, 90), 90, [205, 0, 0]),
                  (["ust_govde", "direk", "radar"], box(-8, 24, 0, 30, 20, 130), 0, [235, 0, 0])],
     "montaj_cam": [[132, -700, 62], [132, 0, 62], 310]}

if __name__ == "__main__":
    yaz(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(__file__)), M)
