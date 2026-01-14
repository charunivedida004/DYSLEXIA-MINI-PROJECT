def speak_text_with_piper(text: str, lang_code: str):
&quot;&quot;&quot;Converts text to speech using Piper and plays it.&quot;&quot;&quot;
model_path = LANG_CONFIG[lang_code][&quot;model&quot;]
print(f&quot; Speaking using {lang_code} model: {model_path}&quot;)

voice = PiperVoice.load(model_path)

with io.BytesIO() as wav_buffer:
with wave.open(wav_buffer, &#39;wb&#39;) as wav_file:
wav_file.setnchannels(1)
wav_file.setsampwidth(2)
wav_file.setframerate(22050)
voice.synthesize_wav(text, wav_file)

18

wav_buffer.seek(0)
with wave.open(wav_buffer, &#39;rb&#39;) as wf:
data = wf.readframes(wf.getnframes())
audio_data = np.frombuffer(data, dtype=np.int16)
sd.play(audio_data, samplerate=wf.getframerate())
sd.wait()