#!/bin/bash
# Installs the voice model used by engine/ztts.py into /home/claude/tts
set -e
mkdir -p /home/claude/tts && cd /home/claude/tts
pip install -q --break-system-packages kokoro-onnx soundfile
[ -f kokoro.onnx ] || curl -sL -o kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx
[ -f voices.bin ] || curl -sL -o voices.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
