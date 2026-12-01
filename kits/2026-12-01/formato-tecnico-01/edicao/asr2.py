import sherpa_onnx, wave, numpy as np, sys
d="sherpa-onnx-whisper-small/"
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+"small-encoder.int8.onnx",decoder=d+"small-decoder.int8.onnx",tokens=d+"small-tokens.txt",language="pt",task="transcribe",num_threads=4)
w=wave.open("narr.wav"); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
for a in [i*2.5 for i in range(21)]:
    b=a+2.5
    s=r.create_stream(); s.accept_waveform(16000,x[int(a*16000):int(b*16000)]); r.decode_stream(s); print(f"{a}-{b}: {s.result.text}")
