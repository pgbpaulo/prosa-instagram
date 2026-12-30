"""Vídeo do buffet de saladas (11 s, 1080x1920). Uso: video-salada.py ORIGINAL.mov SAIDA.mp4 [quadros t1,t2,...]"""
import sys, math, subprocess, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import marca.estilo as E
from marca.estilo import *
cairo = E.cairo
W, H, FPS = 1080, 1920, 30
VOZ = os.environ.get('VOZ')  # arquivo da narração; muda os cortes para acompanhar a fala
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pendentes', 'video-salada-')
ORIG, SAIDA = sys.argv[1:3]
CORTES = [(0, 1.6, 10.9), (1.6, 2.8, 13.75), (2.8, 3.8, 16.1), (3.8, 4.9, .3), (4.9, 5.6, 15.25), (5.6, 6.5, 6.3), (6.5, 8.5, 9.2)]
# O iPhone grava em HDR (HLG); sem converter, a comida fica apagada
# fim da 1a frase, início e fim da 2a, início da tela final, atraso do horário, duração
F1, F2, F2F, TF, HR, DUR = (2.35, 7.15, 9.2, 8.35, 1.5, 12.0) if VOZ else (2.8, 5.6, 8.5, 7.7, 1.0, 11.0)
if VOZ: CORTES = [(0, 1.35, 10.9), (1.35, 2.35, 13.75), (2.35, 3.3, 16.1), (3.3, 5.15, .2), (5.15, 6.0, 15.3), (6.0, 7.2, 6.1), (7.2, 9.2, 9.2)]
# trechos da narração (início, fim no áudio, início no vídeo)
FALAS = [(0.05, 1.8, 0.15), (2.15, 6.6, 2.25), (6.66, 7.33, 6.52), (7.34, 8.9, 7.2), (9.16, 11.23, 8.93)]
FILTRO = ',zscale=tin=arib-std-b67:pin=bt2020:min=bt2020nc:t=linear:npl=300,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=full,format=yuv444p,eq=saturation=0.94'
cl = lambda t: max(0., min(1., t))
out3 = lambda t: 1 - (1 - cl(t)) ** 3
back = lambda t: 1 + 2.4 * (cl(t) - 1) ** 3 + 1.4 * (cl(t) - 1) ** 2
io = lambda t: cl(t) ** 2 * (3 - 2 * cl(t))
png = {k: Image.open(P + k + '.png').convert('RGBA') for k in ('a1', 'a2', 'b1', 'b2', 'logo', 'hora')}
VERDE = (16, 54, 28)
rampa = np.interp(np.arange(H - 960), [0, 384, 960], [0, .9, .95]).astype(np.float32)[:, None, None]

def cola(a, im, x, y, op=1.):
    """Cola PNG em posição quebrada, para o movimento não tremer."""
    if op <= 0: return
    iy = math.floor(y); f = y - iy
    im = np.asarray(im).astype(np.float32); al = im[..., 3:] / 255 * op; c = im[..., :3]
    p = np.zeros((im.shape[0] + 1, im.shape[1], 1), np.float32); p[:-1] += al * (1 - f); p[1:] += al * f
    c = np.concatenate([c, c[-1:]]); h, w = p.shape[:2]; r = a[iy:iy + h, x:x + w]; r[:] = r * (1 - p) + c * p

def sombra(a, op): r = a[960:]; m = rampa * op; r[:] = r * (1 - m) + np.float32(VERDE) * m

def azulejos(a, t):
    buf = np.zeros((H, W, 4), np.uint8); sup = cairo.ImageSurface.create_for_data(memoryview(buf).cast('B'), cairo.FORMAT_ARGB32, W, H, W * 4); g = cairo.Context(sup)
    base, claro, esc = [tuple(v / 255 for v in rgb(c)) for c in AZULEJOS['verde']]; limao = tuple(v / 255 for v in LIMAO); L_ = 135; u = 67.9
    for r in range(15):
        for k in range(8):
            fundo, fig = [(base, claro), (esc, base), (claro, base), (base, esc)][(k + r * 3) % 4]
            tipo = 'fqrfgqfr'[(k * 3 + r * 5) % 8]; dest = (k * 5 + r * 3) % 13 == 4 and not 5 <= r <= 8
            if dest: fig = limao
            e = out3((t - (k + 14 - r) * .024) / .22)
            if e <= 0: continue
            onda = t - .75 - (k + r) * .035; n = max(0, math.floor(onda / 1.15)); q = n + io((onda - n * 1.15) / .55) if onda > 0 else 0
            s = 1 if (k + r) % 2 == 0 else -1; rot = ((k + 2 * r) % 4) * 90; dy = 0; z = 1
            if tipo == 'r': rot += s * t * (120 if dest else 75)
            elif tipo in 'fq': rot += q * 90 * s
            else: f = t * 4.2 + k * 1.3 + r; rot = 0; dy = math.sin(f) * 11; z = 1 + math.sin(f + 1.2) * .06
            g.save(); g.translate(k * L_ + L_ / 2, r * L_ + L_ / 2); l = (L_ + (.8 if e == 1 else 0)) * e
            g.rectangle(-l / 2, -l / 2, l, l); g.clip(); g.set_source_rgb(*fundo); g.paint()
            g.translate(0, dy); g.rotate(math.radians(rot)); g.scale(e * z, e * z); g.set_source_rgb(*fig)
            if tipo == 'f':
                E._folha(g, u); g.fill(); g.set_source_rgb(*fundo); g.set_line_width(4); g.move_to(-u * .6, u * .6); g.line_to(u * .5, -u * .5); g.stroke()
            elif tipo == 'q': g.move_to(-u, -u); g.arc(-u, -u, 2 * u, 0, math.pi / 2); g.close_path(); g.fill()
            elif tipo == 'g': E._gota(g, u * .72); g.fill()
            else: g.arc(0, 0, u * .84, 0, 7); g.fill(); g.set_source_rgb(*fundo); E._gomos(g, u * .98); g.fill()
            g.restore()
    sup.flush(); m = buf[..., 3:].astype(np.float32) / 255; a[:] = a * (1 - m) + buf[..., 2::-1].astype(np.float32)

