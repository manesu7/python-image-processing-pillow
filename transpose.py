from PIL import Image

image = Image.open("cat-unsplash.jpg")
image_show = Image.show("cat-unsplash.jpg")

image_transpose = image.transpose(Image.Transpose.ROTATE_90)