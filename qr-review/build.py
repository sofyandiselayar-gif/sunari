"""QR ulasan Google Maps SunaRi. Jalankan: python3 qr-review/build.py && node qr-review/render.js"""
import pathlib, qrcode, qrcode.image.svg

DIR = pathlib.Path(__file__).parent
URL = "https://search.google.com/local/writereview?placeid=ChIJpyDwkM82ui0R7tp8_dvm6Ds"

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, box_size=40, border=4)
qr.add_data(URL)
qr.make(fit=True)
qr.make_image(fill_color="#5A3E31", back_color="white").save(DIR / "qr-ulasan.png")
qr.make_image(image_factory=qrcode.image.svg.SvgPathFillImage).save(DIR / "qr-ulasan.svg")
