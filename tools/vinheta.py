"""Vinheta curta de encontro (estilo chiptune, melodia original) -> assets/jingle_encontro.mp3"""
import math, os, struct, subprocess, wave

RATE = 22050
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def freq(m):
    return 440 * 2 ** ((m - 69) / 12)


def tone(m, dur, kind='pulse', vol=0.3, vib=0.0):
    n = int(RATE * dur)
    out = []
    ph = 0.0
    for i in range(n):
        t = i / RATE
        f = freq(m) * (1 + vib * math.sin(2 * math.pi * 6 * t))
        ph = (ph + f / RATE) % 1.0
        if kind == 'pulse':
            v = 1.0 if ph < 0.25 else -1.0
        else:  # triângulo
            v = 4 * abs(ph - 0.5) - 1
        env = min(1.0, i / 60) * (0.55 + 0.45 * (1 - i / n))
        out.append(v * vol * env)
    return out


def seq(notes, kind, vol):
    s = []
    for m, d, *rest in notes:
        s += tone(m, d, kind, vol, rest[0] if rest else 0.0) if m else [0.0] * int(RATE * d)
    return s


S = 0.075  # semicolcheia
lead = [(76, S), (79, S), (83, S), (88, S), (None, S), (84, S), (86, S), (88, S * 2), (91, S * 2), (88, S * 7, 0.012)]
bass = [(52, S * 4), (None, S), (48, S * 3), (50, S * 2), (52, S * 9)]
a, b = seq(lead, 'pulse', 0.22), seq(bass, 'tri', 0.3)
n = max(len(a), len(b))
mix = [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
tail = int(RATE * 0.12)
for i in range(tail):  # fade final
    mix[n - tail + i] *= 1 - i / tail
wav = '/tmp/claude-0/s/528893998686/scratchpad/som/jingle.wav'
with wave.open(wav, 'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
    w.writeframes(b''.join(struct.pack('<h', int(max(-1, min(1, v)) * 32000)) for v in mix))
dst = os.path.join(ROOT, 'assets', 'jingle_encontro.mp3')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wav, '-b:a', '64k', dst], check=True)
print(dst, round(n / RATE, 2), 's')
