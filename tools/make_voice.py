"""Generate voiceover clips with Kokoro (GitHub-hosted model, no voice-cloning).
Usage: python3 tools/make_voice.py <voice> <out.wav> "text"
Model files expected in /home/claude/voices (download from
github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/)."""
import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/home/claude/voices/kokoro-v1.0.onnx', '/home/claude/voices/voices-v1.0.bin')
voice, out, text = sys.argv[1], sys.argv[2], sys.argv[3]
samples, sr = k.create(text, voice=voice, speed=1.05, lang='en-us')
sf.write(out, samples, sr)
print(out, round(len(samples)/sr, 2), 's')
