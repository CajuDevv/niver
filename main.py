# Instale a biblioteca primeiro:
# pip install qrcode[pil]

import qrcode

# Link que será transformado em QR Code
link = "https://cajudevv.github.io/niver/"

# Cria o QR Code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

qr.add_data(link)
qr.make(fit=True)

# Gera a imagem
img = qr.make_image(fill_color="black", back_color="white")

# Salva a imagem
img.save("qrcode.png")

print("QR Code criado com sucesso!")