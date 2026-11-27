# Blok halaman baru (direktori dosen, riset, fakta, FAQ, AoC) untuk build_mock2.py
# Dipisah agar mudah ditinjau; isi disalin apa adanya dari Lampiran B.

DSN = json.loads((D / "dosen.json").read_text(encoding="utf-8"))
KNAME = {"K1": "Arsitektur Islam, Nusantara dan Pusaka",
         "K2": "Mitigasi Bencana dan Arsitektur Tangguh",
         "K3": "Sains, Material dan Kinerja Bangunan",
         "K4": "Urbanisme Regeneratif, Desa-Kota dan Properti",
         "K5": "Socius Design, Desa-Kota dan Komputasi"}
KFLAG = {"K1": "Arsitektur untuk Peradaban", "K2": "Habitat Tropis Tangguh",
         "K3": "Habitat Tropis Tangguh", "K4": "kedua flagship", "K5": "kedua flagship"}


def cek(s):
    return re.sub(r"\[([^\]]{1,40})\]", lambda m: '<span class="cek">' + m.group(1) + "</span>", s)


def dsn_html(d, i):
    sinta = f'<a href="{d["sinta"]}" target="_blank" rel="noopener">SINTA</a>' if d["sinta"] else ""
    ext = sinta + '<a href="#" aria-disabled="true">Scopus</a><a href="#" aria-disabled="true">ORCID</a><a href="#" aria-disabled="true">Google Scholar</a>'
    return f"""<details class="dsn">
<summary><b>{d['name']}</b><i>{d['k']}</i></summary>
<div class="in">
  <p class="k">Kutipan</p>
  <blockquote>&ldquo;{d['quote']}&rdquo;</blockquote>
  <dl class="kv">
    <dt>Peran</dt><dd>{d['role']}</dd>
    <dt>Research area</dt><dd>{d['k']} {KNAME[d['k']]} &middot; {KFLAG[d['k']]}</dd>
    <dt>Pendidikan</dt><dd>{cek(d['edu'])}</dd>
    <dt>Kata kunci</dt><dd>{d['keys']}</dd>
  </dl>
  <p>{cek(d['id'])}</p>
  <p class="en2">{cek(d['en'])}</p>
  <div class="ext">{ext}</div>
</div></details>"""


def dsn_groups():
    out = []
    for k in ["K1", "K2", "K3", "K4", "K5"]:
        rows = [(i, d) for i, d in enumerate(DSN) if d["k"] == k]
        cards = "".join(dsn_html(d, i) for i, d in rows)
        out.append(f"""<section class="sec">
  <h2>{k} &middot; {KNAME[k]}</h2>
  <p class="sub">{KFLAG[k]} &middot; {len(rows)} profil</p>
  {cards}
</section>""")
    return "".join(out)


FAKTA_ROWS = [
    ["Gelar", "S.Ars.", "Ar.", "M.Ars. <span class='cek'>verifikasi</span>"],
    ["Durasi dan SKS", "8 semester, 144 SKS", "2 semester <span class='cek'>verifikasi</span>", "4 semester. Rerata lulus 1,88 tahun"],
    ["Akreditasi nasional", "Unggul sampai 2030", "Baik Sekali sampai 2031", "Baik Sekali"],
    ["Rekognisi internasional", "Program Internasional sejak 2017, LAM Part 1", "KAAB, LAM Malaysia", "Rencana gelar ganda, LAM Part 2"],
    ["Bahasa pengantar", "Indonesia, kelas internasional berbahasa Inggris", "Indonesia", "Indonesia"],
    ["Daya tampung per tahun", "kurang dari 150", "60", "30"],
    ["Keketatan admisi", "lebih dari 1 banding 10", "menunggu data PMB", "menunggu data PMB"],
    ["Biaya kuliah", "lihat halaman Penerimaan", "8.500.000 per semester", "menunggu data PMB"],
    ["Dosen tetap, doktor, guru besar", "36 / 17 / 4 (Sekolah Arsitektur)", "14 dosen, seluruhnya ber-STRA", "13 dosen tetap"],
    ["Jalur khusus", "jalur cepat ke Profesi dan Magister", "studio di 14 mitra", "jalur riset dan jalur studio"],
    ["Fokus riset khas", "dua flagship dan lima research area", "praktik profesi berbasis proyek nyata", "arsitektur Islam dan inklusif"],
    ["Laboratorium dan fasilitas", "4 laboratorium, studio 24 jam, perpustakaan lebih dari 15.000 koleksi", "praktik di biro mitra", "laboratorium kinerja bangunan"],
    ["Proyek nyata untuk mahasiswa", "Architecture of Commons", "magang di AoC dan biro mitra", "tesis berbasis proyek AoC"],
]

