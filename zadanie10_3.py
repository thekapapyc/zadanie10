from PIL import Image, ImageDraw, ImageFont
name = input("Введите имя получателя: ")
filename = "brtd.jpg"
with Image.open(filename) as img:
    img.load()
    font = ImageFont.truetype("arial.ttf", 30)
    draw_text = ImageDraw.Draw(img)

    draw_text.text((img.width // 2 - 100, 15),name + ", поздравляю!", font=font, fill=('green'))

    img.show()
    img.save(name + "brtd2.png")