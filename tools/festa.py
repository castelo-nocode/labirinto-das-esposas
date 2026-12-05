"""Batida de discoteca original (120 BPM, 8 compassos em loop) -> assets/musica_festa.mp3"""
import math, os, random, struct, subprocess, wave

RATE = 22050
BPM = 120
BEAT = 60 / BPM
BARS = 8
N = int(RATE * BEAT * 4 * BARS)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
buf = [0.0] * N
random.seed(7)


def f(m):
    return 440 * 2 ** ((m - 69) / 12)


def add(start, samples):
    i0 = int(start * RATE)
    for k, v in enumerate(samples):
        if 0 <= i0 + k < N:
            buf[i0 + k] += v


def kick():
    n = int(RATE * 0.22)
    return [math.sin(2 * math.pi * (50 + 120 * math.exp(-k / 600)) * k / RATE) * math.exp(-k / 2200) * 0.8 for k in range(n)]


def noise(dur, decay, vol):
    n = int(RATE * dur)
    return [(random.random() * 2 - 1) * math.exp(-k / decay) * vol for k in range(n)]


def pulse(m, dur, vol, duty=0.5):
    n = int(RATE * dur)
    out, ph = [], 0.0
    for k in range(n):
        ph = (ph + f(m) / RATE) % 1
        env = min(1, k / 40) * math.exp(-k / (RATE * dur * 0.9))
        out.append((1 if ph < duty else -1) * vol * env)
    return out


# progressão: Am7 | D9 | Gmaj7 | Cmaj7 (raízes e acordes em MIDI)
chords = [(45, [57, 60, 64, 67]), (50, [57, 62, 66, 69]), (43, [55, 59, 62, 66]), (48, [55, 60, 64, 67])]
K, HAT, CLAP = kick(), noise(0.09, 500, 0.18), noise(0.16, 1400, 0.3)
for bar in range(BARS):
    root, ch = chords[bar % 4]
    t0 = bar * 4 * BEAT
    for b in range(4):
        tb = t0 + b * BEAT
        add(tb, K)
        add(tb + BEAT / 2, HAT)  # chimbal no contratempo
        if b in (1, 3):
            add(tb, CLAP)
        # baixo em oitavas (disco)
        add(tb, pulse(root, BEAT / 2 * 0.9, 0.16, 0.5))
        add(tb + BEAT / 2, pulse(root + 12, BEAT / 2 * 0.9, 0.14, 0.5))
    # acordes curtos ("stabs") no 2 e no "e" do 3
    for tb in (t0 + BEAT, t0 + 2.5 * BEAT):
        for m in ch:
            add(tb, pulse(m, BEAT * 0.35, 0.045, 0.25))
    # melodinha nos compassos pares
    if bar % 2 == 1:
        for i, m in enumerate([ch[3] + 12, ch[2] + 12, ch[3] + 12, ch[1] + 12]):
            add(t0 + i * BEAT, pulse(m, BEAT * 0.45, 0.06, 0.125))

peak = max(abs(v) for v in buf) or 1
wav = '/tmp/claude-0/s/528893998686/scratchpad/som/festa.wav'
with wave.open(wav, 'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
    w.writeframes(b''.join(struct.pack('<h', int(v / peak * 0.9 * 32000)) for v in buf))
dst = os.path.join(ROOT, 'assets', 'musica_festa.mp3')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wav, '-b:a', '80k', dst], check=True)
print(dst, round(N / RATE, 1), 's', os.path.getsize(dst) // 1024, 'KB')