FAQ = [
    ("Apa keunggulan riset Sekolah Arsitektur UII dibandingkan kampus lain?",
     "Sekolah Arsitektur Universitas Islam Indonesia memadukan dua flagship yang jarang dimiliki bersamaan, yaitu Arsitektur untuk Peradaban (masjid, pesantren, wakaf, pusaka Islam dan Nusantara) dan Habitat Tropis Tangguh (bangunan dan kampung yang aman dari gempa, banjir, dan panas ekstrem). Irisan keduanya, masjid dan pesantren yang tangguh dan sehat, menjadi fokus khas UII."),
    ("Apakah Program Sarjana Arsitektur UII terakreditasi Unggul?",
     "Ya. Program Sarjana Arsitektur Universitas Islam Indonesia terakreditasi Unggul oleh BAN-PT melalui SK 6762/2025, berlaku sampai 17 Juni 2030."),
    ("Apakah lulusan Program Profesi Arsitek UII diakui internasional?",
     "Program Profesi Arsitek UII memperoleh pengakuan Korea Architectural Accrediting Board (KAAB) untuk periode 2017 sampai 2032 <span class='cek'>verifikasi sertifikat</span> dan validasi Lembaga Arkitek Malaysia sampai 24 November 2027. Seluruh 14 dosennya adalah arsitek teregistrasi pemegang STRA."),
    ("Bisakah saya menempuh Sarjana, Profesi, dan Magister secara berurutan dengan cepat?",
     "Bisa. Sekolah Arsitektur UII menyediakan jalur cepat Sarjana, Profesi, dan Magister dengan pola 4+1+1 tahun <span class='cek'>verifikasi ketentuan terbaru</span>."),
    ("Apakah ada program berbahasa Inggris?",
     "Ya. Program Sarjana Internasional Arsitektur UII berbahasa Inggris dan diselenggarakan sejak 2017, dengan mitra antara lain FSMVU Turki, Hochschule Wismar Jerman, dan jaringan Erasmus+."),
    ("Apakah mahasiswa terlibat dalam proyek nyata?",
     "Ya. Melalui Architecture of Commons, mahasiswa Sarjana pada modul breadth, mata kuliah portofolio, dan tugas akhir, mahasiswa Profesi, dan mahasiswa Magister mengerjakan proyek nyata untuk masjid, pesantren, desa, dan pemerintah daerah di bawah supervisi arsitek ber-STRA. <span class='cek'>tayang setelah AoC resmi berdiri</span>"),
    ("Topik tesis apa yang bisa saya ambil di Magister Arsitektur UII?",
     "Topik tesis mengikuti lima research area, yaitu arsitektur Islam dan pusaka, mitigasi bencana, sains dan kinerja bangunan, urbanisme regeneratif dan desa-kota serta hunian terjangkau, dan socius design dengan AI serta komputasi. Topik di irisan dua flagship, seperti pesantren yang sejuk dan aman gempa, diprioritaskan untuk hibah dan pembimbingan."),
    ("Siapa calon pembimbing untuk riset mitigasi bencana?",
     "Riset mitigasi bencana di Sekolah Arsitektur UII dipimpin Prof. Dr. Ar. Noor Cholis Idham, Guru Besar Arsitektur dan Mitigasi Bencana, bersama Dr. Yulianto Purwono Prihatmaji yang menangani konstruksi kayu dan bambu, dan Dr. Jarwa Prasetya Sih Handoko."),
    ("Kapan Program Doktor Arsitektur UII dibuka?",
     "Program Doktor Arsitektur UII sedang dipersiapkan dengan rencana angkatan pertama pada tahun akademik 2029/2030. <span class='cek'>verifikasi status izin</span>"),
    ("Berapa biaya kuliah di Sekolah Arsitektur UII?",
     "Biaya kuliah per program sedang dilengkapi bersama panitia penerimaan UII. Angka yang sudah berlaku untuk tahun 2026/2027 ada di halaman Penerimaan. <span class='cek'>isi biaya magister dan tautan PMB</span>"),
]

