#!/bin/bash
# Tek seferlik kurulum (yaklasik 6 GB). Python 3.11+, Node 20+, ffmpeg ve Playwright Chromium gerekir.
set -e; cd "$(dirname "$0")"
[ -d node_modules/three ] || npm install --silent
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip -q install -r requirements.txt
indir() { mkdir -p "$(dirname "$2")"; [ -s "$2" ] || { curl -fL --retry 3 -o "$2.parca" "$1" && mv "$2.parca" "$2"; }; }
H=https://huggingface.co; T=$H/onnx-community/chatterbox-multilingual-ONNX/resolve/main; A=$H/mobiuslabsgmbh/faster-whisper-large-v3-turbo/resolve/main
for f in speech_encoder embed_tokens language_model conditional_decoder; do indir $T/onnx/$f.onnx .models/tts/$f.onnx; indir $T/onnx/$f.onnx_data .models/tts/$f.onnx_data; done
indir $T/tokenizer.json .models/tts/tokenizer.json
for f in config.json model.bin preprocessor_config.json tokenizer.json vocabulary.json; do indir $A/$f .models/asr/$f; done
.venv/bin/python pipeline/varlik.py esitle; echo "Kurulum tamam."
