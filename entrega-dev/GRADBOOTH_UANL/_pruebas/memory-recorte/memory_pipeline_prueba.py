# Prueba del pipeline de Memory Booth (Anexo A): recorte de personas + composicion sobre fondo.
# uso: python memory_pipeline.py <foto> <fondo:escudo|estudio> <sesion:individual|pareja|familia> <outdir> <apellido> [nombre]
import sys, os, time, json
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from rembg import new_session, remove

ROOT = r'C:/Users/r2mar/OneDrive/Desktop/Ready Graduaciones Photobooth/entrega-dev/GRADBOOTH_UANL'
YUNET = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models', 'yunet.onnx')

ZONES = {
    "alto_objetivo": {"individual": 0.68, "pareja": 0.66, "familia": 0.62},
    "fondos": {
        "escudo":  {"h": {"piso_y": 0.875, "x": 0.10, "w": 0.80}, "sq": {"piso_y": 0.875, "x": 0.06, "w": 0.88}, "v": {"piso_y": 0.885, "x": 0.04, "w": 0.92}},
        "estudio": {"h": {"piso_y": 0.875, "x": 0.10, "w": 0.80}, "sq": {"piso_y": 0.875, "x": 0.06, "w": 0.88}, "v": {"piso_y": 0.885, "x": 0.04, "w": 0.92}},
    },
}
EXPORT = {"h": (2400, 1600), "sq": (1600, 1600), "v": (1080, 1920)}
PIE = {  # zona "pie" de text-zones.json (h se usa tambien en sq)
    "h": {"x": 0.2, "y": 0.905, "w": 0.6, "h": 0.06, "size": 0.046, "min": 0.034},
    "v": {"x": 0.15, "y": 0.935, "w": 0.7, "h": 0.034, "size": 0.03, "min": 0.022},
}
FONT = os.path.join(ROOT, 'fonts', 'SourceSerifPro-Regular.ttf')

T = {}
def tic(k): T[k] = time.perf_counter()
def toc(k): T[k] = round(time.perf_counter() - T[k], 3)

def faces(img_bgr):
    h, w = img_bgr.shape[:2]
    det = cv2.FaceDetectorYN.create(YUNET, "", (w, h), 0.7, 0.3, 5000)
    _, f = det.detect(img_bgr)
    return [] if f is None else [tuple(map(int, r[:4])) for r in f]

def clean_alpha(a, fcs):
    """a: float 0-1. Quita islas <1%, deja solo siluetas tocadas por una cara, feather."""
    H, W = a.shape
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8), 8)
    keep = np.zeros(n, bool)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] < 0.01 * H * W:
            continue
        for (x, y, fw, fh) in fcs:
            cx, cy = min(W - 1, x + fw // 2), min(H - 1, y + fh // 2)
            if lab[cy, cx] == i:
                keep[i] = True
    m = keep[lab].astype(np.uint8)
    # el alfa suave se conserva solo cerca de las siluetas validas (pelo, borlas)
    near = cv2.dilate(m, np.ones((15, 15), np.uint8)).astype(np.float32)
    out = a * near
    out = cv2.GaussianBlur(out, (0, 0), 1.2)  # feather ~1-2 px
    return out, int(keep.sum())

def lab_match(rgb, alpha, bg_rgb, k=0.35):
    """Mueve media y desviacion LAB de las personas un k% hacia el fondo."""
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
    bl = cv2.cvtColor(bg_rgb, cv2.COLOR_RGB2LAB).astype(np.float32).reshape(-1, 3)
    m = alpha > 0.5
    p = lab[m]
    pm, ps = p.mean(0), p.std(0) + 1e-3
    bm, bs = bl.mean(0), bl.std(0) + 1e-3
    tm = pm + (bm - pm) * k
    ts = ps + (bs - ps) * k
    lab = (lab - pm) / ps * ts + tm
    return cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)

def fondo(fname, fmt, size):
    if fmt == "sq":
        im = Image.open(os.path.join(ROOT, 'templates/memory-booth/fondos', f'{fname}-h.png')).convert('RGB')
        s = im.height
        l = (im.width - s) // 2
        im = im.crop((l, 0, l + s, s))
    else:
        im = Image.open(os.path.join(ROOT, 'templates/memory-booth/fondos', f'{fname}-{fmt}.png')).convert('RGB')
    return im.resize(size, Image.LANCZOS)