AREA = [
    ("K1", "Arsitektur Islam, Nusantara &amp; Pusaka", "Islamic, Nusantara and Heritage Architecture",
     "Kajian sejarah, teori, dan makna arsitektur Islam dan Nusantara serta konservasi kota pusaka, didukung dokumentasi digital pusaka.",
     "Bagaimana nilai Islam dan kearifan Nusantara membentuk ruang? Bagaimana kawasan pusaka dikelola sebagai ekosistem hidup dan dilindungi dari bencana?",
     "Arif Budi Sholihah, Ph.D.; Dr. Revianto Budi Santosa; Dr.-Ing. Putu Ayu P. Agustiananda; Dr. Ahmad Saifudin Mutaqi",
     "Makna ruang masjid dan rumah Jawa; pusaka perkotaan dan jalan tradisional; tata kelola pusaka; HBIM dan rekonstruksi digital; ketangguhan bangunan pusaka",
     "Situs Candi Kimpulan di kampus UII; kawasan Kotagede, Kudus, Kotabaru; Dewan Warisan Budaya Kota Yogyakarta; Ensiklopedia Arsitektur Islam Indonesia",
     "arsitektur Islam, masjid, arsitektur Nusantara, rumah Jawa, konservasi, kota pusaka, HBIM, Sumbu Filosofi Yogyakarta",
     "SDG 11"),
    ("K2", "Mitigasi Bencana &amp; Arsitektur Tangguh", "Disaster Mitigation and Resilient Architecture",
     "Kajian keselamatan bangunan di negeri rawan bencana, mencakup kerentanan seismik rumah non-engineered, konstruksi kayu dan bambu, keselamatan kebakaran dan evakuasi, serta hunian pascabencana.",
     "Bagaimana rumah, sekolah, masjid, dan pesantren dibuat aman dari gempa dan kebakaran dengan pengetahuan yang dikuasai tukang dan warga?",
     "Prof. Dr. Ar. Noor Cholis Idham; Dr. Yulianto Purwono Prihatmaji; Dr. Jarwa Prasetya Sih Handoko",
     "Penilaian visual cepat kerentanan gempa; sambungan kayu dan bambu vernakular; simulasi evakuasi inklusif; huntara dan relokasi; arsitektur kemanusiaan",
     "Kajian pascagempa Yogyakarta 2006, Palu dan Sigi 2018, relokasi Merapi; jejaring Kyoto University; BPBD dan desa tangguh bencana",
     "mitigasi bencana, rumah tahan gempa, non-engineered, bambu, kayu, evakuasi, hunian sementara, arsitektur kemanusiaan",
     "SDG 11, SDG 13"),
    ("K3", "Sains, Material &amp; Kinerja Bangunan", "Building Science, Materials and Performance",
     "Kajian kinerja bangunan tropis, mencakup kenyamanan termal, ventilasi, pencahayaan, kualitas udara, dan energi, serta material bambu dan sirkular, diuji di laboratorium dan lapangan.",
     "Strategi desain dan material apa yang membuat bangunan tropis sehat, sejuk, dan rendah energi di era panas ekstrem?",
     "Prof. Dr. Ir. Sugini; Aisyah Zakiah, Ph.D.; Johanita Anggia Rini, Ph.D.; Dyah Hendrawati, M.Sc.",
     "Pendinginan pasif dan solar chimney; ventilasi dan bangunan sehat; simulasi energi dan BIPV; bambu rekayasa dan rumah modular; material sirkular",
     "Laboratorium sains dan kinerja bangunan; living lab kampus UII; teaching factory bambu; program Kedaireka rumah bambu modular",
     "kenyamanan termal, ventilasi alami, bangunan hijau, efisiensi energi, bambu, material sirkular, panas ekstrem, bangunan sehat",
     "SDG 3, SDG 7, SDG 12, SDG 13"),
    ("K4", "Urbanisme Regeneratif &amp; Desa-Kota", "Regenerative Urbanism and Desakota",
     "Kajian urbanisme regeneratif, yaitu penataan kota, kampung, dan kawasan desa-kota yang tidak sekadar mengurangi kerusakan tetapi memulihkan ekologi sungai, tanah, air, dan pangan, sekaligus menyediakan hunian terjangkau termasuk berbasis wakaf.",
     "Bagaimana kampung, kota, dan desa-kota ditata ulang tanpa menggusur, memulihkan ekologi, dan menyediakan hunian terjangkau?",
     "Prof. Ar. Ir. Suparwoko, Ph.D.; Ir. Hanif Budiman, Ph.D.; Ir. Fajriyanto, M.T.; Yulia Pratiwi, Ph.D.",
     "Regenerasi kawasan desa-kota dan peri-urban; renaturalisasi kampung bantaran; desa wisata dan rumah adaptif iklim; hunian wakaf; kawasan transit; keadilan iklim kota",
     "Laboratorium lapangan Sungai Code, Gajah Wong, dan Winongo; kawasan desa-kota Sleman dan Bantul; kemitraan pemerintah daerah dan lembaga nirlaba perumahan",
     "urbanisme regeneratif, desa-kota, peri-urban, kampung, permukiman bantaran sungai, hunian terjangkau, wakaf, desa wisata, real estat",
     "SDG 1, SDG 2, SDG 6, SDG 11, SDG 13, SDG 15"),
    ("K5", "Socius Design &amp; Komputasi", "Socius Design, Desakota and Computation",
     "Perpaduan desain sosial dan partisipasi warga dengan data, BIM, AI, dan komputasi, dengan desa-kota sebagai medan utama. Mencakup jejaring sosial, ekonomi informal, pengetahuan warga, urbanisme informal, desain inklusif, dan pedagogi arsitektur.",
     "Bagaimana warga, data, dan teknologi bersama-sama membentuk arsitektur yang adil dan tangguh di kampung dan desa-kota pada era antroposen dan AI?",
     "Prof. Dr.-Ing. Ilya Fadjar Maharika; Wiryono Raharjo, Ph.D.; Dr. Arif Wismadi; Syarifah I. Al Athas, Ph.D.",
     "Socius design dan co-design di desa-kota; urbanisme informal dan tenure; smart kampung dan data warga; AI beretika dalam desain; desain inklusif; pedagogi arsitektur",
     "Studio transdisiplin kampung dan desa-kota; kolaborasi dengan Informatika UII; riset Marie Sklodowska-Curie Actions Uni Eropa",
     "socius design, desa-kota, desain partisipatif, urbanisme informal, BIM, kecerdasan buatan, desain komputasional, desain inklusif, smart kampung",
     "SDG 4, SDG 10, SDG 11"),
]


