from pathlib import Path

# Cerita pendek untuk animasi.

story = """Di Kota Terbalik, hujan tidak jatuh; ia naik dari selokan, membawa ikan-ikan kecil ke langit. Rara, 9 tahun, menjual payung terbalik di stasiun: orang-orang membukanya seperti mangkuk untuk menangkap ikan, kunci, dan sekali-sekali surat yang belum sempat dikirim.
Ibunya demam di rumah kontrakan dan hanya meminta satu hal: "Bawakan Ibu awan yang dingin."
Sore itu Rara memanjat tiang lampu dengan payung terbesarnya. Hujan naik makin deras. Seekor ikan mas tersangkut, lalu sepatu bayi, lalu awan kecil sebesar bantal yang bergetar ketakutan.
Rara tidak menangkapnya. Ia membuka payungnya lebar-lebar dan berbisik, "Naiklah, nanti turun bersamaku."
Awan itu hinggap. Di rumah, Rara memerasnya perlahan di atas dahi Ibu; airnya dingin, berbau hujan dan daun. Ibu membuka mata dan tersenyum. Di luar, ikan-ikan terus naik, dan untuk pertama kalinya kota itu tampak seperti sedang melepaskan, bukan kehilangan."""

Path("/output/entry.txt").write_text(story, encoding="utf-8")
