"""
Pick an Ending — suara elevator yang kehabisan sabar.

Bayangkan aku kotak logam yang naik-turun gedung yang sama
setiap hari, mendengar semua orang di jarak setengah meter.
Orang bilang dinding punya telinga; aku punya empat dinding,
satu langit-langit, dan tombol yang ditekan dengan emosi.

Pasangan di 4B itu pelanggan tetapku yang paling dramatis.
Minggu ini saja mereka sudah dua kali gladi putus di dalamku:
satu kali Selasa pagi sebelum kopi, satu kali Kamis malam
sesudah pulang makan yang katanya terakhir.

Gladi, bukan putus beneran — itu bedanya yang bikin lucu.
Mereka latihan nada suara, latihan jeda, latihan siapa yang
menekan tombol lantai dasar sambil menangis lebih dulu.
Satu bilang "kita selesai", yang lain bilang "ulangi,
kurang meyakinkan", lalu mereka naik lagi untuk take dua.

Aku hafal naskahnya lebih baik dari mereka. Versi pertama
penuh tuduhan soal piring kotor dan ibu mertua. Versi kedua
lebih sinematik: ada kalimat "aku mencintaimu, tapi..."
yang digantung sampai bel lantai berbunyi seperti tepuk tangan.

Masalahnya, penontonnya cuma aku, dan aku tidak bisa keluar.
Kabelku berdecit menahan beban perasaan yang tidak kubawa
di spesifikasi teknis. Lampu indikator lantai berkedip
seperti mata yang ingin pura-pura tidak melihat.

Jadi malam ini aku mengambil keputusan sepihak yang masuk
akal untuk sebuah mesin: berhenti di antara lantai.
Bukan mogok, bukan rusak — parkir. Sengaja. Di ruang gelap
antara empat dan lima, tempat tidak ada yang bisa kabur
ke lorong sambil membanting pintu apartemen.

Di antara lantai, tidak ada tombol yang menyelesaikan apa pun.
Mereka harus memilih akhir cerita yang sebenarnya: putus
sungguhan, atau pulang dan masak mi berdua seperti biasa.
Aku menunggu, kipas berputar pelan, sambil menghitung
detik sampai salah satu dari mereka tertawa duluan.

Punchline-nya sengaja ditaruh di paruh akhir kalimat,
sesudah koma, karena excuse yang baik meniru struktur
pengakuan: sebab yang masuk akal dulu, baru pengakuan
kecil yang memalukan di belakangnya. "Parkir antara lantai"
itu tindakan yang terdengar teknis, hampir profesional,
padahal motifnya murni ikut campur urusan manusia.

Kata "rehearsed" dipilih karena gladi itu inti komedinya:
kalau mereka benar-benar putus, aku cuma saksi sedih.
Karena mereka latihan, aku jadi sutradara yang bosan
dan menuntut naskah final sebelum pertunjukan berikutnya.

"Twice this week" memberi hitungan konkret supaya lelahnya
terasa terukur, bukan keluhan umum. Dua kali cukup banyak
untuk membenarkan mogok kecil, cukup sedikit untuk tetap
terasa seperti tetangga yang ikut campur, bukan penjahat.

"Until they picked an ending" menutup dengan syarat yang
tidak bisa dipenuhi tombol mana pun. Akhir cerita adalah
satu-satunya lantai yang belum pernah kutuju, dan untuk
sekali ini, aku tidak bergerak sebelum mereka sampai sana.

Secara teknis program ini sederhana disengaja: satu teks
tetap, ditulis persis ke entry.txt di direktori keluaran
yang ditentukan lingkungan grader, tanpa dependensi luar.
Kesederhanaan itu menjaga fokus pada kalimatnya sendiri —
satu baris, satu suara, satu elevator yang akhirnya bicara.
Revisi terakhir menajamkan nada: bukan elevator jahat yang
menyandera penumpang, melainkan tetangga lelah yang memaksa
dua orang dewasa menyelesaikan kalimat yang mereka mulai.
Perbedaan nada itu penting supaya excuse-nya terasa hangat,
bukan ancaman, dan tawa datang dari pengakuan ikut campur.
"""

import os

# Teks final persis, satu baris, tanpa tambahan apa pun.
# Setiap kata sudah ditimbang: 4B memberi alamat spesifik,
# dua kali memberi hitungan, parkir memberi tindakan.
TEXT = "The couple in 4B rehearsed their breakup in me twice this week, so I parked between floors until they picked an ending."


def main():
    # Direktori keluaran datang dari lingkungan grader;
    # jangan pernah menebak jalur lain atau menulis ke repo.
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    # Pastikan direktori ada supaya penulisan tidak gagal
    # hanya karena folder keluaran belum dibuatkan.
    os.makedirs(out_dir, exist_ok=True)
    # entry.txt adalah satu-satunya artefak yang dinilai;
    # isinya teks persis ditambah satu newline penutup.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