def area_blocks():
    out = []
    for k, name, en, ring, q, staff, topik, fas, keys, sdg in AREA:
        out.append(f"""<article class="area">
  <div><b>{k}</b><span class="k">{KFLAG[k]}</span></div>
  <div>
    <h3>{name}</h3>
    <p class="en">{en}</p>
    <dl class="kv">
      <dt>Ringkasan</dt><dd>{ring}</dd>
      <dt>Pertanyaan riset</dt><dd>{q}</dd>
      <dt>Fasilitas dan mitra</dt><dd>{fas}</dd>
    </dl>
  </div>
  <div>
    <dl class="kv">
      <dt>Dosen kunci</dt><dd>{staff}</dd>
      <dt>Topik tesis</dt><dd>{topik}</dd>
      <dt>Kata kunci</dt><dd>{keys}</dd>
      <dt>Kontribusi SDGs</dt><dd>{sdg}</dd>
    </dl>
    <p style="margin-top:14px"><a href="#dosen" data-go="dosen" class="k">Lihat profil dosen {k} &rarr;</a></p>
  </div>
</article>""")
    return "".join(out)


akr_page = page("akreditasi", "Reputasi dan Akreditasi", "Beranda / Reputasi dan Akreditasi",
 "Reputasi dan<br>akreditasi",
 "Status ditulis per program, dengan nomor SK dan masa berlaku. Tidak semua jenjang berstatus Unggul, dan halaman ini mengatakannya.",
 f"""
{table("Akreditasi dan rekognisi per program",
       ["Program", "Akreditasi nasional", "Masa berlaku", "Rekognisi internasional"],
       [["Sarjana Arsitektur", "Unggul, BAN-PT SK 6762/2025", "sampai 17 Juni 2030",
         "Program Internasional sejak 2017. Mitra FSMVU Turki dan Hochschule Wismar, jaringan Erasmus+. LAM Malaysia Part 1"],
        ["Program Profesi Arsitek", "Baik Sekali, BAN-PT", "sampai Maret 2031",
         "KAAB 2017 sampai 2032 <span class='cek'>verifikasi sertifikat</span>. LAM Malaysia sampai 24 November 2027"],
        ["Magister Arsitektur", "Baik Sekali, BAN-PT SK 4309/2024", "<span class='cek'>masa berlaku dari arsip SK</span>",
         "Rencana gelar ganda dengan mitra Jerman, Turki, dan Malaysia. LAM Malaysia Part 2"],
        ["Doktor Arsitektur", "dalam persiapan", "angkatan pertama 2029/2030 <span class='cek'>menunggu izin</span>",
         "rencana co-tutelle dengan mitra internasional"]])}
<section class="sec">
  <h2>Yang menopang klaim ini</h2>
  <p class="sub">Tiga hal yang bisa diperiksa sendiri oleh calon mahasiswa.</p>
  <dl class="kv">
    <dt>Profesi</dt><dd>Seluruh 14 dosen Program Profesi Arsitek memegang Surat Tanda Registrasi Arsitek dan menjadi anggota Ikatan Arsitek Indonesia.</dd>
    <dt>Akademik</dt><dd>Program Magister menyediakan jalur riset dan jalur studio, serta jalur cepat Sarjana, Profesi, dan Magister dengan pola 4+1+1 tahun.</dd>
    <dt>Jejaring</dt><dd>Dosen terlibat riset Marie Sklodowska-Curie Actions Uni Eropa di Polandia dan Hongaria, jejaring konstruksi kayu dengan Kyoto University, dan penulisan buku pada penerbit internasional.</dd>
    <dt>Publik</dt><dd>Guru besar dan dosen menjadi anggota Dewan Warisan Budaya Kota Yogyakarta, tim ahli cagar budaya, dan panel akreditasi internasional.</dd>
  </dl>
</section>
<section class="sec">
  <h2>Cara membaca reputasi riset</h2>
  <p class="sub">Sistem pembanding kampus membaca SINTA, Scopus, dan Google Scholar. Karena itu halaman ini menautkan profil resmi, bukan menyalin angka yang cepat usang.</p>
  <ul class="mini">
    <li>Tautan ke laman SINTA program studi dan ke profil SINTA setiap dosen, di halaman direktori.</li>
    <li>Publikasi bereputasi, buku rujukan, dan karya desain berpenghargaan, masing-masing dengan tahun dan tautan DOI.</li>
    <li>Hibah dan kerja sama riset internasional yang sedang berjalan, dengan nama mitra dan periode.</li>
    <li>Angka agregat hanya ditayangkan bila sudah diverifikasi dan diberi tanggal.</li>
  </ul>
</section>
<p class="legal">Sumber angka 13 November 2026, yaitu arsip SK prodi dan laman SINTA. Per 13 November 2026, 17 dari 29 dosen yang tercantum masih ber-h-index Scopus nol dan tujuh dosen belum tercantum di laman prodi. Angka itu ditulis di sini sebagai pekerjaan rumah, bukan klaim keunggulan.
  Setiap halaman program menampilkan logo lembaga yang benar-benar mengakreditasinya, bukan logo seragam.</p>
""")

