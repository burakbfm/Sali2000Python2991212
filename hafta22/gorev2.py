# GÖREV 2 | Hazine Toplama Oyunu

# Süre: 15 dakika
# Zorluk: Orta

# Öğrenciden İstenen

# Oyuncu her hazineye ulaştığında puan kazansın.

# 1 - Oyun 0 puanla başlasın.
# 2 - Oyuncu hazineye dokunduğunda puan 1 artsın.
# 3 - Oyuncu başlangıç konumuna dönsün.
# 4 - İki hazine toplandığında oyun kazanılsın.

import play

play.set_backdrop("light blue")

oyuncu = play.new_circle(
    color="blue",
    x=-320,
    y=0,
    radius=25
)

hazine = play.new_box(
    color="green",
    x=320,
    y=0,
    width=50,
    height=50
)

mesaj = play.new_text(
    words = "Hazineyi Bul!",
    x = 0,
    y = 270,
    font_size=30,
    color="black"
)
puan = "0" # string puan değişkeni

skorboard = play.new_text(
    words= puan,
    x = 320,
    y= 270
)


@play.when_key_pressed("d", "a", "w", "s")
def hareket(tus):
    global puan # dışarıda oluşturulan oyun dışı değişkenleri bu içerideki ayrı dünyaya tanıtıyorum.

    if tus == "d":
        oyuncu.x += 10
    elif tus == "a":
        oyuncu.x -= 10
    elif tus == "w":
        oyuncu.y += 10
    elif tus == "s":
        oyuncu.y -= 10

    if oyuncu.is_touching(hazine):
        puan = str(int(puan) + 1) # puan ifadesi string bir ifadedir önce onu int yapar 1 ekleriz sonra tekrar string yapar wordse veririz.
        skorboard.words = puan
        oyuncu.x = -320
        oyuncu.y = 0
        if puan == "2":
            mesaj.words = "Tebrikler Kazandın!"
            mesaj.color = "green"
            mesaj.font_size = 100
            mesaj.y = 0
            hazine.transparency = 0
            skorboard.transparency = 0 # şeffaklık. sıfır yapınca görünmez olur
            oyuncu.transparency = 0


play.start_program()