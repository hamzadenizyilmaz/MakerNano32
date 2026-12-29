"""2B sonlu fark alan cozucu - kenar kuplajli mikroserit / topraklanmis es duzlemli (GCPW).

Yalniz numpy. Birimler mm / ohm. Yontem: sonlu hacim Laplace, kademeli ag, blok-ucgen dogrudan cozum,
kapasite alan enerjisinden, Z = 1/(c*sqrt(C*C0)). Diferansiyel: x=0'da elektrik duvari (tek mod), Zdiff = 2*Zodd.
Iletken kesiti dikdortgen, kayipsiz; lehim maskesi JLCPCB'nin yayimladigi C1/C2/C3/Er degerleriyle.

  python usb_z.py validate | converge | sweep 0.10|0.12|0.21 | corners
"""
import sys
import time
import numpy as np

C_LIGHT = 299792458.0
EPS0 = 8.8541878128e-12
MIL = 0.0254
# JLCPCB impedance sayfasi: C1 (altlik ustu) 1.2 mil, C2 (iz ustu) 0.6 mil, C3 (izler arasi) 1.2 mil, Er 3.8
MASK = dict(c1=1.2 * MIL, c2=0.6 * MIL, er=3.8)
T_CU = 0.035


def graded(breaks, fine, ratio=1.3, coarse=0.25):
    """Her kirilma noktasinda 'fine' adimla baslayip aralik ortasina dogru buyuyen ag."""
    pts = [breaks[0]]
    for a, b in zip(breaks[:-1], breaks[1:]):
        length = b - a
        half, step, acc = [], fine, 0.0
        while acc < length / 2:
            half.append(step)
            acc += step
            step = min(step * ratio, coarse)
        half = np.array(half) * (length / 2) / acc
        pts.extend(a + np.cumsum(np.concatenate([half, half[::-1]])))
        pts[-1] = b
    return np.array(pts)


def solve_cap(x, y, eps, fixed, value):
    """Birim uzunluk kapasitesi (F/m); eps hucre basina, V=1 iletken / 0 toprak. Dis sinirlar Neumann."""
    dx, dy = np.diff(x), np.diff(y)
    nx, ny = len(x), len(y)
    # kenar iletkenlikleri
    ex = np.zeros((nx - 1, ny))              # x yonlu kenarlar
    ex[:, :-1] += eps * dy[None, :] / 2
    ex[:, 1:] += eps * dy[None, :] / 2
    gx = ex / dx[:, None]
    ey = np.zeros((nx, ny - 1))              # y yonlu kenarlar
    ey[:-1, :] += eps * dx[:, None] / 2
    ey[1:, :] += eps * dx[:, None] / 2
    gy = ey / dy[None, :]

    phi = np.where(fixed, value, 0.0)
    free = ~fixed
    diag = np.zeros((nx, ny))
    rhs = np.zeros((nx, ny))
    diag[:-1] += gx
    diag[1:] += gx
    diag[:, :-1] += gy
    diag[:, 1:] += gy
    rhs[:-1] += gx * phi[1:]
    rhs[1:] += gx * phi[:-1]
    rhs[:, :-1] += gy * phi[:, 1:]
    rhs[:, 1:] += gy * phi[:, :-1]
    diag = np.where(fixed, 1.0, diag)
    rhs = np.where(fixed, phi, rhs)
    cx = np.where(free[:-1] & free[1:], gx, 0.0)
    cy = np.where(free[:, :-1] & free[:, 1:], gy, 0.0)

    idx = np.arange(ny)
    invs, zs = [], []
    prev_inv = prev_z = None
    for i in range(nx):                      # blok Thomas
        a = np.zeros((ny, ny))
        a[idx, idx] = diag[i]
        a[idx[:-1], idx[1:]] = -cy[i]
        a[idx[1:], idx[:-1]] = -cy[i]
        b = rhs[i].copy()
        if i:
            c = cx[i - 1]
            a -= c[:, None] * prev_inv * c[None, :]
            b += c * prev_z
        prev_inv = np.linalg.inv(a)
        prev_z = prev_inv @ b
        invs.append(prev_inv)
        zs.append(prev_z)
    phi[-1] = zs[-1]
    for i in range(nx - 2, -1, -1):
        phi[i] = zs[i] + invs[i] @ (cx[i] * phi[i + 1])
    energy2 = (gx * (phi[1:] - phi[:-1]) ** 2).sum() + (gy * (phi[:, 1:] - phi[:, :-1]) ** 2).sum()
    return EPS0 * energy2                    # C*V^2, V=1


