import whisper
import os

#model = whisper.load_model("large_v2")

audios = os.listdir("audios")
for audio in audios:
    if ("_" in audio):
        number = audio[-3]
        title = audio[-3]
        print(number,title)
#result = model.transcribe(audio = r"C:\RAG Project\audios\sample.mp3",
"""language = "hi",
                                task = "translate",
                                word_timestamp = False
                                )"""




