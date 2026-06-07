from pygame import *
import sounddevice as sd
import scipy.io.wavfile as wav


fs = 44100
voicefile = "karaokeura.wav"
song = "bulka.mp3"
recording = None
is_recording = False

init()
mixer.init()
mixer.music.set_volume(0.3)
window_size = 1200,600
window = display.set_mode(window_size)
clock = time.Clock()
font.init()
FONT = font.SysFont("Arial", 30)

btn_rect = Rect(500,250, 200, 100)
rect_color = "pink"
btn_text = "Запис" 
def start_voice_record():
    global recording
    recording = sd.rec(int(fs*5), samplerate=fs, channels=1, dtype="int16")
def stop_voice_record():
    global recording
    sd.stop()
    if recording is not None:
        wav.write(voicefile, fs, recording)

def start():
    mixer.music.load(song)
    mixer.music.play()
    voice = mixer.Sound(voicefile)
    voice.play()

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()
        if e.type == MOUSEBUTTONDOWN:
            if btn_rect.collidepoint(e.pos):
                if not is_recording:
                    rect_color = "red"
                    btn_text = "зупинити"
                    is_recording = True
                    mixer.music.load(song)
                    mixer.music.play()
                    start_voice_record()
                else:
                    rect_color = "pink"
                    btn_text = "Запис"
                    is_recording =False
                    stop_voice_record()
                    start()
    window.fill("gray")
    draw.rect(window, rect_color, btn_rect)
    text = FONT.render(btn_text, True, "black")
    window.blit(text, (btn_rect.x +30, btn_rect.y+30))
    display.update()
    clock.tick(30) 
