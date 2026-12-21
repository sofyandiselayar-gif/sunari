"""Ilustrasi lukisan tinta kuas (gaya tinta dari claude-drawing-skill) untuk slide tanpa foto.

Digambar dengan kode, goresan demi goresan, memakai scripts/claude_drawing/inkpaint.py
(kuas berbulu dengan goresan kering, matahari merah bertekstur, kertas berserat).
Acuan gaya dari pemilik akun (2026-12-16): tinta hitam minimalis, satu matahari merah,
burung goresan V, garis pantai mengalir, banyak ruang kosong. Gambar acuan TIDAK disalin.
Motif Selayar: pulau di seberang, nyiur, perahu bercadik.

Setiap fungsi adegan menggambar PNG transparan 2x (tinta saja) ke output/_ilustrasi/
dan mengembalikan tag <img> selebar `tampil_w` px. Latar slide: LATAR + kertas(w, h)
(JPEG kertas 2x buatan Painting.paper()). PNG di-cache; hapus file di output/_ilustrasi untuk menggambar ulang.
"""
import math
import pathlib
import sys

import numpy as np
from PIL import Image

KS = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KS / "scripts" / "claude_drawing"))
from inkpaint import Painting, INK, VERMILION  # noqa: E402
from core import spline, polygon_mask, blur, noise2d  # noqa: E402

CACHE = KS / "output" / "_ilustrasi"
SUPER = 2                                  # digambar 2x, ditampilkan 1x
KERTAS_RGB = (236, 233, 226)
KERTAS_WARNA = "#ECE9E2"
LATAR = f"background:{KERTAS_WARNA}"
VERSI = "v1"                               # ganti untuk memaksa gambar ulang semua


def _rel(p):
    """Jalur relatif dari output/<folder>/carousel.html ke file di output/_ilustrasi."""
    return "../_ilustrasi/" + p.name