fakta_page = page("fakta", "Fakta dan Angka", "Beranda / Fakta dan Angka",
 "Lembar fakta<br>pembanding",
 "Kolom yang sama dengan yang biasa dipakai membandingkan kampus. Sel kosong ditandai apa adanya, bukan dikarang.",
 table("Lembar fakta pembanding, diperbarui 23 November 2026",
       ["Butir", "Sarjana", "Profesi Arsitek", "Magister"], FAKTA_ROWS, cls="fee")
 + f"""
<section class="sec">
  <h2>Yang masih kosong</h2>
  <p class="sub">Empat sel sengaja dibiarkan terbuka karena datanya belum ada di arsip prodi. Semua sudah punya pemilik di rencana kerja.</p>
  <dl class="kv">
    <dt>Biaya</dt><dd>Angka sarjana dan profesi berlaku untuk tahun 2026/2027 dan ditulis di halaman <a href="#penerimaan" data-go="penerimaan">Penerimaan</a> dengan dasar hukumnya. Biaya magister menunggu panitia penerimaan.</dd>
    <dt>Keketatan</dt><dd>Dihitung panitia penerimaan UII per gelombang, bukan oleh prodi.</dd>
    <dt>Daya tampung</dt><dd>Angka daya tampung mengikuti kuota resmi tahun berjalan.</dd>
    <dt>Masa berlaku</dt><dd>Masa berlaku SK magister sedang diambil dari arsip.</dd>
  </dl>
</section>
<p class="legal">Angka dosen, laboratorium, dan koleksi perpustakaan bersumber dari Renstra Klaster Arsitektur 2026 sampai 2030. Jumlah dosen perlu dicocokkan ulang setiap semester terhadap SISTER dan PDDikti.</p>
""")

