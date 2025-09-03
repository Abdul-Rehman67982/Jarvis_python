# 
# import pyttsx3

# engine = pyttsx3.init()
# voices = engine.getProperty('voices')

# # Example: choose first male voice (adjust index based on your system)
# engine.setProperty('voice', voices[0].id)

# # Adjust speaking speed and volume for clarity
# engine.setProperty('rate', 150)   # speed (default ~200)
# engine.setProperty('volume', 1.0) # max volume

# engine.say("Hello, I am now speaking in a male voice.")
# engine.runAndWait()

# import pyttsx3

# engine = pyttsx3.init()
# voices = engine.getProperty('voices')

# # Try different indexes until you find a polite-sounding male
# engine.setProperty('voice', voices[0].id)  # replace 0 with the right index

# # Make it slower and softer = more polite
# engine.setProperty('rate', 145)   # default ~200
# engine.setProperty('volume', 0.9) # softer than max

# engine.say("Hello, I am your polite assistant. How can I help you today?")
# engine.runAndWait()

import pyttsx3

engine = pyttsx3.init()

# Get available voices
voices = engine.getProperty('voices')

# Print all voices
for i, voice in enumerate(voices):
    print(f"Voice {i}: {voice.name} ({voice.id}) - {voice.languages}")

# Choose a voice (example: 0 = default male, 1 = female on most systems)
engine.setProperty('voice', voices[1].id)

engine.say("Hello, I am your chatbot with a new voice!")
engine.runAndWait()
