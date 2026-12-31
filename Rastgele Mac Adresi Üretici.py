import random

karakterler = "0123456789ABCDEF"
mac_adresi = ""

for i in range(6):
    ikili = random.choice(karakterler) + random.choice(karakterler)
    mac_adresi += ikili + ":"

print("Yeni Rastgele MAC Adresiniz:", mac_adresi[:-1])
