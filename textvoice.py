from gtts import gTTS

text = "Hello World this is a practice problem"

tts = gTTS(text=text,lang="en")
tts.save("voice.mp3")

print("saved")
