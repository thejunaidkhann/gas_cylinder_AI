from PIL import Image

# Open your original image
img = Image.open("app_icon.png.jpeg").convert("RGBA")

# Resize image
img.thumbnail((256, 256))

# Create ICO file
img.save(
    "app_icon.ico",
    format="ICO",
    sizes=[
        (256, 256),
        (128, 128),
        (64, 64),
        (48, 48),
        (32, 32),
        (16, 16)
    ]
)

print("SUCCESS! app_icon.ico created successfully.")