yy, xx = np.mgrid[0:760, 0:W].astype(np.float32); raio = np.sqrt(((xx - W / 2) / (W * .6)) ** 2 + ((yy - 380) / 380) ** 2)
halo = np.interp(raio, [0, .55, 1], [.72, .5, 0]).astype(np.float32)[..., None]

def quadro(a, t):
    if t < F1:
        o = 1 - out3((t - F1 + .2) / .2); A, B = out3((t + .2) / .3), out3((t - .55) / .3); sombra(a, o)
        cola(a, png['a1'], 70, 1190 + (1 - A) * 40, A * o); cola(a, png['a2'], 70, 1350 + (1 - B) * 50, B * o)
    if F2 <= t < F2F:
        s = t - F2; A, B = out3(s / .25), out3((s - .45) / .3); sombra(a, A)
        cola(a, png['b1'], 70, 1170 + (1 - A) * 40, A); cola(a, png['b2'], 70, 1380 + (1 - B) * 50, B)
    if t >= TF:
        s = t - TF; azulejos(a, s); o = cl((s - .65) / .15)
        if o > 0:
            r = a[560:1320]; r[:] = r * (1 - halo * o) + np.float32((20, 66, 34)) * halo * o
            z = back((s - .65) / .4); z = max(z, .05); im = png['logo']
            if abs(z - 1) > 1e-4: im = im.resize((round(760 * z), round(329 * z)), Image.LANCZOS)
            cola(a, im, W // 2 - im.width // 2, 690 + (329 - im.height) / 2, o)
        h = out3((s - HR) / .3); cola(a, png['hora'], 208, 1120 + (1 - h) * 40, h)
    return np.clip(a + .5, 0, 255).astype(np.uint8)

def origem(ini, dur):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(ini), '-i', ORIG, '-t', str(dur + .2), '-an', '-vf', f'fps={FPS},scale={W}:{H}:flags=lanczos' + FILTRO + ',format=rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    return p

def le(p, ant):
    b = p.stdout.read(W * H * 3); return np.frombuffer(b, np.uint8).reshape(H, W, 3) if len(b) == W * H * 3 else ant

if len(sys.argv) > 3:
    ts = [float(x) for x in sys.argv[3].split(',')]; S = Image.new('RGB', (6 * 280, (len(ts) + 5) // 6 * 496))
    for i, t in enumerate(ts):
        c = next((c for c in CORTES if c[0] <= t < c[1]), None); f = np.zeros((H, W, 3), np.uint8)
        if c: p = origem(c[2] + t - c[0], .1); f = le(p, f); p.kill()
        S.paste(Image.fromarray(quadro(f.astype(np.float32), t)).resize((276, 491)), (i % 6 * 280, i // 6 * 496))
    S.save(SAIDA)
else:
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-shortest',
        '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', SAIDA], stdin=subprocess.PIPE)
    atual = p = None; f = np.zeros((H, W, 3), np.uint8)
    for i in range(round(DUR * FPS)):
        t = i / FPS; c = next((c for c in CORTES if c[0] - 1e-6 <= t < c[1] - 1e-6), None)
        if c != atual:
            if p: p.kill()
            atual = c; p = origem(c[2], c[1] - c[0]) if c else None
        f = le(p, f) if p else np.zeros((H, W, 3), np.uint8)
        enc.stdin.write(quadro(f.astype(np.float32), t).tobytes())
    enc.stdin.close(); r = enc.wait()
    if VOZ and not r:
        fl = ';'.join(f'[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-.05:.3f}:d=0.05,adelay={round(c*1000)}:all=1[v{i}]' for i, (a, b, c) in enumerate(FALAS))
        fl += ';' + ''.join(f'[v{i}]' for i in range(len(FALAS))) + f'amix={len(FALAS)}:normalize=0,highpass=f=80,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-1.5,aresample=48000,apad,atrim=0:{DUR},pan=stereo|c0=c0|c1=c0[a]'
        r = subprocess.call(['ffmpeg', '-v', 'error', '-y', '-i', SAIDA, '-i', VOZ, '-filter_complex', fl, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', SAIDA + '.tmp.mp4']); os.replace(SAIDA + '.tmp.mp4', SAIDA)
    sys.exit(r)
