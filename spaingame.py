import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import GoogleTranslator
import random
import time

duration = 3  
sample_rate = 44100

words_by_level = {
  "mudah": ["kucing", "anjing", "apel", "susu", "matahari"],
  "sedang": ["pisang", "sekolah", "teman", "jendela", "kuning"],
  "sulit": ["teknologi", "universitas", "informasi", "pengucapan", "imajinasi"]
}

skor = 0

while True:
    print(f"\n========================")
    print(f"🏆 SKOR KAMU SAAT INI: {skor}")
    print(f"========================")
    
    print("Pilih level kesulitan (Mudah/Sedang/Sulit) atau ketik 'exit' untuk keluar")
    level = input(">>>").lower()
    if level == "exit":
        print("Terima kasih sudah bermain, mas Wahyu! Sampai jumpa!")
        break
    
    if level not in words_by_level:
        print("Level tidak ditemukan. Ketik mudah, sedang, atau sulit ya!")
        continue
        
    word = random.choice(words_by_level[level])
    print(f"\n🎯 Tantangan: Ucapkan kata '{word}' dalam bahasa spanyol")

    print("Bersiap-siap...")
    for i in range(3, 0, -1):
        print(f"{i}...")
        time.sleep(1)
        
    print("🔥 MULAI BICARA SEKARANG! 🔥")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16")
    sd.wait()

    wav.write("output.wav", sample_rate, recording)
    print("Rekaman selesai, memulai pengenalan suara...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="es-ES").lower()
        print("Kamu mengatakan :", text)

        translated = GoogleTranslator(source='id', target='es').translate(word).lower()
        print("🌍 Terjemahan ke bahasa Spanyol:", translated)

        if translated == text:
            print("Wah... Hebat! Jawaban kamu tepat sekali! 🎉")
            skor += 10
        else:
            print("Sayang sekali, jawaban kamu salah... Tapi jangan sedih, tetap rispek! 😉")
            skor -= 5

            if skor < 0:
                print(f"\n❌ GAME OVER! Skor kamu drop di bawah 0 ({skor}).")
                print("Tetap semangat! Silakan jalankan ulang kode untuk mencoba lagi. 💪")
                break

    except sr.UnknownValueError:             
        print("Suara tidak dapat dikenali (Coba bicara lebih dekat/tegas pas aba-aba MULAI)")
    except sr.RequestError as e:             
        print(f"Service error: {e}")
