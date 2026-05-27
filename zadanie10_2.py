from PIL import Image, ImageDraw, ImageFont
spisok = {"День победы": "9mai.jpg", "Праздник всех женщин":"8mart.jpg", "Новый год": "NG.png", "День рождение": "brtd.jpg"}
x = input("Какой сейчас праздник? ")
if x in spisok:
    image = Image.open(spisok[x])
    image.show()
else:
    print("Такой открытки нет")