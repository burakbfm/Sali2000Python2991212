import play

oyuncu = play.new_circle(
    color="blue",
    x=-200,
    y=-200,
    border_color="red",
    border_width=8
)

@play.when_key_pressed("w","d")
def hareket(tus):
    if tus == "w":
        oyuncu.y += 10 # oyuncu.y = oyuncu.y + 10
    elif tus == "d":
        oyuncu.x += 10 # oyuncu.y = oyuncu.y - 10


play.start_program()