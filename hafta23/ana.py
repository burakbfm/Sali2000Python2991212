import play

oyuncu = play.new_circle(color="blue",x= -250 ,y=0,radius=25)

hazine = play.new_box(color="green",x=250 ,y=0 ,width=50,height=50)

mesaj = play.new_text(words="Puan: 0",x=0 ,y=200 , font_size=30)

puan = 0
oyun_devam = True

@play.when_key_pressed("d", "a", "w", "s","r")
def hareket(tus):
    global puan, oyun_devam
    if tus == "r":
        puan = 0
        oyun_devam =True
        mesaj.words = "Puan: 0"
        mesaj.color = "black"
        mesaj.font_size = 30
        mesaj.y = 200
        oyuncu.show()
        hazine.show()

    if oyun_devam:
        if tus == "d":
            oyuncu.x += 10
        elif tus == "a":
            oyuncu.x -= 10
        elif tus == "w":
            oyuncu.y += 10
        elif tus == "s":
            oyuncu.y -= 10

        if oyuncu.is_touching(hazine):
            puan += 1
            mesaj.words = "Puan: " + str(puan)
            oyuncu.x = -250
            if puan == 3:
                mesaj.words = "KAZANDIN!"
                mesaj.color = "green"
                mesaj.font_size = 75
                mesaj.y = 0
                oyun_devam = False
                oyuncu.hide()
                hazine.hide()
    

    

play.start_program()

# İstenen: Hazine her toplandığında farklı bir konuma geçsin. Önceki hareket ve puan sistemleri çalışmaya devam etsin.