# ------------------------------------------------------------------ kertas
def kertas(w=1080, h=1350, seed=5):
    """Latar kertas berserat + tekstur timbul halus, ukuran penuh slide (PNG 2x)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    out = CACHE / f"kertas-{w}x{h}-{VERSI}.jpg"
    if not out.exists():
        W, H = w * SUPER, h * SUPER
        p = Painting(W, H, seed=seed)
        p.paper(fibers=int(2600 * W * H / (1920 * 1080)), tone=np.array(KERTAS_RGB, np.float32) / 255)
        n = noise2d(H, W, 7, 3, seed + 1)                       # tekstur timbul (cahaya kiri atas)
        relief = n - np.roll(np.roll(n, 2, 0), 2, 1)
        p.paper_rgb *= (1 + 0.32 * relief)[..., None]
        Image.fromarray((np.clip(p.paper_rgb, 0, 1) * 255).astype(np.uint8)).save(out, quality=90, subsampling=0)
    return f'<img src="{_rel(out)}" style="position:absolute;left:0;top:0;width:{w}px;height:{h}px" alt="">'


# ------------------------------------------------------------------ kanvas adegan
class Kanvas:
    """Painting dengan koordinat lokal adegan (vw x vh) yang dipetakan ke kanvas 2x."""

    def __init__(self, vw, vh, tampil_w, seed=1):
        self.k = SUPER * tampil_w / vw
        self.p = Painting(int(round(vw * self.k)), int(round(vh * self.k)), seed=seed)
        self.rng = np.random.default_rng(seed)

    def P(self, pts):
        return [(x * self.k, y * self.k) for x, y in pts]

    def gores(self, pts, w, ink=.9, dry=.3, taper=(.15, .3), merah=False, halus=True):
        pts = self.P(pts)
        if halus and len(pts) > 2:
            pts = spline(pts, 16)
        self.p.stroke(pts, w * self.k, ink, dry=dry, taper=taper, jitter=.45, red=merah)

    def isi(self, pts, ink=.92, merah=False, lembut=.6):
        m = polygon_mask(self.p.H, self.p.W, self.P(pts), ss=2)
        if lembut:
            m = blur(m, lembut * self.k)
        tekstur = .9 + .1 * self.p.noise2d(9, 3, int(self.rng.integers(1 << 20)))
        self.p.over(self.p.R if merah else self.p.D, m * ink * tekstur)

    def lingkaran(self, cx, cy, r, ink=.92):
        self.isi([(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 48)], ink)

    def ibu_jari(self, x0, y0, x1, y1, lebar):
        """Ibu jari siluet: kapsul dari ujung (x0,y0) ke pangkal (x1,y1), ujung membulat, ada garis kuku."""
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
        r = lebar / 2
        pts = [(x0 - nx * r * math.cos(a) - ux * r * math.sin(a), y0 - ny * r * math.cos(a) - uy * r * math.sin(a)) for a in np.linspace(0, math.pi, 20)]
        pts += [(x1 + nx * r * 1.15, y1 + ny * r * 1.15), (x1 - nx * r * 1.15, y1 - ny * r * 1.15)]
        self.isi(pts, .95)
        kx, ky = x0 + ux * r * 1.1, y0 + uy * r * 1.1
        m = polygon_mask(self.p.H, self.p.W, self.P([(kx + nx * r * .55 + ux * t, ky + ny * r * .55 + uy * t) for t in (0, 3)] +
                                                     [(kx - nx * r * .55 + ux * t, ky - ny * r * .55 + uy * t) for t in (3, 0)]), ss=2)
        self.p.D *= 1 - blur(m, .5 * self.k) * .85

    # ---- motif
    def matahari(self, cx, cy, r, tenggelam_di=None, pantul=True):
        p = self.p
        k = self.k
        before = p.R.copy()
        p.sun(cx * k, cy * k, r * k)
        if tenggelam_di is not None:                          # potong di cakrawala
            cut = np.clip((tenggelam_di * k - p.YY) / 2.0, 0, 1)
            p.R[:] = before + (p.R - before) * cut
        if pantul:
            y0 = (tenggelam_di if tenggelam_di is not None else cy + r) + 12
            for j, lw in enumerate([1.45, 1.0, .5]):
                hw = r * lw / 2
                self.gores([(cx - hw, y0 + j * 12), (cx + hw, y0 + j * 12)], 4.2, .85, .15, (.1, .1), merah=True, halus=False)

    def burung(self, x, y, s=1.0):
        self.gores([(x - 16 * s, y - 5 * s), (x - 8 * s, y - 3 * s), (x, y + 3 * s)], 4.2 * s, .9, .15, (.05, .1))
        self.gores([(x, y + 3 * s), (x + 7 * s, y - 4 * s), (x + 17 * s, y - 8 * s)], 4.2 * s, .9, .15, (.1, .05))

    def cakrawala(self, x0, x1, y, w=5.5):
        self.gores([(x0, y), ((x0 + x1) / 2, y + 2), (x1, y)], w, .9, .35, (.04, .12))

    def pulau(self, x0, x1, y, puncak, seed=2):
        """Pulau di seberang: garis kontur tegas + sapuan tinta tipis di bawahnya."""
        r = np.random.default_rng(seed)
        pts = [(x0, y)]
        for px, ph in puncak:
            pts += [(px - r.uniform(22, 36), y - ph * .45), (px, y - ph), (px + r.uniform(24, 40), y - ph * .5)]
        pts.append((x1, y))
        line = spline(pts, 16)
        self.isi([tuple(q) for q in line] + [(x1, y + 2), (x0, y + 2)], ink=.1, lembut=1.2)
        self.gores(pts, 7, .92, .3, (.05, .12))

    def air(self, x, y, lebar, w=5):
        self.gores([(x, y), (x + lebar / 2, y + 1), (x + lebar, y)], w, .85, .35, (.2, .3))

    def pantai(self, x0, x1, y, ujung="kanan"):
        if ujung == "kanan":
            pts = [(x0, y), ((x0 + x1) * .55, y + 2), (x1 - 40, y), (x1, y - 24), (x1 + 30, y - 30)]
        else:
            pts = [(x1, y), ((x0 + x1) * .45, y + 2), (x0 + 40, y), (x0, y - 24), (x0 - 30, y - 30)]
        self.gores(pts, 7.5, .92, .4, (.05, .25))

    def nyiur(self, x, y, tinggi=180, condong=40, s=1.0):
        tx, ty = x + condong, y - tinggi
        self.isi([(x - 48 * s, y + 2), (x - 20 * s, y - 9 * s), (x + 20 * s, y - 10 * s), (x + 54 * s, y + 2)], .9)
        self.gores([(x, y), (x + condong * .25, y - tinggi * .45), (x + condong * .7, y - tinggi * .85), (tx, ty)],
                   12 * s, .95, .2, (.02, .15))
        for ang, pj in [(-172, 92), (-142, 104), (-106, 74), (-62, 98), (-26, 108), (8, 94), (148, 72), (36, 74)]:
            a = math.radians(ang)
            ex, ey = tx + math.cos(a) * pj * s, ty + math.sin(a) * pj * s + 30 * s
            mx, my = tx + math.cos(a) * pj * .5 * s, ty + math.sin(a) * pj * .5 * s - 18 * s
            self.gores([(tx, ty), (mx, my), (ex, ey)], 7.5 * s, .95, .25, (.05, .6))
            for i in range(1, 8):
                t = i / 8
                px = (1 - t) ** 2 * tx + 2 * (1 - t) * t * mx + t * t * ex
                py = (1 - t) ** 2 * ty + 2 * (1 - t) * t * my + t * t * ey
                dl = (24 - i * 2) * s
                sd = 1 if math.cos(a) >= 0 else -1
                self.gores([(px, py), (px + sd * dl * .35, py + dl * .6), (px + sd * dl * .5, py + dl)], 3.4 * s, .9, .3, (.05, .6))

    def perahu(self, x, y, s=1.0):
        self.gores([(x - 56 * s, y - 12 * s), (x - 24 * s, y + 4 * s), (x + 30 * s, y + 4 * s), (x + 58 * s, y - 16 * s)], 9 * s, .95, .2, (.1, .2))
        self.gores([(x - 64 * s, y + 10 * s), (x, y + 12 * s), (x + 64 * s, y + 8 * s)], 3.2 * s, .85, .3, (.05, .05))
        for a in (-28, 26):
            self.gores([(x + a * s, y - 2 * s), (x + (a - 5) * s, y + 10 * s)], 2.8 * s, .85, .2, (.1, .1), halus=False)
        fx, fy = x - 18 * s, y - 6 * s                       # nelayan bercaping
        self.gores([(fx - 4 * s, fy), (fx - 1 * s, fy - 14 * s), (fx + 2 * s, fy - 24 * s)], 8 * s, .95, .15, (.1, .3))
        self.gores([(fx - 13 * s, fy - 26 * s), (fx + 2 * s, fy - 37 * s), (fx + 16 * s, fy - 25 * s)], 4.2 * s, .95, .1, (.1, .1))
        self.gores([(fx + 4 * s, fy - 16 * s), (fx + 30 * s, fy + 2 * s), (fx + 50 * s, fy + 26 * s)], 2.4 * s, .9, .2, (.05, .3))
        for j, lw in enumerate([70, 36]):
            self.gores([(x - lw * s / 2, y + (24 + j * 10) * s), (x + lw * s / 2, y + (24 + j * 10) * s)], 3.2 * s, .8, .4, (.2, .2), halus=False)

    # ---- orang & barang (tampak samping, menghadap kanan; satuan lokal, skala s)
    def _o(self, ox, oy, s):
        return lambda pts: [(ox + x * s, oy + y * s) for x, y in pts]

    def orang_duduk_pasir(self, x, y, s=1.0, cangkir=True):
        T = self._o(x - 30 * s, y - 64 * s, s)
        self.lingkaran(*T([(28, 7)])[0], 8.6 * s)
        self.gores(T([(27, 17), (19, 30), (16, 46), (19, 62)]), 19 * s, .97, .1, (.15, .05))     # punggung
        self.gores(T([(20, 60), (36, 47), (50, 36)]), 13 * s, .97, .1, (.05, .2))                 # paha
        self.gores(T([(50, 36), (55, 48), (59, 61)]), 10 * s, .97, .1, (.1, .1))                  # betis
        self.gores(T([(56, 62), (66, 63)]), 6 * s, .95, .1, (.1, .2), halus=False)                # kaki
        self.gores(T([(30, 23), (40, 32), (50, 27)]), 6.5 * s, .97, .1, (.05, .1))                # lengan
        if cangkir:
            self.isi(T([(47, 18), (58, 18), (56, 30), (49, 30)]), .95)
            self.gores(T([(51, 14), (49, 8), (52, 2)]), 2 * s, .7, .3, (.2, .3))
            self.gores(T([(56, 14), (54, 8), (57, 2)]), 2 * s, .7, .3, (.2, .3))

    def orang_di_koper(self, x, y, s=1.0):
        T = self._o(x - 37 * s, y - 101 * s, s)
        self.isi(T([(2, 62), (72, 62), (74, 64), (74, 94), (72, 96), (2, 96), (0, 94), (0, 64)]), .95)
        self.p.D *= 1 - blur(polygon_mask(self.p.H, self.p.W, self.P(T([(6, 70), (68, 70), (68, 72.4), (6, 72.4)])), ss=2), .4 * self.k) * .8
        self.gores(T([(76, 70), (82, 70), (82, 86), (76, 86)]), 3 * s, .95, .1, (.05, .05), halus=False)
        for wx in (10, 64):
            self.lingkaran(*T([(wx, 99)])[0], 3.6 * s)
        self.lingkaran(*T([(33, 10)])[0], 8.6 * s)
        self.gores(T([(29, 19), (23, 32), (20, 46), (22, 62)]), 19 * s, .97, .1, (.15, .05))     # punggung
        self.gores(T([(22, 60), (40, 59), (55, 58)]), 13 * s, .97, .1, (.05, .1))                 # paha
        self.gores(T([(55, 58), (57, 76), (58, 93)]), 10 * s, .97, .1, (.05, .05))                # betis
        self.gores(T([(56, 95), (68, 96)]), 6 * s, .95, .1, (.1, .2), halus=False)
        self.gores(T([(30, 25), (43, 38), (54, 50)]), 6.5 * s, .97, .1, (.05, .05))               # lengan atas
        self.gores(T([(54, 50), (48, 32), (40, 17)]), 6 * s, .97, .1, (.05, .2))                  # lengan ke dagu

    def orang_memotret(self, x, y, s=1.0):
        T = self._o(x - 26 * s, y - 103 * s, s)
        self.lingkaran(*T([(27, 8)])[0], 8.4 * s)
        self.gores(T([(26, 18), (24, 34), (25, 58)]), 19 * s, .97, .1, (.12, .05))              # badan
        self.gores(T([(21, 56), (21, 80), (20, 102)]), 9 * s, .97, .1, (.05, .05))
        self.gores(T([(31, 56), (33, 80), (35, 102)]), 9 * s, .97, .1, (.05, .05))
        self.gores(T([(29, 25), (44, 18), (59, 8)]), 6.5 * s, .97, .1, (.05, .1))               # lengan terangkat
        c, sn = math.cos(math.radians(-18)), math.sin(math.radians(-18))

        def R(pts):
            return T([(64 + (px - 64) * c - (py - 4) * sn, 4 + (px - 64) * sn + (py - 4) * c) for px, py in pts])
        self.isi(R([(58, -9), (70, -9), (70, 12), (58, 12)]), .96)
        p = self.p
        m = blur(polygon_mask(p.H, p.W, self.P(R([(59.6, -7.2), (68.4, -7.2), (68.4, 10.2), (59.6, 10.2)])), ss=2), .4 * self.k)
        p.D *= 1 - m * .88                                                                      # layar pucat
        (cx, cy), = R([(64, 1.5)])
        m2 = blur(polygon_mask(p.H, p.W, self.P([(cx + 2.6 * s * math.cos(a), cy + 2.6 * s * math.sin(a))
                                                     for a in np.linspace(0, 6.28, 24)]), ss=2), .6 * self.k)
        p.D *= 1 - m2

    def koper_berdiri(self, x, y, s=1.0):
        T = self._o(x - 23 * s, y - 110 * s, s)
        self.isi(T([(3, 34), (43, 34), (46, 38), (46, 100), (43, 104), (3, 104), (0, 100), (0, 38)]), .95)
        for gx in (14, 32):
            self.gores(T([(gx, 34), (gx, 6)]), 3.2 * s, .95, .1, (.02, .02), halus=False)
        self.gores(T([(10, 5), (36, 5)]), 5.5 * s, .97, .1, (.1, .1), halus=False)
        for wx in (8, 38):
            self.lingkaran(*T([(wx, 107)])[0], 3.6 * s)
        self.gores(T([(46, 44), (54, 52), (52, 62)]), 2.2 * s, .9, .2, (.1, .1))
        self.isi(T([(48, 62), (58, 60), (61, 74), (51, 76)]), .95)

    def png(self, nama):
        CACHE.mkdir(parents=True, exist_ok=True)
        p = self.p
        D, R = np.clip(p.D, 0, 1), np.clip(p.R, 0, 1)
        a = 1 - (1 - D) * (1 - R)
        rgb = (D[..., None] * INK + (R * (1 - D))[..., None] * VERMILION) / np.maximum(a, 1e-4)[..., None]
        rgba = np.dstack([np.clip(rgb, 0, 1), a])
        out = CACHE / nama
        Image.fromarray((rgba * 255).astype(np.uint8), "RGBA").save(out, optimize=True)
        return out


def _gambar(nama, vw, vh, tampil_w, lukis, seed):
    out = CACHE / f"{nama}-{tampil_w}-{VERSI}.png"
    if not out.exists():
        kv = Kanvas(vw, vh, tampil_w, seed)
        lukis(kv)
        kv.png(out.name)
    th = round(vh * tampil_w / vw)
    return f'<img src="{_rel(out)}" style="display:block;width:{tampil_w}px;height:{th}px" alt="">'


# ------------------------------------------------------------------ adegan
def menunggu_checkin(tampil_w=952):
    """Hari pertama: duduk di atas koper menunggu check-in; matahari masih tinggi, nyiur, pulau di seberang."""
    def lukis(k):
        hz = 250
        k.matahari(250, 92, 40, pantul=False)
        k.burung(395, 82, 1.0); k.burung(440, 60, .8); k.burung(470, 94, .7)
        k.pulau(120, 440, hz, [(200, 34), (300, 52), (380, 26)], 2)
        k.cakrawala(40, 700, hz + 2)
        k.air(120, hz + 50, 120); k.air(280, hz + 90, 90)
        k.nyiur(640, 430, 220, -48, 1.0)
        k.pantai(60, 700, 432, "kiri")
        k.orang_di_koper(490, 430, 1.55)
    return _gambar("menunggu-checkin", 760, 470, tampil_w, lukis, 11)


def senja_terlewat(w=952, h=430, tampil_w=None):
    """5 Kesalahan: matahari sudah setengah tenggelam, koper masih berdiri sendirian di pantai."""
    def lukis(k):
        hz = 220
        k.matahari(420, hz - 6, 56, tenggelam_di=hz)
        k.burung(540, 104, 1.1); k.burung(585, 80, .85); k.burung(618, 116, .7); k.burung(300, 96, .7)
        k.pulau(520, 800, hz, [(610, 46), (700, 70), (760, 30)], 3)
        k.cakrawala(130, 820, hz)
        k.air(200, hz + 58, 150); k.air(420, hz + 82, 100)
        k.nyiur(120, 392, 200, 34, 1.0)
        k.gores([(70, 394), (300, 397), (620, 392), (860, 394), (900, 368), (930, 360)], 7.5, .92, .4, (.05, .25))
        k.koper_berdiri(640, 386, 1.3)
    return _gambar("senja-terlewat", w, h, tampil_w or w, lukis, 12)


def tenang_di_pantai(w=952, h=400, tampil_w=None):
    """5 Kesalahan ringkasan: duduk di pasir memegang cangkir, perahu bercadik, matahari di atas laut."""
    def lukis(k):
        hz = 200
        k.matahari(380, hz - 60, 46)
        k.burung(520, 70, 1.0); k.burung(565, 50, .8); k.burung(600, 82, .65)
        k.pulau(80, 300, hz, [(150, 40), (230, 58)], 5)
        k.cakrawala(60, 900, hz)
        k.perahu(220, hz + 76, .95)
        k.air(460, hz + 70, 90); k.air(320, hz + 120, 70)
        k.gores([(40, 352), (380, 356), (640, 352), (700, 334), (726, 326)], 7.5, .92, .4, (.05, .25))
        k.orang_duduk_pasir(680, 352, 2.0)
        k.nyiur(860, 356, 230, -44, .95)
    return _gambar("tenang-di-pantai", w, h, tampil_w or w, lukis, 13)


def memotret_senja(tampil_w=952):
    """Foto HP: berdiri mengangkat HP ke arah matahari; di layar HP senjanya pucat."""
    def lukis(k):
        hz = 230
        k.matahari(230, hz - 54, 48)
        k.burung(330, 120, 1.0); k.burung(372, 96, .8); k.burung(150, 136, .7)
        k.pulau(60, 300, hz, [(120, 36), (200, 22)], 7)
        k.cakrawala(40, 720, hz)
        k.air(150, hz + 80, 110); k.air(300, hz + 130, 70)
        k.gores([(40, 438), (380, 442), (610, 438), (660, 414), (690, 408)], 7.5, .92, .4, (.05, .25))
        k.orang_memotret(520, 438, 1.75)
        k.gores([(600, 150), (618, 132), (634, 140), (628, 158), (616, 168), (617, 180)], 4, .9, .2, (.1, .2))
        k.lingkaran(617, 194, 4.2)
    return _gambar("memotret-senja", 760, 470, tampil_w, lukis, 14)


def layar_hp_eksposur(tampil_w=600):
    """Trik eksposur: HP digambar dengan kuas; kotak fokus di matahari, ikon matahari (eksposur) digeser ke bawah."""
    def lukis(k):
        x, y, pw, ph, sd = 150, 30, 300, 600, 36
        bingkai = []
        for (ccx, ccy, a0) in [(x + pw - sd, y + sd, -90), (x + pw - sd, y + ph - sd, 0), (x + sd, y + ph - sd, 90), (x + sd, y + sd, 180)]:
            bingkai += [(ccx + sd * math.cos(math.radians(a)), ccy + sd * math.sin(math.radians(a))) for a in np.linspace(a0, a0 + 90, 7)]
        bingkai.append(bingkai[0])
        k.gores(bingkai, 9, .95, .3, (.02, .02), halus=False)
        k.gores([(x + pw / 2 - 28, y + 22), (x + pw / 2 + 28, y + 22)], 4.5, .9, .2, (.2, .2), halus=False)
        hz = y + 330
        fx, fy = x + 120, hz - 60
        k.matahari(fx, fy, 42)
        k.cakrawala(x + 22, x + pw - 22, hz, 5)
        k.air(x + 50, hz + 70, 90); k.air(x + 160, hz + 100, 60)
        k.burung(x + 196, y + 150, 1.1); k.burung(x + 236, y + 124, .85); k.burung(x + 120, y + 118, .7)
        for p in [[(fx - 50, fy - 26), (fx - 50, fy - 50), (fx - 26, fy - 50)], [(fx + 26, fy - 50), (fx + 50, fy - 50), (fx + 50, fy - 26)],
                  [(fx + 50, fy + 26), (fx + 50, fy + 50), (fx + 26, fy + 50)], [(fx - 26, fy + 50), (fx - 50, fy + 50), (fx - 50, fy + 26)]]:
            k.gores(p, 6, .95, .1, (.05, .05), halus=False)
        sx = fx + 78
        k.gores([(sx, fy - 66), (sx, fy + 70)], 3.6, .85, .3, (.1, .1), halus=False)
        cy = fy + 26
        k.gores([(sx + 12 * math.cos(a), cy + 12 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 26)], 4.5, .95, .05, (.01, .01))
        for a in [i * math.pi / 4 for i in range(8)]:
            k.gores([(sx + 18 * math.cos(a), cy + 18 * math.sin(a)), (sx + 25 * math.cos(a), cy + 25 * math.sin(a))], 3.6, .95, .05, (.1, .1), halus=False)
        k.gores([(x + pw + 36, fy - 70), (x + pw + 66, fy - 10), (x + pw + 60, fy + 50), (x + pw + 38, fy + 92)], 8, .95, .3, (.1, .05))
        k.gores([(x + pw + 22, fy + 66), (x + pw + 37, fy + 96), (x + pw + 62, fy + 80)], 7, .95, .2, (.1, .2))
    return _gambar("layar-hp-eksposur", 600, 700, tampil_w, lukis, 15)


# ------------------------------------------------------------------ peta spot foto senja (IDE-027)
def _tajuk(k, cx, cy, rx, ry, ink=.92, seed=0):
    """Tajuk pohon gaya tinta: baris-baris sapuan kuas mendatar (goresan kering), rapat di tengah."""
    r = np.random.default_rng(seed)
    baris = max(3, int(ry * 2 / 13))
    for i in range(baris):
        t = (i + .5) / baris * 2 - 1                       # -1..1 dari atas ke bawah
        half = rx * math.sqrt(max(0, 1 - t * t)) * r.uniform(.85, 1.05)
        y = cy + t * ry
        if half < 8:
            continue
        x0, x1 = cx - half + r.uniform(-6, 6), cx + half + r.uniform(-6, 6)
        k.gores([(x0, y + r.uniform(-2, 2)), ((x0 + x1) / 2, y + r.uniform(-3, 3)), (x1, y + r.uniform(-2, 2))],
                r.uniform(13, 17), ink, .42, (.12, .3))


# titik penanda (koordinat viewBox 960x560) untuk angka 1–6 di atas tiap objek
PETA_TITIK = [(95, 196), (265, 212), (430, 196), (600, 256), (775, 176), (880, 252)]
PETA_VB = (960, 560)


def peta_spot(tampil_w=1000):
    """Denah skematis (BUKAN skala) tepi pantai SunaRi dengan 6 titik foto senja, urut jam:
    1 pohon & kayak di pasir · 2 ayunan raksasa · 3 bawah ketapang · 4 meja bertirai · 5 nyiur · 6 gazebo berlampu."""
    def lukis(k):
        hz, dasar = 190, 450
        k.matahari(520, hz - 4, 38, tenggelam_di=hz)
        k.burung(640, 92, 1.0); k.burung(680, 70, .8); k.burung(705, 102, .65)
        k.cakrawala(20, 940, hz)
        k.air(140, hz + 34, 100); k.air(560, hz + 40, 70)
        k.gores([(20, dasar + 2), (480, dasar + 6), (940, dasar + 2)], 7.5, .92, .4, (.04, .1))    # pasir
        # 1 pohon & kayak di pasir
        k.gores([(95, dasar), (98, 390), (92, 330), (96, 285)], 11, .95, .2, (.02, .15))
        _tajuk(k, 94, 258, 70, 54, seed=1)
        for dx, dy in ((0, 0), (40, -2)):
            k.gores([(126 + dx, dasar - 6 + dy), (150 + dx, dasar - 12 + dy), (186 + dx, dasar - 13 + dy), (206 + dx, dasar - 7 + dy)], 9, .95, .2, (.25, .25))
        # 2 ayunan raksasa
        k.gores([(222, dasar), (224, 252)], 8, .95, .15, (.02, .02), halus=False)
        k.gores([(308, dasar), (306, 252)], 8, .95, .15, (.02, .02), halus=False)
        k.gores([(210, 252), (320, 250)], 9, .97, .1, (.03, .03), halus=False)
        k.gores([(248, 254), (243, 372)], 2.8, .9, .1, (.05, .05), halus=False)
        k.gores([(284, 254), (281, 372)], 2.8, .9, .1, (.05, .05), halus=False)
        k.gores([(234, 374), (292, 374)], 6, .97, .1, (.05, .05), halus=False)
        k.lingkaran(262, 330, 8.5)
        k.gores([(262, 340), (261, 356), (264, 370)], 13, .97, .1, (.1, .05))
        k.gores([(266, 368), (282, 382), (288, 398)], 6, .97, .1, (.05, .2))
        # 3 bawah ketapang (tajuk bertingkat)
        k.gores([(430, dasar), (428, 380), (436, 320), (432, 276)], 12, .95, .2, (.02, .15))
        k.gores([(432, 330), (470, 300)], 5, .95, .2, (.05, .3)); k.gores([(430, 318), (392, 292)], 5, .95, .2, (.05, .3))
        _tajuk(k, 430, 294, 94, 16, seed=3); _tajuk(k, 434, 262, 70, 14, seed=4); _tajuk(k, 430, 234, 44, 12, seed=5)
        # 4 meja bertirai
        for px in (548, 652):
            k.gores([(px, dasar), (px, 292)], 6.5, .95, .15, (.02, .02), halus=False)
        k.gores([(536, 292), (664, 290)], 8, .97, .1, (.03, .03), halus=False)
        k.isi([(548, 294), (580, 294), (566, 340), (556, 392), (548, 400)], .85)                  # tirai kiri
        k.isi([(652, 294), (620, 294), (634, 340), (644, 392), (652, 400)], .85)                  # tirai kanan
        k.gores([(572, 404), (628, 404)], 6, .97, .1, (.03, .03), halus=False)
        k.gores([(600, 406), (600, dasar)], 4, .95, .1, (.03, .03), halus=False)
        for cx, sd in ((566, -1), (634, 1)):
            k.gores([(cx, dasar), (cx, 416), (cx + 14 * sd, 416)], 4, .95, .1, (.03, .03), halus=False)
            k.gores([(cx, 416), (cx - 4 * sd, 386)], 4, .95, .1, (.03, .03), halus=False)
        # 5 nyiur
        k.nyiur(770, dasar, 236, -24, .85)
        # 6 gazebo berlampu
        k.gores([(838, dasar), (838, 334)], 6.5, .95, .15, (.02, .02), halus=False)
        k.gores([(924, dasar), (924, 334)], 6.5, .95, .15, (.02, .02), halus=False)
        k.isi([(818, 338), (881, 290), (944, 338), (940, 344), (822, 344)], .95)
        k.gores([(838, 352), (860, 366), (881, 370), (902, 366), (924, 352)], 2.2, .85, .1, (.05, .05))
        for lx, ly in ((849, 360), (866, 368), (881, 371), (896, 368), (913, 360)):
            k.isi([(lx + 4.2 * math.cos(a), ly + 4 + 4.2 * math.sin(a)) for a in np.linspace(0, 6.28, 16)], .95, merah=True)
    return _gambar("peta-spot", *PETA_VB, tampil_w, lukis, 27)


# ------------------------------------------------------------------ jalan batu taman (carousel bersambung)
JALAN_TINGGI = 300


def _jalan_y(x):
    """Garis tengah jalan batu (koordinat global, satuan px slide)."""
    return 150 + 38 * math.sin(2 * math.pi * x / 1700 + .6)


def _jalan_isi(n, seed=41):
    """Tata letak global (deterministik): batu pijakan + tanaman tepi jalan untuk n slide 1080 px."""
    r = np.random.default_rng(seed)
    batu, tanam = [], []
    x = 150.0
    while x < n * 1080 - 240:
        rx = r.uniform(32, 40)
        tepi = round(x / 1080) * 1080                      # jangan memotong tepi slide: geser ke kanan tepi
        if abs(x - tepi) < rx + 10:
            x = tepi + rx + 10
        batu.append((x, _jalan_y(x) + r.uniform(-5, 5), rx, r.uniform(13, 17), r.uniform(-.12, .12)))
        x += r.uniform(84, 100)
    x, sisi = 300.0, 1
    while x < n * 1080 - 200:
        jenis = ("bougenvil", "kamboja", "rumput", "bougenvil", "kamboja")[int(r.integers(5))]
        tanam.append((x, _jalan_y(x) + sisi * r.uniform(58, 70), jenis, int(r.integers(1 << 20))))
        x += r.uniform(190, 250); sisi = -sisi
    return batu, tanam


def _kamboja(k, x, y, s, rr):
    for j in range(5):
        a = rr.uniform(0, .3) + j * 2 * math.pi / 5
        ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
        L, W = 17 * s, 6.5 * s
        k.gores([(x + ux * 3 * s, y + uy * 3 * s), (x + ux * L * .55 + nx * W, y + uy * L * .55 + ny * W),
                 (x + ux * L, y + uy * L), (x + ux * L * .6 - nx * W * .6, y + uy * L * .6 - ny * W * .6)],
                2.6 * s, .88, .2, (.1, .3))
    k.lingkaran(x, y, 3.2 * s)


def _bougenvil(k, x, y, rr):
    for _ in range(3):
        a = rr.uniform(0, 2 * math.pi); L = rr.uniform(30, 42)
        k.gores([(x, y), (x + math.cos(a) * L * .55, y + math.sin(a) * L * .45 - 5), (x + math.cos(a) * L, y + math.sin(a) * L * .6)],
                rr.uniform(3.0, 3.8), .88, .35, (.1, .7))
    for _ in range(int(rr.integers(16, 24))):
        a, d = rr.uniform(0, 2 * math.pi), abs(rr.normal(0, 16))
        cx, cy, rad = x + math.cos(a) * d, y + math.sin(a) * d * .7 - 4, rr.uniform(4.5, 7.5)
        k.isi([(cx + rad * math.cos(t) * rr.uniform(.85, 1.1), cy + rad * .8 * math.sin(t)) for t in np.linspace(0, 6.28, 14)],
              rr.uniform(.7, .95), merah=True, lembut=.25)


def _rumput(k, x, y, rr):
    for j in range(int(rr.integers(4, 7))):
        a = math.radians(-90 + rr.uniform(-40, 40)); L = rr.uniform(22, 40)
        bx = x + j * 4 - 10
        k.gores([(bx, y), (bx + math.cos(a) * L * .5, y + math.sin(a) * L * .55), (bx + math.cos(a) * L * 1.1, y + math.sin(a) * L)],
                1.9, .85, .3, (.05, .8))


def jalan_taman(i, n=8, tanam_atas=True):
    """Segmen ke-i (0..n-1) jalan batu tinta yang bersambung melintasi n slide 1080 px.
    Batu & tanaman tidak pernah memotong tepi slide, jadi sambungan antarslide tetap rapi.
    tanam_atas=False: tanpa tanaman di sisi atas jalan (memberi ruang teks di atas pita)."""
    batu, tanam = _jalan_isi(n)
    x0 = i * 1080

    def lukis(k):
        for bx, by, rx, ry, rot in batu:
            if not (x0 + rx + 6 < bx < x0 + 1080 - rx - 6):
                continue
            lx = bx - x0
            ang = math.atan2(_jalan_y(bx + 5) - _jalan_y(bx - 5), 10) + rot
            ca, sa = math.cos(ang), math.sin(ang)
            el = [(lx + rx * math.cos(t) * ca - ry * math.sin(t) * sa, by + rx * math.cos(t) * sa + ry * math.sin(t) * ca)
                  for t in np.linspace(0, 6.28, 30)]
            k.isi(el, .13, lembut=1.2)
            t0 = k.rng.uniform(0, 6.28)
            arc = [(lx + rx * math.cos(t) * ca - ry * math.sin(t) * sa, by + rx * math.cos(t) * sa + ry * math.sin(t) * ca)
                   for t in np.linspace(t0, t0 + 5.0, 18)]
            k.gores(arc, 3.0, .86, .32, (.15, .4))
        for tx, ty, jenis, sd in tanam:
            if not (x0 + 50 < tx < x0 + 1030) or (not tanam_atas and ty < _jalan_y(tx)):
                continue
            rr = np.random.default_rng(sd)
            lx = tx - x0
            if jenis == "bougenvil":
                _bougenvil(k, lx, ty, rr)
            elif jenis == "kamboja":
                _kamboja(k, lx, ty, 1.0, rr)
                _kamboja(k, lx + rr.uniform(26, 34), ty + rr.uniform(-12, 10), .8, rr)
            else:
                _rumput(k, lx, ty, rr)
    return _gambar(f"jalan-taman-{n}-{i}" + ("" if tanam_atas else "-b"), 1080, JALAN_TINGGI, 1080, lukis, 100 + i)
