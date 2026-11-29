"""Color grading story "Pagi di SunaRi 3" (pagi bersama keluarga, Family Superior) -> assets/photos/graded/pagi3__*.jpg.
Run: python3 social/grade_pagi3.py"""
from grade_pagi import grade
F = "family-superior-bungalow/"
JOBS = [(F + "01-eksterior-taman.jpg", "pagi3__01-eksterior.jpg", .6),
        (F + "09-lantai-atas-4-kasur.jpg", "pagi3__02-lantai-atas.jpg", .6),
        (F + "05-kamar-bawah-depan.jpg", "pagi3__03-lantai-bawah.jpg", .6),
        (F + "10-lantai-atas-kasur-kettle.jpg", "pagi3__04-kettle.jpg", .6),
        (F + "03-teras-sofa.jpg", "pagi3__05-teras-sofa.jpg", .6),
        (F + "02-teras-samping.jpg", "pagi3__06-teras-samping.jpg", .6),
        ("taman/11-meja-taman-dahan-kamboja.jpg", "pagi3__07-taman.jpg", .7),
        ("taman/09-meja-taman-kamboja-b.jpg", "pagi3__08-taman-b.jpg", .7)]
if __name__ == "__main__":
    for src, out, s in JOBS: grade(src, out, s); print(out)