def pie(img, fmt, fname, texto):
    z = PIE["v" if fmt == "v" else "h"]
    W, H = img.size
    color = "#8E6E32" if fname == "escudo" else "#E3C88B"
    size = z["size"] * H
    while True:
        f = ImageFont.truetype(FONT, int(size))
        tw = f.getlength(texto)
        if tw <= z["w"] * W or size <= z["min"] * H:
            break
        size -= 1
    cx, cy = (z["x"] + z["w"] / 2) * W, (z["y"] + z["h"] / 2) * H
    halo = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(halo)
    hc = (255, 255, 255, 140) if fname == "escudo" else (0, 0, 0, 150)
    d.text((cx, cy), texto, font=f, fill=hc, anchor="mm")
    halo = halo.filter(ImageFilter.GaussianBlur(max(3, H // 300)))
    img = Image.alpha_composite(img.convert('RGBA'), halo)
    ImageDraw.Draw(img).text((cx, cy), texto, font=f, fill=color, anchor="mm")
    return img.convert('RGB')

def main():
    foto, fname, sesion, outdir, apellido = sys.argv[1:6]
    nombre = sys.argv[6] if len(sys.argv) > 6 else ""
    os.makedirs(outdir, exist_ok=True)
    base = os.path.splitext(os.path.basename(foto))[0]

    tic('cargar_modelos')
    sess = new_session('birefnet-portrait')
    toc('cargar_modelos')

    tic('total')
    src = Image.open(foto).convert('RGB')
    rgb = np.array(src)
    tic('caras'); fcs = faces(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)); toc('caras')
    if not fcs:
        print(json.dumps({"error": "0 caras: 'No te vimos bien, intenta de nuevo'"})); return
    tic('matting')
    a = np.array(remove(src, session=sess, only_mask=True, post_process_mask=False), np.float32) / 255
    toc('matting')
    tic('limpieza'); a, nsil = clean_alpha(a, fcs); toc('limpieza')
    ys, xs = np.where(a > 0.05)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    cortado_abajo = y1 >= rgb.shape[0] - 3
    ppl = rgb[y0:y1, x0:x1]
    pa = a[y0:y1, x0:x1]
    Image.fromarray((a * 255).astype(np.uint8)).save(os.path.join(outdir, f'{base}__alfa.png'))

    pie_txt = f"Generación 2026 · " + (f"Familia {apellido}" if sesion == "familia" else f"{nombre} {apellido}".strip())
    res = {}
    for fmt, size in EXPORT.items():
        tic(f'comp_{fmt}')
        W, H = size
        try:
            bg = fondo(fname, fmt, size)
        except FileNotFoundError:
            res[fmt] = "falta fondo"; continue
        z = ZONES["fondos"][fname][fmt]
        # escala
        gh = ZONES["alto_objetivo"][sesion] * H
        s = gh / ppl.shape[0]
        if ppl.shape[1] * s > z["w"] * W:
            s = z["w"] * W / ppl.shape[1]
        gw, gh = max(1, round(ppl.shape[1] * s)), max(1, round(ppl.shape[0] * s))
        # color hacia el fondo (zona donde caen)
        bga = np.array(bg)
        col = lab_match(ppl, pa, bga, 0.35)
        P = cv2.resize(col, (gw, gh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4)
        A = cv2.resize(pa, (gw, gh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
        px = round((z["x"] + z["w"] / 2) * W - gw / 2)
        if cortado_abajo:
            py = H - gh
        else:
            py = round(z["piso_y"] * H - gh)
        canvas = bga.astype(np.float32)
        # sombra de contacto
        if not cortado_abajo:
            sh_h = max(2, round(gh * 0.08))
            sh = cv2.resize(A, (gw, sh_h))
            layer = np.zeros((H, W), np.float32)
            sy = round(z["piso_y"] * H - sh_h * 0.6)
            yA, yB = max(0, sy), min(H, sy + sh_h)
            xA, xB = max(0, px), min(W, px + gw)
            layer[yA:yB, xA:xB] = sh[yA - sy:yB - sy, xA - px:xB - px]
            layer = cv2.GaussianBlur(layer, (0, 0), 25 * W / 2400)
            canvas *= (1 - 0.35 * layer[..., None])
            # sombra de contacto cercana: solo la franja de los pies (3% inferior), apretada
            fh = max(2, round(gh * 0.03))
            feet = A[gh - fh:gh].max(axis=0)
            l2 = np.zeros((H, W), np.float32)
            fy = round(z["piso_y"] * H) - max(1, fh // 3)
            ch = max(2, round(gh * 0.012))
            xA, xB = max(0, px), min(W, px + gw)
            l2[max(0, fy):min(H, fy + ch), xA:xB] = feet[xA - px:xB - px][None, :]
            l2 = cv2.GaussianBlur(l2, (0, 0), 6 * W / 2400)
            canvas *= (1 - 0.55 * np.clip(l2 * 1.6, 0, 1)[..., None])
        # light wrap: 2-3 px del fondo desenfocado sobre el borde
        bgb = cv2.GaussianBlur(bga, (0, 0), 6).astype(np.float32)
        yA, yB = max(0, py), min(H, py + gh)
        xA, xB = max(0, px), min(W, px + gw)
        Ac = A[yA - py:yB - py, xA - px:xB - px][..., None]
        Pc = P[yA - py:yB - py, xA - px:xB - px].astype(np.float32)
        edge = np.clip(Ac - cv2.erode(Ac[..., 0], np.ones((5, 5), np.uint8))[..., None], 0, 1)
        Pc = Pc * (1 - 0.35 * edge) + bgb[yA:yB, xA:xB] * 0.35 * edge
        canvas[yA:yB, xA:xB] = canvas[yA:yB, xA:xB] * (1 - Ac) + Pc * Ac
        out = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))
        # degradado inferior si las personas tapan la franja del pie
        if cortado_abajo:
            g = np.zeros((H, W), np.float32)
            y = int(0.8 * H)
            g[y:] = np.linspace(0, 0.45, H - y)[:, None]
            o = np.array(out, np.float32) * (1 - g[..., None])
            out = Image.fromarray(o.astype(np.uint8))
            out = pie(out, fmt, "estudio", pie_txt)  # sobre degradado oscuro: dorado claro
        else:
            out = pie(out, fmt, fname, pie_txt)
        fn = os.path.join(outdir, f'{base}__{fname}-{fmt}.jpg')
        out.save(fn, quality=92)
        toc(f'comp_{fmt}')
        res[fmt] = fn
    toc('total')
    print(json.dumps({"foto": base, "caras": len(fcs), "siluetas": nsil, "cortado_abajo": bool(cortado_abajo), "tiempos_s": T, "salidas": res}, ensure_ascii=False))

main()
