import whisper

model = whisper.load_model("base")
result = model.transcribe("video.mp3")

for segment in result["segments"]:
    print(segment["start"], segment["end"], segment["text"])
