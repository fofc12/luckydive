"""Transcribe one DSH recording from stdin. No downloads or file writes."""

import io
import json
import re
import sys
import wave

import numpy as np
from faster_whisper import WhisperModel


def transcribe(audio):
    with wave.open(io.BytesIO(audio)) as wav:
        if (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) != (
            16000,
            1,
            2,
        ):
            raise ValueError("Expected a 16 kHz mono PCM16 WAV")
        samples = np.frombuffer(wav.readframes(wav.getnframes()), dtype="<i2")
    model = WhisperModel(
        "base", device="cpu", compute_type="int8", cpu_threads=4, local_files_only=True
    )
    segments, _ = model.transcribe(
        samples.astype("float32") / 32768,
        language="zh",
        beam_size=3,
        vad_filter=True,
        condition_on_previous_text=False,
        initial_prompt="简体中文。记事本、计算器、浏览器、搜索、京东、淘宝、洗衣机。",
        vad_parameters={"min_silence_duration_ms": 400, "speech_pad_ms": 220},
    )
    text = "".join(part.text for part in segments).strip()
    text = re.sub(r"^(打开|启动)(?:计师本|纪事本|计事本)", r"\1记事本", text)
    return {"text": text, "audioSeconds": len(samples) / 16000}


if __name__ == "__main__":
    print(json.dumps(transcribe(sys.stdin.buffer.read())))
