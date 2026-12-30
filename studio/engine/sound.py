"""Calidad v2 (31/12/2026): music bed + sound effects, all generated here with ffmpeg (no third-party audio,
so no copyright claims). Used by make.py render when the channel style has "music"/"sfx" (on by default).

    bed(out, dur, mood)            -> soft looping music of `dur` seconds (mood: energy | mystery | warm)
    sfx_track(out, dur, cuts)      -> whoosh at every scene cut + an impact at t=0
    mix(voice, out, dur, cuts, mood, music=True, sfx=True)  -> final WAV: voice on top, music ducked under it
"""
import subprocess

SR = 44100

# Chord roots (Hz) per mood; 4 chords, 2 s each at the given bpm feel.
MOODS = {
    "energy":  dict(chords=[110.0, 87.31, 130.81, 98.0], bpm=112, kick=True,  vol=0.05),
    "mystery": dict(chords=[110.0, 103.83, 98.0, 103.83], bpm=70, kick=False, vol=0.045),
    "warm":    dict(chords=[130.81, 98.0, 110.0, 87.31], bpm=84,  kick=True,  vol=0.04),
}


def _ff(*a):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *a], check=True)


def bed(out, dur, mood="energy"):
    m = MOODS.get(mood, MOODS["energy"]); c = m["chords"]; L = 8.0  # loop length (s)
    # pad: root + fifth + octave of the chord active in each 2 s slot, soft attack per slot
    root = (f"if(lt(mod(t,{L}),2),{c[0]},if(lt(mod(t,{L}),4),{c[1]},if(lt(mod(t,{L}),6),{c[2]},{c[3]})))")
    env = "(0.6+0.4*sin(PI*mod(t,2)/2))"
    pad = (f"{env}*(0.35*sin(2*PI*{root}*t)+0.22*sin(2*PI*{root}*1.5*t)+0.16*sin(2*PI*{root}*2*t)"
           f"+0.08*sin(2*PI*{root}*3.01*t))")
    beat = 60.0 / m["bpm"]
    kick = (f"+0.9*exp(-mod(t,{beat})*18)*sin(2*PI*(55+90*exp(-mod(t,{beat})*30))*mod(t,{beat}))"
            if m["kick"] else "")
    hat = f"+0.05*exp(-mod(t+{beat / 2},{beat})*60)*(random(0)*2-1)" if m["kick"] else ""
    expr = f"{m['vol']}*({pad}{kick}{hat})"
    _ff("-f", "lavfi", "-i", f"aevalsrc='{expr}':s={SR}:d={dur:.3f}",
        "-af", f"lowpass=f=3500,afade=t=in:d=0.6,afade=t=out:st={max(0, dur - 1.2):.3f}:d=1.2",
        "-ac", "1", "-c:a", "pcm_s16le", out)


def sfx_track(out, dur, cuts):
    """cuts: scene start times (s). Whoosh (filtered noise swell) slightly before each cut; boom at 0."""
    parts = []
    whoosh = "0.5*(random(0)*2-1)*sin(PI*min(t/0.35,1))*exp(-max(t-0.35,0)*12)"
    boom = "0.9*exp(-t*7)*sin(2*PI*(48+110*exp(-t*25))*t)"
    ev = [(0.0, boom)] + [(max(0.0, c - 0.18), whoosh) for c in cuts[1:]]
    inputs, filt = [], []
    for k, (st, e) in enumerate(ev):
        inputs += ["-f", "lavfi", "-i", f"aevalsrc='{e}':s={SR}:d=0.7"]
        hp = "highpass=f=400,lowpass=f=6000," if e is whoosh else ""
        filt.append(f"[{k}:a]{hp}adelay={int(st * 1000)}|{int(st * 1000)}[e{k}]")
    filt.append("".join(f"[e{k}]" for k in range(len(ev))) + f"amix=inputs={len(ev)}:normalize=0,"
                f"apad=whole_dur={dur:.3f},atrim=0:{dur:.3f},volume=0.55[o]")
    _ff(*inputs, "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1", "-c:a", "pcm_s16le", out)


def mix(voice, out, dur, cuts, mood="energy", music=True, sfx=True):
    if not (music or sfx):
        _ff("-i", voice, "-c:a", "pcm_s16le", out); return
    base = out[:-4]
    ins = ["-i", voice]; f = []; n = 1
    if music:
        bed(base + "_bed.wav", dur, mood); ins += ["-i", base + "_bed.wav"]
        f.append(f"[{n}:a][vs]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[m]"); n += 1
    if sfx:
        sfx_track(base + "_sfx.wav", dur, cuts); ins += ["-i", base + "_sfx.wav"]; sfx_i = n; n += 1
    f.insert(0, "[0:a]asplit=2[v][vs]" if music else "[0:a]anull[v]")
    chain = "[v]" + ("[m]" if music else "") + (f"[{sfx_i}:a]" if sfx else "")
    k = 1 + music + sfx
    f.append(f"{chain}amix=inputs={k}:normalize=0:duration=first[o]")
    _ff(*ins, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "1", "-c:a", "pcm_s16le", out)
