import play

play.set_backdrop("light blue")

oyuncu = play.new_circle(
    color="blue",
    x=-120,
    y=0,
    radius=25
)

hazine = play.new_box(
    color="green",
    x=120,
    y=0,
    width=50,
    height=50
)

mesaj = play.new_text(
    words = "Hazineyi Bul!",
    x = 0,
    y = 30,
    font_size=30,
    color="black"
)

@play.when_key_pressed("d", "a", "w", "s")
def hareket(tus):

    if tus == "d":
        oyuncu.x += 10
    elif tus == "a":
        oyuncu.x -= 10
    elif tus == "w":
        oyuncu.y += 10
    elif tus == "s":
        oyuncu.y -= 10

    if oyuncu.is_touching(hazine):
        mesaj.words = "Kazandın"
        mesaj.font_size = 150
        mesaj.color= "green"
        mesaj.y = 200


play.start_program()