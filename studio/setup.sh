#!/usr/bin/env bash
# One-time setup for the studio on a fresh machine or cloud session (~5-10 min, ~4 GB).
# Needs network access to: pypi, github.com, huggingface.co, us.aws.cdn.hf.co
# Installs into $STUDIO_HOME (default ~/.studio): a venv with Chatterbox (voice) + faster-whisper (checks),
# the Spanish (Spain) reference voice used for cloning, and warms the model caches.
set -euo pipefail
STUDIO_HOME="${STUDIO_HOME:-$HOME/.studio}"
export HF_HOME="$STUDIO_HOME/hf" HF_HUB_DISABLE_XET=1
mkdir -p "$STUDIO_HOME/voices"

command -v ffmpeg >/dev/null || { apt-get update -q && apt-get install -y -q ffmpeg; }
node -e "require('playwright')" 2>/dev/null || { echo "playwright (node) is required"; exit 1; }
python3 -c "import PIL" 2>/dev/null || pip install -q pillow

if [ ! -x "$STUDIO_HOME/venv/bin/python" ]; then
  python3 -m venv "$STUDIO_HOME/venv"
fi
"$STUDIO_HOME/venv/bin/pip" install -q chatterbox-tts faster-whisper num2words "setuptools<81"

# Castilian reference voice: Piper es_ES-davefx (CC0) reads a sentence full of z/c sounds;
# Chatterbox clones its accent and timbre.
REF="$STUDIO_HOME/voices/ref_castellano.wav"
if [ ! -f "$REF" ]; then
  pip install -q piper-tts
  base=https://huggingface.co/rhasspy/piper-voices/resolve/main/es/es_ES/davefx/medium
  curl -sSL -o "$STUDIO_HOME/voices/davefx.onnx" "$base/es_ES-davefx-medium.onnx"
  curl -sSL -o "$STUDIO_HOME/voices/davefx.onnx.json" "$base/es_ES-davefx-medium.onnx.json"
  echo "Hola a todos. Hoy os cuento una curiosidad que seguro que no conocíais. En Zaragoza, en Valencia y en Barcelona, cinco cerezas y doce zapatos. Vosotros ya sabéis que el cielo de Castilla es azul. Venga, vamos a ello." \
    | python3 -m piper -m "$STUDIO_HOME/voices/davefx.onnx" -f "$REF"
fi

# Deeper male reference for deportes/gta6 (owner, 30/11/2026: "más grave y entretenida"): davefx ref, -2 semitones.
[ -f "$STUDIO_HOME/voices/ref_grave.wav" ] || ffmpeg -v error -y -i "$REF" -af "asetrate=22050*0.89,aresample=22050,atempo=1.1236" "$STUDIO_HOME/voices/ref_grave.wav"

# Kids reference voice: Piper es_ES-sharvard female speaker (dataset CC BY 3.0, Univ. of Edinburgh).
KREF="$STUDIO_HOME/voices/ref_infantil.wav"
if [ ! -f "$KREF" ]; then
  pip install -q piper-tts
  base=https://huggingface.co/rhasspy/piper-voices/resolve/main/es/es_ES/sharvard/medium
  curl -sSL -o "$STUDIO_HOME/voices/sharvard.onnx" "$base/es_ES-sharvard-medium.onnx"
  curl -sSL -o "$STUDIO_HOME/voices/sharvard.onnx.json" "$base/es_ES-sharvard-medium.onnx.json"
  echo "¡Hola, peques! Hoy vamos a aprender una cosa muy bonita. ¿Estáis preparados? ¡Venga, vamos a cantar y a jugar juntos! Uno, dos y tres. ¡Qué bien lo hacéis!" \
    | python3 -m piper -m "$STUDIO_HOME/voices/sharvard.onnx" --speaker 1 -f "$KREF"
fi

# Kokoro (Apache-2.0): voice of deportes and gta6 (em_santa) — owner's choice, 2/12/2026.
pip install -q kokoro-onnx soundfile
mkdir -p "$STUDIO_HOME/kokoro"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -f "$STUDIO_HOME/kokoro/$f" ] || curl -sSL -o "$STUDIO_HOME/kokoro/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done

# Warm caches (downloads Chatterbox multilingual + Whisper small once)
"$STUDIO_HOME/venv/bin/python" - <<'EOF'
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from faster_whisper import WhisperModel
ChatterboxMultilingualTTS.from_pretrained(device="cpu"); WhisperModel("small", device="cpu", compute_type="int8")
print("models ready")
EOF
echo "STUDIO READY at $STUDIO_HOME"
