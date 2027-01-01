#!/usr/bin/env python3
"""Monte une vidéo de pub verticale (1080x1920) à partir de photos produit.

Usage : python3 montage.py config.json sortie.mp4
Besoins : ffmpeg, et les modules Python Pillow et numpy.
Les chemins des photos sont lus par rapport au dossier de config.json.
"""
import json, os, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

CREME, NUIT, TERRE = (250, 244, 235), (28, 40, 68), (196, 84, 52)
FPS, DUREE, FONDU = 30, 3.0, 0.3
LARG, HAUT = 1000, 1160
POLICES = [
    "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
]


def police(taille):
    for p in POLICES:
        if os.path.exists(p):
            return ImageFont.truetype(p, taille)
    return ImageFont.load_default(taille)


def texte(d, y, contenu, taille, couleur, max_larg=1000):
    """Écrit un texte centré ; réduit la taille si une ligne dépasse."""
    lignes = contenu.split("\n")
    f = police(taille)
    while taille > 30 and max(d.textlength(l, font=f) for l in lignes) > max_larg:
        taille -= 2
        f = police(taille)
    for l in lignes:
        d.text((540, y), l, font=f, fill=couleur, anchor="mt")
        y += int(taille * 1.18)


def musique(chemin, duree, bpm, sr=44100):
    """Petite mélodie originale de cordes pincées, sans droits à payer."""
    n = int(duree * sr)
    x, rng = np.zeros(n + sr * 3), np.random.default_rng(3)

    def note(freq, t, gain):
        taille, long = int(sr / freq), int(sr * 1.6)
        b = rng.uniform(-1, 1, taille)
        b = (b + np.roll(b, 1) + np.roll(b, 2)) / 3
        o = np.empty(long)
        for i in range(0, long, taille):
            k = min(taille, long - i)
            o[i:i + k] = b[:k]
            b = 0.498 * (b + np.roll(b, 1))
        i = int(t * sr)
        k = min(long, len(x) - i)
        x[i:i + k] += gain * o[:k]

    accords = [[60, 64, 67, 72], [57, 60, 64, 69], [53, 57, 60, 65], [55, 59, 62, 67]]
    t = j = 0
    while t < duree - 1.2:
        a = accords[(j // 8) % 4]
        note(440 * 2 ** ((a[[0, 2, 1, 3, 2, 1, 3, 2][j % 8]] - 69) / 12), t, 0.5)
        if j % 8 == 0:
            note(440 * 2 ** ((a[0] - 81) / 12), t, 0.7)
        t += 30 / bpm
        j += 1
    for k, freq in enumerate((261.6, 329.6, 392)):
        note(freq, duree - 1.2 + k * 0.05, 0.65)
    x = x[:n]
    x[-sr // 2:] *= np.linspace(1, 0, sr // 2)
    x *= 0.6 / np.abs(x).max()
    with wave.open(chemin, "wb") as w:
        w.setparams((1, 2, sr, 0, "NONE", ""))
        w.writeframes((x * 32767).astype("<i2").tobytes())


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    config, sortie = sys.argv[1:]
    with open(config, encoding="utf-8") as fh:
        c = json.load(fh)
    base = os.path.dirname(os.path.abspath(config))
    masque = Image.new("L", (LARG, HAUT), 0)
    ImageDraw.Draw(masque).rounded_rectangle((0, 0, LARG - 1, HAUT - 1), 48, fill=255)

    scenes = []
    for k, s in enumerate(c["scenes"]):
        im = ImageOps.exif_transpose(Image.open(os.path.join(base, s["photo"]))).convert("RGB")
        if s.get("recadrage"):
            im = im.crop(tuple(s["recadrage"]))
        im = ImageOps.fit(im, (int(LARG * 1.12), int(HAUT * 1.12)), Image.LANCZOS)
        fond = Image.new("RGB", (1080, 1920), CREME)
        d = ImageDraw.Draw(fond)
        texte(d, 190, s["texte"], 82, NUIT)
        if k == len(c["scenes"]) - 1:
            texte(d, 1610, c["prix"], 100, TERRE)
        else:
            texte(d, 1630, c["produit"], 50, TERRE)
        texte(d, 1745, c.get("marque", "Truffe Douillette"), 56, NUIT)
        scenes.append((im, fond))

    def image(k, t):
        im, fond = scenes[k]
        z = t / DUREE if k % 2 == 0 else 1 - t / DUREE
        e = 1 - 0.107 * z
        w, h = im.width * e, im.height * e
        x, y = (im.width - w) / 2, (im.height - h) / 2
        r = fond.copy()
        r.paste(im.resize((LARG, HAUT), Image.BICUBIC, box=(x, y, x + w, y + h)), (40, 420), masque)
        return r

    total = DUREE * len(scenes)
    with tempfile.TemporaryDirectory() as tmp:
        son = os.path.join(tmp, "musique.wav")
        musique(son, total, c.get("bpm", 100))
        p = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920",
             "-r", str(FPS), "-i", "-", "-i", son, "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", sortie],
            stdin=subprocess.PIPE)
        for i in range(int(total * FPS)):
            t = i / FPS
            k = int(t // DUREE)
            u = t - k * DUREE
            r = image(k, u)
            if k and u < FONDU:
                r = Image.blend(image(k - 1, DUREE), r, u / FONDU)
            p.stdin.write(r.tobytes())
        p.stdin.close()
        if p.wait():
            sys.exit("ffmpeg a échoué")
    print("Vidéo créée :", sortie)


if __name__ == "__main__":
    main()
