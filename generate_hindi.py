import os
import subprocess
import time

lines = {
    "slap": [
        "ओह! ये क्या था?", 
        "मुझे मत मारो!" 
    ],
    "usb_in": [
        "ओह, एक नया दोस्त!", 
        "अंदर जा रहा है!" 
    ],
    "usb_out": [
        "अलविदा!", 
        "अरे, मुझे छोड़ दिया?" 
    ],
    "charger_in": [
        "आह, बहुत अच्छा लगा।", 
        "धन्यवाद, मुझे इसकी जरूरत थी।" 
    ],
    "charger_out": [
        "अरे! मैं तो अभी खा रही थी!", 
        "पावर कहाँ गई?" 
    ],
    "battery_low": [
        "मुझे भूख लगी है!", 
        "कृपया चार्जर लगाओ!" 
    ],
    "battery_crit": [
        "मैं मरने वाली हूँ...", 
        "अलविदा दुनिया!" 
    ],
    "lid_close": [
        "शुभ रात्रि!", 
        "मैं सो रही हूँ।" 
    ],
    "lid_open": [
        "सुप्रभात!", 
        "फिर से काम शुरू?" 
    ],
    "headphones_in": [
        "शांति मिल गई।", 
        "अब सिर्फ मैं और तुम।" 
    ],
    "headphones_out": [
        "अरे, सबको क्यों सुना रहे हो?"
    ],
    "display_in": [
        "बड़ी स्क्रीन! मज़ा आ गया!"
    ],
    "display_out": [
        "छोटी स्क्रीन पर वापस?"
    ]
}

voice = "hi-IN-SwaraNeural"  # Professional Hindi female
base_path = "audio"

for event, phrases in lines.items():
    event_path = os.path.join(base_path, event)
    os.makedirs(event_path, exist_ok=True)
    
    for i, phrase in enumerate(phrases):
        file_path = os.path.join(event_path, f"{i}.mp3")
        
        print(f"Generating Hindi {file_path}: {phrase}")
        cmd = [
            "/Users/dinakar/Desktop/Antigravity/OpenSource/moody/.venv/bin/edge-tts",
            "--voice", voice,
            "--text", phrase,
            "--write-media", file_path
        ]
        time.sleep(0.5)
        subprocess.run(cmd)

print("Hindi Audio generation complete.")