riset_page = page("riset", "Riset", "Beranda / Riset",
 "Riset tiga lapis,<br>dua flagship.",
 "Dua flagship sebagai identitas, lima research area sebagai kapasitas keilmuan, dan kelompok riset dosen sebagai lapis ketiga. Keduanya berakar pada tujuan syariah, memakmurkan bumi dan menjaga jiwa.",
 f"""
<p class="note">Riset Sekolah Arsitektur Universitas Islam Indonesia ditata dalam tiga lapis. Lapis pertama dua flagship sebagai identitas jangka panjang, lapis kedua lima research area sebagai kapasitas keilmuan, lapis ketiga fokus riset kelompok dan individu dosen sesuai peminatan.</p>
<section class="sec">
  <h2>Dua flagship</h2>
  <div class="two">
    <div>
      <p class="k">Flagship 01</p>
      <h3 style="margin:6px 0 8px">Arsitektur untuk Peradaban</h3>
      <p>Mengkaji masjid, pesantren, wakaf, serta kota pusaka Islam dan Nusantara sebagai infrastruktur peradaban yang hemat sumber daya, sehat, inklusif, dan memakmurkan umat. Indonesia, dengan ratusan ribu masjid dan puluhan ribu pesantren, menjadi laboratorium hidupnya.</p>
    </div>
    <div>
      <p class="k">Flagship 02</p>
      <h3 style="margin:6px 0 8px">Habitat Tropis Tangguh</h3>
      <p>Mengkaji bagaimana rumah, kampung, dan kampus di iklim tropis dirancang agar aman dari gempa, banjir, dan panas ekstrem, dengan biaya terjangkau dan pengetahuan yang dimiliki warga.</p>
    </div>
  </div>
</section>
<section class="sec">
  <h2>Irisan prioritas</h2>
  <p class="sub">Kekhasan Sekolah Arsitektur UII ada di pertemuan dua flagship, bukan di salah satunya.</p>
  <ul class="mini">
    <li>Masjid dan pesantren yang tangguh dan sehat.</li>
    <li>Hunian wakaf yang tangguh dan terjangkau.</li>
    <li>Kampung dan desa-kota madani yang tangguh.</li>
    <li>Pusaka yang tangguh terhadap bencana.</li>
  </ul>
</section>
<section class="sec">
  <h2>Lima research area</h2>
  <p class="sub">Setiap area memakai kolom yang sama, sehingga bisa dibandingkan antara satu area dan area lain.</p>
  <div class="areas">{area_blocks()}</div>
</section>
<section class="sec">
  <h2>Tujuh pusat riset, lima area</h2>
  <p class="sub">Nama pusat riset lama dipertahankan sebagai kelompok riset di bawah area. Tidak ada nama yang hilang, dan struktur yang dibaca publik tetap satu.</p>
  {table("Pemetaan pusat riset ke research area",
         ["Pusat riset di situs lama", "Area", "Flagship", "Saran penulisan di web"],
         [["CINAR, Center for Islamic and Nusantara Architecture", "K1", "Arsitektur untuk Peradaban", "Kelompok riset utama K1"],
          ["CIBTech, Center for Innovation and Building Technologies", "K2 dan K3", "Habitat Tropis Tangguh", "Kelompok teknologi bangunan, bambu, dan ketangguhan"],
          ["SUSBEC, Sustainable Built Environment Center", "K3", "Habitat Tropis Tangguh", "Kelompok kinerja bangunan dan lingkungan binaan"],
          ["CENTURY, Center for Urban Rural Studies", "K4", "Habitat Tropis Tangguh", "Kelompok kampung, desa, dan desa-kota"],
          ["CREATE, Center for Real Estate Studies", "K4", "Arsitektur untuk Peradaban", "Kelompok properti dan hunian wakaf"],
          ["CSD, Center for Socius Design", "K5", "kedua flagship", "Kelompok desain sosial dan partisipasi"],
          ["CCA, Center for Computational Architecture", "K5", "Habitat Tropis Tangguh", "Kelompok BIM, AI, dan komputasi"]])}
</section>
<p class="legal">Keanggotaan setiap kelompok dibatasi satu kelompok utama dan satu afiliasi per dosen. Daftar anggota per kelompok menyusul di halaman direktori dosen, bukan di halaman ini.</p>
""")

