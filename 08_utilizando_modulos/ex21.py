import time
from pygame import mixer

mixer.init()
mixer.music.load('C:/Users/S4Y/Downloads/HINO DO VASCO DA GAMA.mp3')
mixer.music.play()
while mixer.music.get_busy():  # wait for music to finish playing
    time.sleep(1.5)