def z_line(w, h, er, s=None, g=None, t=T_CU, mask=True, fine=0.002, lid=None):
    """s=None: tek uclu iz (simetri, yarim model). s: cift ici bosluk -> Zdiff. g: yan toprak boslugu.
    lid: ust toprak duzlemi yuksekligi (dogrulama icin serit hat)."""
    x0 = 0.0 if s is None else s / 2
    x1 = x0 + (w / 2 if s is None else w)
    far = x1 + max(12 * h, 2.0)
    top = lid if lid else h + t + max(15 * h, 2.5)
    xb = {0.0, x0, x1, far}
    if g is not None:
        xb |= {x1 + g}
    yb = {0.0, h, h + t, top}
    if mask:
        yb |= {h + MASK['c1'], h + t + MASK['c2']}
        side = MASK['c2']
        xb |= {x1 + side}
        if s is not None and x0 - side > 0:
            xb |= {x0 - side}
        if g is not None and g > 2 * side:
            xb |= {x1 + g - side}
    x = graded(sorted(xb), fine)
    y = graded(sorted(yb), fine)
    xc, yc = (x[1:] + x[:-1]) / 2, (y[1:] + y[:-1]) / 2
    eps = np.ones((len(xc), len(yc)))
    eps[:, yc < h] = er
    if lid:
        eps[:] = er
    if mask:
        m, side = MASK['er'], MASK['c2']
        eps[:, (yc > h) & (yc < h + MASK['c1'])] = m
        near = (xc > x0 - side) & (xc < x1 + side)
        if g is not None:
            near |= xc > x1 + g - side
        eps[np.ix_(near, (yc > h) & (yc < h + t + MASK['c2']))] = m
    X, Y = np.meshgrid(x, y, indexing='ij')
    tol = 1e-9
    metal_y = (Y > h - tol) & (Y < h + t + tol)
    sig = metal_y & (X > x0 - tol) & (X < x1 + tol)
    gnd = Y < tol
    if lid:
        gnd |= Y > top - tol
    if s is not None:
        gnd |= X < tol                       # tek mod elektrik duvari
    if g is not None:
        gnd |= metal_y & (X > x1 + g - tol)
    fixed, value = sig | gnd, np.where(sig, 1.0, 0.0)
    c = solve_cap(x, y, eps, fixed, value)
    c0 = solve_cap(x, y, np.ones_like(eps), fixed, value)
    k = 2.0 if s is None else 1.0            # tek uclu durumda yalniz yarisi modellendi
    z = 1.0 / (C_LIGHT * np.sqrt(c * c0) * k)
    return (z if s is None else 2 * z), c / c0


def hj_microstrip(w, h, er, t=0.0):
    """Hammerstad-Jensen 1980 kapali form (t duzeltmeli)."""
    def z01(u):
        f = 6 + (2 * np.pi - 6) * np.exp(-((30.666 / u) ** 0.7528))
        return 376.730313 / (2 * np.pi) * np.log(f / u + np.sqrt(1 + 4 / u ** 2))
    u = w / h
    u1 = ur = u
    if t > 0:
        th = t / h
        du1 = th / np.pi * np.log(1 + 4 * np.e / (th / np.tanh(np.sqrt(6.517 * u)) ** 2))
        u1, ur = u + du1, u + 0.5 * (1 + 1 / np.cosh(np.sqrt(er - 1))) * du1
    a = 1 + np.log((ur ** 4 + (ur / 52) ** 2) / (ur ** 4 + 0.432)) / 49 + np.log(1 + (ur / 18.1) ** 3) / 18.7
    b = 0.564 * ((er - 0.9) / (er + 3)) ** 0.053
    ee = (er + 1) / 2 + (er - 1) / 2 * (1 + 10 / ur) ** (-a * b)
    return z01(ur) / np.sqrt(ee), ee * (z01(u1) / z01(ur)) ** 2


def ellipk(k):
    a, b = 1.0, np.sqrt(1 - k * k)
    while abs(a - b) > 1e-14:
        a, b = (a + b) / 2, np.sqrt(a * b)
    return np.pi / (2 * a)


def cohn_odd(w, s, b, er):
    """Kuplajli sifir kalinlikli serit hat - Cohn 1955, tam cozum. Zdiff doner."""
    q = np.pi / (2 * b)
    k = np.tanh(q * w) / np.tanh(q * (w + s))
    return 2 * 30 * np.pi / np.sqrt(er) * ellipk(np.sqrt(1 - k * k)) / ellipk(k)


