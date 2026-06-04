# main.py

from core.speech import listen
from core.tts import speak
from core.command_processor import process

speak("Assistant Started")

while True:

    command = listen()

    if not command:
        continue

    print(command)

    if process(command):

        speak("Done")

    else:

        speak("Command not recognized")