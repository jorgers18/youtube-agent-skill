"""Kokoro TTS (Apache-2.0) CLI: echo text | python3 kokoro_tts.py <voice> <speed> <out.wav>
Model files in $STUDIO_HOME/kokoro (downloaded by studio/setup.sh)."""
import os, sys
import soundfile as sf
from kokoro_onnx import Kokoro

d = os.path.join(os.path.expanduser(os.environ.get("STUDIO_HOME", "~/.studio")), "kokoro")
k = Kokoro(os.path.join(d, "kokoro-v1.0.onnx"), os.path.join(d, "voices-v1.0.bin"))
voice, speed, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
samples, sr = k.create(sys.stdin.read(), voice=voice, speed=speed, lang="es")
sf.write(out, samples, sr)