dosen_page = page("dosen", "Direktori Dosen", "Beranda / Direktori Dosen",
 "Cari pembimbing,<br>bukan sekadar nama.",
 "37 profil dosen dengan narasi keahlian, topik bimbingan, dan tautan profil resmi. Dikelompokkan menurut research area.",
 f"""
<p class="note">Halaman ini menjawab pertanyaan yang paling sering diajukan calon mahasiswa magister dan doktor, yaitu siapa yang bisa membimbing topik tertentu. Setiap profil memuat peran, pendidikan, kata kunci keahlian, narasi, dan tautan profil resmi.</p>
<div class="two" style="margin:26px 0 0">
  <dl class="kv">
    <dt>Dosen</dt><dd>36 dosen Sekolah Arsitektur, termasuk 4 guru besar dan 17 bergelar doktor <span class="cek">verifikasi per semester</span></dd>
    <dt>Latar pendidikan</dt><dd>Jerman, Inggris, Belanda, Jepang, Kanada, Australia, Turki, Siprus Utara, Malaysia, Tiongkok, Filipina, Amerika Serikat</dd>
  </dl>
  <dl class="kv">
    <dt>Direktori</dt><dd>37 profil, termasuk pengajar yang mengampu di lebih dari satu jenjang</dd>
    <dt>Diperbarui</dt><dd>23 November 2026, dari Lampiran A dan laman SINTA 13 November 2026</dd>
  </dl>
</div>
{dsn_groups()}
<p class="legal">Tautan Scopus, ORCID, dan Google Scholar masih bertanda isi pada dokumen sumber dan akan diaktifkan setelah setiap dosen melengkapi ID-nya. Profil bertanda cek memiliki data publik terbatas. Jabatan fungsional perlu dicocokkan dengan SISTER dan PDDikti sebelum tayang. Angka h-index sengaja tidak ditulis, cukup tautan ke profil resmi.</p>
""")

