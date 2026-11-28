"""Color grading story "Pagi di SunaRi 2" (rutinitas pagi di bungalow) -> assets/photos/graded/pagi2__*.jpg.
Memakai grade() dari grade_pagi.py; kekuatan lebih rendah karena foto kamar sudah hangat & cerah.
Run: python3 social/grade_pagi2.py"""
from grade_pagi import grade
JOBS = [("vip-superior-bungalow/04-kamar-tempat-tidur.jpg", "pagi2__01-kamar.jpg", .6),
        ("superior-bungalow/05-kamar-tempat-tidur.jpg", "pagi2__02-pintu-kaca.jpg", .6),
        ("superior-bungalow/03-teras.jpg", "pagi2__03-teras.jpg", .6),
        ("vip-superior-bungalow/06-bathtub-semi-outdoor.jpg", "pagi2__04-bathtub.jpg", .6),
        ("vip-superior-bungalow/07-detail-sabun.jpg", "pagi2__05-sabun.jpg", .6),
        ("taman/08-meja-taman-kamboja-a.jpg", "pagi2__06-taman.jpg", .7),
        ("superior-bungalow/02-eksterior-depan.jpg", "pagi2__07-eksterior.jpg", .6),
        ("vip-superior-bungalow/01-eksterior-a-frame.jpg", "pagi2__08-a-frame.jpg", .6)]
if __name__ == "__main__":
    for src, out, s in JOBS: grade(src, out, s); print(out)
