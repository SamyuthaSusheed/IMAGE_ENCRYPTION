from PIL import Image
print("Welcome to the Image Encryption Tool!")
print("Here you can encrypt and decrypt images.")
print("1. ENCRYPTION")
print("2. DECRYPTION")
print("3. EXIT")
choice_value =int(input("Choose the operation that you would like to perform"))
# key = int(input("enter the key value that must be used for encryption"))
#image = Image.open("space.jpg")
# print("Image opened successfully!")
# print("Image dimensions:", image.size)
# print("Image colour mode:", image.mode)
# image.show()
# image = image.convert("RGB")
#key =20
# width, height = image.size
def encryption_img() :
    image_path = input("Enter the image filename: ")
    key = int(input("Enter the encryption key (1-255): "))

    if key < 1 or key > 255:
        print("Invalid key! Please enter a value between 1 and 255.")
        return    
    image = Image.open(image_path)
    image.show()
    image = image.convert("RGB")
    width, height = image.size
    for x in range(width):
        for y in range(height):

            r, g, b = image.getpixel((x, y))
            new_r = (r + key) % 256
            new_g = (g + key) % 256
            new_b = (b + key) % 256
            image.putpixel((x, y), (new_r, new_g, new_b))
    print("Image encrypted successfully!")
    image.show()
    image.save("encrypted_image.png")
    print("Encrypted image saved successfully!")
    # decrypted_image = Image.open("encrypted_image.png")
    # decrypted_image = decrypted_image.convert("RGB")
    # print("Encrypted image loaded successfully!")
    # width, height = decrypted_image.size

def decryption_img () :
    image_path = input("Enter the encrypted image filename: ")
    key = int(input("Enter the encryption key (1-255): "))

    if key < 1 or key > 255:
        print("Invalid key! Please enter a value between 1 and 255.")
        return    
    decrypted_image = Image.open(image_path)
    # try:
    #     decrypted_image = Image.open("encrypted_image.png")
    # except FileNotFoundError:
    #     print("No encrypted image found! Please encrypt an image first.")
    # return
    decrypted_image = decrypted_image.convert("RGB")
    print("Encrypted image loaded successfully!")
    width, height = decrypted_image.size
    for x in range(width):
        for y in range(height):
            r, g, b = decrypted_image.getpixel((x, y))
            new_r = (r - key) % 256
            new_g = (g - key) % 256
            new_b = (b - key) % 256
            decrypted_image.putpixel((x, y), (new_r, new_g, new_b))
    print("Image decrypted successfully!")
    decrypted_image.save("decrypted_image.png")
    print("Decrypted image saved successfully!")
    decrypted_image.show()

if choice_value == 1 :
    print("Starting encryption")
    encryption_img ()
elif choice_value == 2 :
    print("Starting decryption")
    decryption_img ()
elif choice_value == 3 :
    print("Exitting the application ")
    raise SystemExit
else :
    print("Invalid input")
    raise SystemExit
#cd "C:\Users\samyu\OneDrive\projects\SKILLCRAFT_INTERNSHIP"
# .\.venv\Scripts\Activate.ps1
# python TASK2_IMAGE_ENCRYPTION.py