import time
from threading import Thread, Lock
import sys

lock = Lock()

def animate_text(text, delay=0.1):
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

def sing_lyric(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed)

def sing_song():
    lyrics = [
        ("\n""Hidup banyak drama", 0.08),
        ("Jadiin senjata", 0.13),
        ("Minta barang mama", 0.12),
        ("Buat foya-foya", 0.09),
        ("Ah, ah, ah, ah", 0.23),
        ("Ah, mama papa larang", 0.09),
        ("Malah pulang malam", 0.10),
        ("Kerumah teman", 0.11),
        ("pergi klub malam", 0.10),
        ("Aduh, aduh, ah, kamu suka melawan", 0.09),
        ("Mentang-mentang kamu punya muka menawan", 0.07),
    ]
    
    delays = [0.1, 1.5, 1.7, 1.9, 7.8, 11.7, 14.1, 14.3, 14.7, 16.9, 23.3]
    
    threads = []
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()
    
    for thread in threads:
        thread.join()

if __name__ == "__main__":
    sing_song()