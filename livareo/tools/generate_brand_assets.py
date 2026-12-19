#!/usr/bin/env python3
"""Génère les ressources Android de Livaréo à partir des logos officiels.

Le logo n'est PAS redessiné : les pixels d'origine sont réutilisés.
 - Icône adaptative : premier plan = pixels du symbole LV + repère turquoise extraits du logo
   par détourage (matting) sur le dégradé bleu d'origine ; arrière-plan = dégradé ajusté sur
   les couleurs réelles du logo (bleu nuit en haut à gauche, bleu en bas à droite).
 - Écran de démarrage : logo officiel complet, marges conformes à l'API SplashScreen.
 - Logos intégrés à l'application (écran de démarrage, paramètres, À propos).

Usage : python3 tools/generate_brand_assets.py   (depuis le dossier livareo/)
Dépendance : Pillow, numpy.
"""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "android" / "app" / "src" / "main" / "res"
LOGO = Image.open(ROOT / "branding" / "livareo_logo_officiel.png").convert("RGBA")
SMK = Image.open(ROOT / "branding" / "smktech_logo_officiel.jpg").convert("RGB")

DENSITIES = {"mdpi": 1.0, "hdpi": 1.5, "xhdpi": 2.0, "xxhdpi": 3.0, "xxxhdpi": 4.0}


def bbox_alpha(img: Image.Image, threshold: int = 200):
    a = np.array(img)[:, :, 3]
    ys, xs = np.where(a > threshold)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def fit_gradient(arr, mask):
    """Ajuste chaque canal R, G, B comme fonction linéaire de (x, y) sur les pixels de fond."""
    h, w, _ = arr.shape
    yy, xx = np.mgrid[0:h, 0:w]
    xs, ys = xx[mask].astype(float), yy[mask].astype(float)
    a = np.stack([xs, ys, np.ones_like(xs)], axis=1)
    coefs = []
    for c in range(3):
        sol, *_ = np.linalg.lstsq(a, arr[:, :, c][mask].astype(float), rcond=None)
        coefs.append(sol)
    bg = np.stack([coefs[c][0] * xx + coefs[c][1] * yy + coefs[c][2] for c in range(3)], axis=2)
    return np.clip(bg, 0, 255), coefs


def extract_glyph():
    arr = np.array(LOGO).astype(float)
    rgb, alpha = arr[:, :, :3], arr[:, :, 3]
    inside = alpha > 250
    # Fond « sûr » : pixels très sombres en rouge (le bleu du logo a R < 20 ; blanc et turquoise R > 55).
    bg_mask = inside & (rgb[:, :, 0] < 14)
    bg, coefs = fit_gradient(rgb, bg_mask)
    white = np.array([252.0, 253.0, 253.0])
    # Turquoise réel du repère, mesuré sur ses pixels pleins.
    turq_mask = inside & (rgb[:, :, 1] > 200) & (rgb[:, :, 0] < 110)
    turq = rgb[turq_mask].mean(axis=0) if turq_mask.any() else np.array([61.0, 232.0, 186.0])
    best_alpha = np.zeros(alpha.shape)
    for fg in (white, turq):
        d = fg - bg
        a = ((rgb - bg) * d).sum(axis=2) / np.maximum((d * d).sum(axis=2), 1e-6)
        a = np.clip(a, 0, 1)
        err = np.linalg.norm(rgb - (a[..., None] * fg + (1 - a[..., None]) * bg), axis=2)
        # Conserver, pour chaque pixel, l'hypothèse de couleur qui explique le mieux le pixel.
        if fg is white:
            best_err = err
            best_alpha = a
        else:
            better = err < best_err
            best_alpha = np.where(better, a, best_alpha)
            best_err = np.where(better, err, best_err)
    best_alpha[~inside] = 0
    # Les reflets très légers du fond (alpha < 0,18) ne font pas partie du symbole.
    best_alpha = np.clip((best_alpha - 0.18) / 0.82, 0, 1)
    safe = np.maximum(best_alpha, 1e-6)[..., None]
    color = np.clip((rgb - (1 - best_alpha[..., None]) * bg) / safe, 0, 255)
    out = np.dstack([color, best_alpha * 255]).astype(np.uint8)
    glyph = Image.fromarray(out, "RGBA")
    return glyph, coefs, turq


def hexcol(c):
    return "#FF%02X%02X%02X" % tuple(int(round(v)) for v in c)