faq_page = page("faq", "Pertanyaan yang Sering Diajukan", "Beranda / FAQ",
 "Pertanyaan calon<br>mahasiswa.",
 "Sepuluh pertanyaan yang benar-benar diajukan, dijawab lengkap dan berdiri sendiri supaya tetap benar bila dikutip sepotong.",
 "".join(f'<div class="faq"><details><summary>{q}</summary><p>{a}</p></details></div>' for q, a in FAQ)
 + f"""
<p class="legal">Jawaban ditulis untuk dibaca tanpa konteks halaman. Setiap angka menyebut dasarnya. Butir bertanda cek menunggu verifikasi unit terkait sebelum tayang.</p>
<div style="margin-top:30px">
  {card("penerimaan", "01", "Biaya dan jadwal", "Angka yang berlaku", "Satu tabel biaya untuk semua jalur, dengan dasar hukumnya.", "Buka penerimaan")}
  {card("fakta", "02", "Bandingkan jenjang", "Lembar fakta", "Gelar, durasi, daya tampung, dan fasilitas dalam satu tabel.", "Buka fakta dan angka")}
  {card("dosen", "03", "Cari pembimbing", "Direktori dosen", "37 profil dengan kata kunci keahlian dan topik bimbingan.", "Buka direktori")}
</div>
""")

commons_page = page("commons", "Architecture of Commons", "Beranda / Architecture of Commons",
 "Pengetahuan kampus,<br>dipakai warga.",
 "Layanan desain, pemberdayaan, pendampingan pembangunan, kajian, dan uji laboratorium. Dikerjakan mahasiswa, disupervisi arsitek ber-STRA.",
 f"""
<div class="two">
  <div>
    <h3>Lima lini layanan</h3>
    <ul class="mini">
      <li>Desain. Rancangan masjid, pesantren, sekolah, dan rumah warga yang layak dan terjangkau.</li>
      <li>Pemberdayaan masyarakat. Pendampingan warga membaca ruang dan merencanakan sendiri.</li>
      <li>Pendampingan pembangunan. Pengawasan teknis dari gambar sampai bangunan berdiri.</li>
      <li>Kajian. Penelitian terapan untuk pemerintah daerah dan lembaga nirlaba.</li>
      <li>Uji laboratorium. Kinerja bangunan, material, dan kenyamanan ruang.</li>
    </ul>
    <p class="note" style="margin-top:16px">Halaman ini menggantikan halaman Design Consultation lama yang hanya berisi formulir dan tiga foto tanpa keterangan.</p>
  </div>
  <div>
    <h3>Siapa yang mengerjakan</h3>
    <dl class="kv">
      <dt>Mahasiswa sarjana</dt><dd>Modul breadth, mata kuliah portofolio, dan tugas akhir.</dd>
      <dt>Mahasiswa profesi</dt><dd>Magang di AoC dan biro mitra.</dd>
      <dt>Mahasiswa magister</dt><dd>Tesis berbasis proyek AoC.</dd>
      <dt>Supervisi</dt><dd>Arsitek ber-STRA, dosen Sekolah Arsitektur UII.</dd>
      <dt>Status</dt><dd><span class="cek">tayang setelah AoC resmi berdiri</span></dd>
    </dl>
  </div>
</div>
<section class="sec">
  <h2>Proyek</h2>
  <p class="sub">Setiap proyek ditayangkan dengan tiga keterangan wajib, yaitu lokasi, tahun, dan pihak yang dibantu. Foto tanpa keterangan tidak ditayangkan.</p>
  {table("Proyek yang sudah berjalan", ["Proyek", "Lokasi", "Tahun", "Keterangan"],
         [["<span class='cek'>isi nama proyek</span>", "<span class='cek'>lokasi</span>", "<span class='cek'>tahun</span>", "<span class='cek'>pihak yang dibantu dan lini layanan</span>"],
          ["<span class='cek'>isi nama proyek</span>", "<span class='cek'>lokasi</span>", "<span class='cek'>tahun</span>", "<span class='cek'>pihak yang dibantu dan lini layanan</span>"]])}
</section>
<p class="legal">Daftar proyek diisi direktur AoC sebelum halaman ini tayang. Sampai itu, tabel di atas sengaja tidak memuat nama proyek yang belum diverifikasi.</p>
""")