def width_for(target, h, er, s, g, lo=0.05, hi=0.60, **kw):
    f = lambda w: z_line(w, h, er, s, g, **kw)[0] - target
    flo, fhi = f(lo), f(hi)
    if flo * fhi > 0:
        return None
    for _ in range(12):
        # ln(w) uzerinde yanlis konum + Illinois
        a, b = np.log(lo), np.log(hi)
        w = np.exp((a * fhi - b * flo) / (fhi - flo))
        fw = f(w)
        if abs(fw) < 0.05:
            return w
        if fw * flo > 0:
            lo, flo, fhi = w, fw, fhi / 2
        else:
            hi, fhi, flo = w, fw, flo / 2
    return w


def main():
    t0 = time.time()
    mode = sys.argv[1] if len(sys.argv) > 1 else 'validate'
    if mode == 'validate':
        print('durum;cozucu_ohm;kapali_form_ohm;fark_%')
        for name, w, h, er, t in (('mikroserit t=0  ', 0.40, 0.2104, 4.4, 0.0),
                                  ('mikroserit t=0  ', 0.19, 0.0994, 4.1, 0.0),
                                  ('mikroserit t=35u', 0.38, 0.2104, 4.4, 0.035),
                                  ('mikroserit t=35u', 0.17, 0.0994, 4.1, 0.035)):
            z, ee = z_line(w, h, er, t=t, mask=False)
            zr, er_eff = hj_microstrip(w, h, er, t)
            print(f'{name} w={w} h={h} er={er};{z:.2f} (eeff {ee:.3f});{zr:.2f} (eeff {er_eff:.3f});{100*(z/zr-1):+.2f}')
        for w, s, b, er in ((0.15, 0.15, 0.4, 4.2), (0.20, 0.10, 0.5, 4.2)):
            z, _ = z_line(w, b / 2, er, s=s, t=0.0, mask=False, lid=b)
            zr = cohn_odd(w, s, b, er)
            print(f'kuplajli serit hat t=0 w={w} s={s} b={b} er={er} (Zdiff);{z:.2f};{zr:.2f};{100*(z/zr-1):+.2f}')
    elif mode == 'converge':
        for fine in (0.008, 0.004, 0.002, 0.001):
            z, _ = z_line(0.15, 0.0994, 4.1, s=0.15, g=0.2, fine=fine)
            print(f'fine={fine}: Zdiff={z:.3f}')
    elif mode == 'sweep':
        h = float(sys.argv[2])
        er = {0.10: 4.1, 0.12: 4.16, 0.21: 4.4}[h]
        print(f'h={h} er={er} t={T_CU} maskeli; w = 90 ohm genisligi; [w81..w99] = 99 ve 81 ohm sinirlari')
        print('s;g;w90;w(99ohm);w(81ohm)')
        for s in (0.10, 0.127, 0.15, 0.20):
            for g in (None, 0.30, 0.20, 0.15):
                r = [width_for(z, h, er, s, g, fine=0.004) for z in (90, 99, 81)]
                print(f"{s};{g or 'yok'};" + ';'.join('-' if v is None else f'{v:.3f}' for v in r), flush=True)
    elif mode == 'corners':
        # gercek JLC04101H katmanlari; w,s,g komut satirindan
        h, er, w, s, g = map(float, sys.argv[2:7])
        g = g or None
        base = z_line(w, h, er, s, g)
        print(f'nominal Zdiff={base[0]:.1f} eeff={base[1]:.3f} gecikme={np.sqrt(base[1])/C_LIGHT*1e9:.2f} ps/mm')
        print(f'maskesiz {z_line(w, h, er, s, g, mask=False)[0]:.1f}')
        for dw in (-0.2, 0.2):               # iz merkezleri sabit: w artinca s ve g azalir
            d = w * dw
            print(f'w %{dw*100:+.0f}: {z_line(w+d, h, er, s-d, g and g-d/2)[0]:.1f}')
        for k in (0.9, 1.1):
            print(f'h x{k}: {z_line(w, h*k, er, s, g)[0]:.1f}')
        for de in (-0.2, 0.2):
            print(f'er {de:+}: {z_line(w, h, er+de, s, g)[0]:.1f}')
        for sg, hh, nm in ((-1, 1.1, 'en yuksek'), (1, 0.9, 'en dusuk')):
            d = 0.2 * w * sg
            print(f'{nm} kose: {z_line(w+d, h*hh, er-0.2*sg, s-d, g and g-d/2)[0]:.1f}')
    print(f'[{time.time()-t0:.1f} s]')


if __name__ == '__main__':
    main()
