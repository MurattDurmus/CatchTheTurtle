import turtle
import random

# --- KURULUM ---
pencere = turtle.Screen()
pencere.bgcolor("light blue")
pencere.title("Catcht The Turtle!")
pencere.setup(600, 600)

skor = 0
sure = 15

# Skoru ve Süreyi Yazacak Turtle
yazici = turtle.Turtle()
yazici.hideturtle()
yazici.penup()

# Hedef Kaplumbağa
hedef = turtle.Turtle()
hedef.shape("turtle")
hedef.color("brown")
hedef.shapesize(2, 2)
hedef.penup()

# --- FONKSİYONLAR ---

def arayuzu_guncelle():
    yazici.clear()
    yazici.goto(0, 260)
    yazici.write(f"Skor: {skor}  |  Süre: {sure}", align="center", font=("Arial", 16, "bold"))

def hareket_et():
    if sure > 0:
        hedef.hideturtle()
        # Rastgele koordinatlara git
        x = random.randint(-250, 250)
        y = random.randint(-250, 220)
        hedef.goto(x, y)
        hedef.showturtle()

        # 1 saniye sonra tekrar hareket et (1000 ms)
        pencere.ontimer(hareket_et, 1000)

def tiklama_olayi(x, y):
    global skor
    if sure > 0:
        skor += 1
        arayuzu_guncelle()
        # Görsel geri bildirim (kısa süreli renk değişimi)
        pencere.bgcolor("light green")
        pencere.ontimer(lambda: pencere.bgcolor("light blue"), 100)

def geri_sayim():
    global sure
    if sure > 0:
        sure -= 1
        arayuzu_guncelle()
        pencere.ontimer(geri_sayim, 1000)
    else:
        hedef.hideturtle()
        yazici.goto(0, 0)
        yazici.write("OYUN BİTTİ!", align="center", font=("Arial", 24, "bold"))

# --- OYUNU BAŞLAT ---
hedef.onclick(tiklama_olayi)
arayuzu_guncelle()
hareket_et()
geri_sayim()

pencere.mainloop()