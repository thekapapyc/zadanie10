from PIL import Image, ImageDraw, ImageFont
im = Image.open('9mai.jpg')
im_crop = im.crop((10, 10, 300, 400))
im_crop.save('9may.jpg')
im_crop.show()