def main():
    x0, y0, x1, y1 = bbox_alpha(LOGO)
    square = max(x1 - x0, y1 - y0)
    glyph, coefs, turq = extract_glyph()
    print("Carré du logo :", (x0, y0, x1, y1), "turquoise mesuré :", turq.round())

    # --- Icône adaptative : le carré du logo occupe 70 dp sur 108 dp (zone sûre 66 dp).
    for name, scale in DENSITIES.items():
        canvas_px = int(108 * scale)
        logo_px = int(70 * scale)
        g = glyph.crop((x0, y0, x0 + square, y0 + square)).resize((logo_px, logo_px), Image.LANCZOS)
        fg = Image.new("RGBA", (canvas_px, canvas_px), (0, 0, 0, 0))
        off = (canvas_px - logo_px) // 2
        fg.alpha_composite(g, (off, off))
        d = RES / f"mipmap-{name}"
        d.mkdir(parents=True, exist_ok=True)
        fg.save(d / "ic_launcher_foreground.png", optimize=True)
        # Couche monochrome (icônes à thème Android 13+) : silhouette du même symbole.
        mono = Image.new("RGBA", fg.size, (255, 255, 255, 0))
        mono.putalpha(fg.getchannel("A"))
        mono.save(d / "ic_launcher_monochrome.png", optimize=True)
        # Petite icône de notification (24 dp, silhouette blanche du symbole).
        stat_px = int(24 * scale)
        g_tight = glyph.crop(glyph.getbbox())
        side = max(g_tight.size)
        sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        sq.alpha_composite(g_tight, ((side - g_tight.size[0]) // 2, (side - g_tight.size[1]) // 2))
        stat_alpha = sq.resize((int(stat_px * 0.9),) * 2, Image.LANCZOS).getchannel("A")
        stat = Image.new("RGBA", (stat_px, stat_px), (255, 255, 255, 0))
        off2 = (stat_px - stat_alpha.size[0]) // 2
        stat_layer = Image.new("RGBA", stat_alpha.size, (255, 255, 255, 255))
        stat_layer.putalpha(stat_alpha)
        stat.alpha_composite(stat_layer, (off2, off2))
        dd = RES / f"drawable-{name}"
        dd.mkdir(parents=True, exist_ok=True)
        stat.save(dd / "ic_stat_livareo.png", optimize=True)
        # Pas d'icône PNG héritée : avec minSdk 26, l'icône adaptive (mipmap-anydpi) est toujours utilisée.

    # Dégradé d'arrière-plan : couleurs du fond du logo aux coins de son carré.
    def at(x, y):
        return [coefs[c][0] * x + coefs[c][1] * y + coefs[c][2] for c in range(3)]

    # Coins arrondis du logo transparents : on lit le dégradé à 12 % du bord, là où il est réellement visible.
    inset = square * 0.12
    start, end = at(x0 + inset, y0 + inset), at(x0 + square - inset, y0 + square - inset)
    drawable = RES / "drawable"
    drawable.mkdir(parents=True, exist_ok=True)
    (drawable / "ic_launcher_background.xml").write_text(
        f"""<?xml version="1.0" encoding="utf-8"?>
<!-- Généré par tools/generate_brand_assets.py : dégradé mesuré sur le logo officiel. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="108" android:viewportHeight="108">
    <path android:pathData="M0,0h108v108h-108z">
        <aapt:attr name="android:fillColor">
            <gradient android:type="linear"
                android:startX="0" android:startY="0" android:endX="108" android:endY="108"
                android:startColor="{hexcol(start)}" android:endColor="{hexcol(end)}" />
        </aapt:attr>
    </path>
</vector>
""",
        encoding="utf-8",
    )
    print("Dégradé :", hexcol(start), "→", hexcol(end))

    # --- Écran de démarrage système (Android 12+) : 288 dp de toile, logo dans le cercle de 192 dp.
    nodpi = RES / "drawable-nodpi"
    nodpi.mkdir(parents=True, exist_ok=True)
    splash_px = 1152  # 288 dp × 4
    logo_px = int(splash_px * 0.46)
    splash = Image.new("RGBA", (splash_px, splash_px), (0, 0, 0, 0))
    logo = LOGO.crop((x0, y0, x0 + square, y0 + square)).resize((logo_px, logo_px), Image.LANCZOS)
    splash.alpha_composite(logo, ((splash_px - logo_px) // 2,) * 2)
    splash.save(nodpi / "splash_logo.png", optimize=True)

    # --- Logos utilisés dans l'interface (taille raisonnable pour limiter le poids de l'APK).
    LOGO.crop((x0, y0, x0 + square, y0 + square)).resize((512, 512), Image.LANCZOS).save(
        nodpi / "livareo_logo.png", optimize=True
    )
    smk = SMK.copy()
    smk.thumbnail((900, 900), Image.LANCZOS)
    smk.save(nodpi / "smktech_logo.jpg", quality=92, optimize=True)

    # Aperçu de contrôle (non embarqué) : icône adaptative recomposée dans un masque circulaire.
    prev = Image.new("RGBA", (432, 432))
    yy, xx = np.mgrid[0:432, 0:432]
    t = (xx + yy) / (2 * 431)
    grad = np.zeros((432, 432, 4), np.uint8)
    for c in range(3):
        grad[:, :, c] = (np.array(start)[c] * (1 - t) + np.array(end)[c] * t).astype(np.uint8)
    grad[:, :, 3] = 255
    prev = Image.fromarray(grad, "RGBA")
    prev.alpha_composite(Image.open(RES / "mipmap-xxxhdpi" / "ic_launcher_foreground.png"))
    mask = Image.fromarray((((xx - 216) ** 2 + (yy - 216) ** 2) < 144 ** 2).astype(np.uint8) * 255)
    circle = Image.new("RGBA", (432, 432), (255, 255, 255, 0))
    circle.paste(prev, (0, 0), mask)
    (ROOT / "branding" / "preview").mkdir(exist_ok=True)
    circle.save(ROOT / "branding" / "preview" / "adaptive_icon_preview.png")
    print("Ressources générées dans", RES)


if __name__ == "__main__":
    main()
