# Strategi Threads @tmxlab (dikemas kini 24 Nov 2026)

Fail ini panduan untuk setiap post dan balasan. Ikut ini setiap kali tulis atau ubah jadual.

## Data sendiri (23–24 Nov)
- Menang: "soalan untuk yang pernah tempah baju event…" 372 view; tips "tee berat jangan gantung" 188; siri printing 145; "kain kapas kecut" 118.
- Kalah (4–8 view): soalan umum untuk semua orang ("selasa hari paling lambat"), post terlalu rapat (5 sehari).
- Statistik harian automatik: `stats.json` (11:40 malam).

## Jadual: 5 post sehari (mulai 1 Dis)
| Slot | Formula |
|---|---|
| 8:30 pagi | F5 Saat Malaysia (situasi semua orang lalu + soalan baju) |
| 10:30 pagi | Soalan kelompok / pendapat |
| 12:30 tengah hari | Tips masalah + jawapan / ilmu kain |
| 5:00 petang | F2 Pendapat tegas satu ayat / F3 Ilmu orang dalam (istilah + penjelasan) |
| 8:30 malam | Cerita (Hasnan / sejarah pakaian / proses) + soalan penutup |

Audit 30 Nov: post terbaik (1,000–2,000 view) = suara orang dalam, pendapat tegas, ilmu kain, saat Malaysia. 5 post/hari zaman 13–19 Nov = 1K–7K view/hari. Sasaran: ~1,000 view/hari untuk kekal 30K view 30 hari. Tag utama: Fashion Threads.
F1 (keputusan aku + sebab) & F4 (benda kecil dalam kilang) hanya dari fakta Hasnan.
Audit 2 Dis: post yang bagi jawapan/ilmu/pendapat tegas (~228 view) kalahkan soalan kosong (~87). Slot 10:30 paling lemah (57) — eksperimen mula 7 Dis: 10:30 = 'teka dulu' + jawapan dalam reply, atau tips. Elak poll umum dan tag Malaysia Threads untuk topik baju. Log penuh: `AUDIT_LOG.md`.
Audit 4 Dis: 10:30 soalan/poll purata 12 view vs pendapat tegas 197. Eksperimen 7–13 Dis: 10:30 = kenyataan tegas bisnes/brand + 'setuju?'. 17:00 (2 baris ilmu/pendapat, purata 352) kekal format paling kuat.
Audit 7 Dis: 08:30 situasi+tips menang (~190 vs ~30) — guna untuk semua 08:30. Topik bisnes kalah di 10:30 (17–41) walaupun format kenyataan; 10:30 mulai 10 Dis = pendapat tegas pasal PAKAIAN + 'setuju?'. Tag Business Threads dibuang (purata 21); siri malam guna tag Brand Lokal Malaysia / Fashion Threads dan hook kenyataan 2 baris, cerita panjang dalam reply.

## Peraturan post
1. Setiap post WAJIB ada satu `topic_tag` yang spesifik (Usahawan Malaysia, Malaysia Threads, Fashion Threads, Menswear, Streetwear, Behind The Scenes, Brand Lokal Malaysia).
2. Panggil satu kelompok orang, bukan semua orang. Mesti ada sebab untuk reply.
3. Ayat santai, huruf kecil, BM pasar. Tiada ayat "AI", tiada hashtag, tiada emoji berlebihan.
4. Jangan reka cerita, nombor, customer. Jangan dedahkan strategi dalaman.
5. Fokus satu niche: baju, kilang, bisnes pakaian.
8. JANGAN menjual. Tiada "link kat bio", harga, "cuba produk kami". Threads untuk cerita dan perbualan; orang cari brand sendiri melalui profil. (Nasihat pengamal branding, 27 Nov.) Kalau orang tanya nak beli, baru beri link dalam balasan.
9. Mulai 28 Nov: post tidak sebut TMX Factory, kilang kami, atau syarikat. Gaya 'sharing' — cerita, sejarah pakaian, ilmu kain, soalan. Conversion datang dari profil (bio jelas + link + post pin), bukan dari post.
10. Teknik cerita: ayat pertama jadi hook; setiap ayat sambung ayat sebelum; buang cerita sampingan; sambung dengan reply sendiri; tutup dengan soalan.
6. Kelakar boleh, tapi standard.
7. Jangan buka post dengan nama hari ("rabu pagi", "jumaat pagi", "isnin" dll). Terus ke soalan.

## Balas komen (dibuat automatik)
- Komen baru dikumpul ke `inbox.json`; balasan ditulis ke `outbox.json`, dihantar automatik.
- Balas dalam konteks apa yang orang tulis. Pendek, santai, macam Hasnan sendiri.
- Jangan nampak AI: tiada "terima kasih atas komen anda", tiada ayat berbunga, tiada senarai.
- Kalau orang tanya nak beli: tmxlabstore.com atau DM.
- Jangan balas spam/iklan. Komplen serius, soal harga borong/tempahan besar, atau isu sensitif: jangan balas, maklumkan Hasnan.
- Jangan reka fakta (harga, stok, masa siap) yang tak pasti.

## Rutin
- Setiap Isnin: semak `stats.json`, ubah jadual minggu tu ikut post yang menang.
- Hasnan: komen 5 post orang lain dalam community usahawan/fashion sehari (bukan promosi).

## Format engagement (dikemas kini 30 Nov)
Data 23–29 Nov: view ok (sampai 730) tapi hampir tiada like/reply dari orang luar. Post 'sharing' yang lengkap = orang baca, angguk, scroll. Jadi setiap post mesti ada SEBAB untuk reply:
1. Teka dulu: soalan di post utama, jawapan dalam reply sendiri (curiosity gap).
2. Isi tempat kosong: "___ minggu. cerita sikit".
3. Pilihan A/B/C yang lucu: "team kipas / team dalam rumah / team doa je".
4. Kenyataan untuk dibantah: "brand kecil kena viral dulu baru laku. setuju?"
5. Cerita/sejarah mesti tutup dengan soalan peribadi untuk pembaca ("kasut pertama korang beli guna duit sendiri?").
Elak: fakta lengkap tanpa soalan, soalan umum terlalu luas.

## Format siri ala @lamanisgm (mula 5 Dis, slot 8:30 malam, tag Business Threads)
Dibaca 3 Dis: setiap siri 6–8 bahagian, satu topik production untuk owner brand.
1. Post utama: senario sakit owner brand (2–3 ayat pendek) + "cerita penuh di bawah 👇" / emoji 🤔.
2. Senario: ayat pendek berbaris ("sampel cantik. bulk sampai. ...").
3. Punca teknikal sebenar.
4. Nama proses industri (shrinkage test, dye lot, tech pack...).
5. Contoh nombor ("katakan...") — hipotetikal, jelas ditanda.
6. "best kan kalau..." / cara elak.
7. Pengajaran + tagline tetap: "Buat betul dari awal. Baru boleh pergi jauh."
Beza dengan Lamani: tiada CTA/jualan, tiada sebut syarikat, tiada cerita klien rekaan (guna senario umum).
Nota: view setiap siri Lamani ~170–360; kekuatan mereka = konsisten satu niche + perbualan, bukan view per post.

## Suara 'human touch' (dikaji dari carian Threads 'kilang baju' & 'owner brand baju', 3 Dis)
Post engagement tinggi dari owner/kilang Malaysia (cth. 'saya nak designkan sendiri boleh ke' 3.1K like/617 reply; 'jenis kain jersey yang ada di kilang kami, ramai salah faham' 339 like/66 reply; 'harini job x banyak.. kita print baju sendiri lah' 154 like/115 reply):
- Rojak BM-English semula jadi: actually, so, i, korang.
- Singkatan: x (tak), yg, mmg, utk, dgn, harini, sape, roger, kecik.
- Titik-titik '..' untuk jeda, macam bercakap.
- Kelakar sendiri / jujur: 'untuk saiz M tak muat gambar ni', 'kita tak masuk game tu'.
- Emoji sikit: 🥲 😅 😂 🤔 🙋 🤝 (1–2 satu post).
- Gambar kerja sebenar hampir dalam semua post yang menang.
- Tanya pendapat dengan ikhlas.
JANGAN reka cerita peribadi/diari Hasnan (cth. 'harini job x banyak') — guna gaya, bukan peristiwa palsu.

## Campuran topik (3 Dis): bukan semua pasal baju
Gaya penulisan (Lamani + human touch) kekal. Topik dipelbagaikan ke BRAND & BISNES:
- 10:30 = soalan/pendapat bisnes & branding untuk owner brand (tag Business Threads / Usahawan Malaysia).
- 8:30 malam = siri berselang: siri BRAND (logo bukan brand, nama brand, customer pertama, founder muncul, hero product, customer setia, layan complain, target customer, review jujur, konsisten vs viral; tagline 'brand bukan dibina sehari.. tapi boleh rosak dalam sehari 🤝') dan siri PRODUCTION pakaian.
- 8:30 / 12:30 / 5:00 = tips & pendapat pakaian harian (paling kuat dalam data).

## Siri "Komen Industri" (mula 9 Dis, seminggu sekali, slot 8:30 malam, tag Streetwear)
Diilhamkan dari thread @lamanisgm pasal SVG × KRTKL (1.7K views vs biasa ~200–360).
- Buka dengan isu/fenomena semasa dalam dunia brand apparel. Semak berita dulu, jangan reka.
- Sudut orang dalam: belakang kedai (kain, jahitan, sampling, konsistensi), bukan hype.
- Puji dulu, kritik dengan hormat. Banding dengan brand global (Supreme, Stüssy) sebagai ukuran.
- Default: jangan kritik brand lokal yang dinamakan; guna pemerhatian umum.
- Fakta peribadi hanya yang Hasnan bagi (sejak 2010, zaman offset). Tak sebut company, tak jual.
- Penutup: soalan yang mencucuk, berkaitan pengalaman pembaca.

## Storytelling ala Lamani (mula 8 Dis, SETIAP HARI slot 8:30 malam, sampai 31 Dis)
Permintaan Hasnan 7 Dis: konten mesti BERCERITA macam thread @lamanisgm ("Front of House vs Back of House" SVG, "Aku nak jujur...", "jersey World Cup ambil 3 tahun"). Pattern yang dikaji dari Threads (@lamanisgm, @azizulmarhan, #usahawanmalaysia):
1. Hook fakta mengejut / angka / tahun ("1889. dua mesin jahit.", "saham jatuh bawah $1").
2. Cerita berturutan, satu idea satu bahagian, ayat pendek, 4–6 reply.
3. Detik pusingan: masalah → keputusan pelik → hasil.
4. Lensa orang dalam pembuatan pakaian: kain, potong, jahit, QC, kapasiti, komplen customer.
5. Pelajaran untuk owner brand lokal (tanpa menjual, tanpa sebut syarikat).
6. Tutup dengan soalan yang orang senang jawab.
Jenis cerita:
- Kisah brand dunia (Champion, Carhartt, Supreme, Uniqlo, Lacoste, Stüssy, Nike, BAPE, Zara, Muji, Ralph Lauren, Converse, Crocs, Levi's, Patagonia, White Oak). SEMUA fakta/angka mesti disemak dengan web search dulu.
- Komen Industri (Rabu): isu semasa brand lokal, puji dulu, kritik membina.
- "Cerita aku": HANYA fakta Hasnan beri (sejak 2010 zaman offset, sijil kemahiran printing, gelar bidang 'pembuatan pakaian', yang kekal = orang dari dulu bukan instant join, newcomer fikir overhead, fokus marketing & sales). Jangan tambah pengalaman/klien rekaan.
Slot lain (8:30 pagi, 10:30, 12:30, 5:00 ptg) kekal tips/fakta pendek yang menang; audit harian boleh tukar ke storytelling jika slot 8:30 malam meletup.

## Kajian penuh profil @lamanisgm (10 Dis) — macam mana dia capai 259K view dgn 296 follower
- Kekerapan: 1–2 THREAD sehari (3–9 bahagian, Threads tunjuk "1/7"), bukan banyak post pendek.
- Penonton: OWNER brand / bisnes pakaian, bukan pembeli biasa. Topik naik ke tahap model bisnes (capability vs transaction, nilai bila brand diacquire, technical assets, AI dlm production).
- Formula hook (ulang-ulang):
  1. Panggil audiens + nama misteri: "Awak tailor? Pernah dengar nama Kanko?"
  2. Paradoks: "Uniqlo tak ada kilang sendiri. Dengar pelik kan?"
  3. Dari kecik ke besar: "Macam mana Supreme jadi USD2.1 bilion sedangkan asalnya kedai skateboard?"
  4. Aspirasi: "Nak brand kau jadi macam SVG? … Mesti nak kan?"
  5. Berita + soalan: "Saltycustoms kena acquire USD500,000. Kenapa syarikat teknologi nak beli syarikat merchandise?"
  6. Soalan owner: "Kalau ada orang nak acquire brand korang, selain sales & followers, apa lagi dia dapat?"
- Badan: senario 'katakan…' dgn angka andaian; kisah klien bergaya babak & dialog ("Bulan lepas dia wasap… Aku tanya… Dia diam."); KAPITAL / ❌ untuk tekanan sekali-sekala.
- Penutup: soalan refleksi pada owner + tagline tetap.
- Identiti: bio jelas dgn tagline, post pinned perkenalan diri (nama, umur, sejak bila) + kisah klien.
- Isu semasa: cepat ulas berita industri (collab, acquisition, statistik) dalam 1–2 hari, buat sekuel bila isu masih panas.
- Kita guna: hook formula 1–6 untuk cerita malam; kisah klien HANYA bila Hasnan beri cerita sebenar (jangan reka).

## Anatomi thread Lamani (dibedah 10 Dis dari 4 thread penuh: pinned 300 helai saiz lari, Kanko, Bulk Fabric Approval, Supreme)
Satu kepercayaan diulang dalam SEMUA cerita ("bina sistem/keupayaan, bukan jual stok je"). Setiap thread = cerita lain, mesej sama.
Pilih topik: (a) berita/isu industri dlm 48 jam, (b) brand terkenal tapi ambil sudut 'apa brand lokal boleh belajar', (c) kisah klien/masalah sebenar, (d) panggil satu kumpulan ('Awak tailor?', 'Owner bisnes').
Bahagian 1 (BERHENTI SKROL): 2–3 baris je. Soalan/paradoks + nombor spesifik + janji pelajaran ('Ada sesuatu yg brand lokal boleh belajar', 'Cerita penuh di bawah 😔'). JANGAN bagi jawapan.
Bahagian 2 (KENAL DIRI): babak sakit dlm baris pendek bertingkat, satu fakta satu baris. Tutup dgn baris sengat ('Tapi 300 helai itu tetap client yang tanggung.').
Bahagian 3 (KENAPA): dedah mekanisme tersembunyi ala orang dalam ('Itulah masalahnya.' / 'Empat perkara kecil…'). Hujung bahagian = soalan/ketegangan yg tarik ke bahagian seterusnya.
Bahagian 4 (ISTILAH): namakan konsep profesional (Bulk Fabric Approval, size set, grading) = autoriti + benda baru dipelajari.
Bahagian 5 (DUIT): 'Katakan…' angka bulat RM → taruhan jelas.
Bahagian 6 (CERMIN): 'Sekarang cuba tengok brand korang sendiri…' soalan pada pembaca.
Bahagian 7 (TINDAKAN): satu langkah / senarai 3 perkara yg boleh buat minggu ni.
Penutup: tagline tetap. Kita guna: 'kain dulu, baru logo.' (Hasnan boleh tukar).
Gaya: ayat lengkap, tenang, berautoriti; satu ayat satu baris; emoji 0–1 di hook je; 6–8 bahagian, 50–110 patah perkataan sebahagian. Singkatan (x, yg) kurangkan dlm thread panjang supaya senang baca.
Selepas post: balas komen dgn tambah ilmu (bukan 'terima kasih' je).
Contoh siap ikut anatomi: 11 Dis Ralph Lauren, 12 Dis Uniqlo, 13 Dis Carhartt. Audit harian tulis semula thread lain ikut anatomi ni, 2–3 sehari.

## 3 post sehari (keputusan Hasnan 16 Dis, terpakai sampai 2027)
- Slot: 10:30 (roast/banding 'bukan X. itu Y' — format 3,869 view), 12:30 (betulkan salah faham / tips), 17:00 (fakta kain / roast).
- Cerita (thread anatomi Lamani / Komen Industri) 2 kali seminggu sahaja: RABU & AHAD, di slot 12:30. Hari lain tiada thread cerita.
- Slot 08:30 dan 20:30 dimansuhkan.

## 4 post sehari (keputusan Hasnan 18 Dis, ganti '3 post sehari' di atas)
- Slot (DIGANTI 19 Dis, lihat "Data Threads Insights"): 08:30 (situasi Malaysia + tips + soalan, tag Fashion Threads — median 141 view, format pagi paling kuat), 10:30, 12:30, 17:00 (formula sama macam di atas).
- Mula 19 Dis. Slot 20:30 kekal dimansuhkan.

## Format "Hook 100K" (research 18 Dis, ganti post 18 Dis 20:00)
Dari kajian post Threads yang capai 100K+ view (contoh 120K/330K/2.4M) + data sendiri (3,876 view 'kasut mahal dengan tee lusuh'):
1. Tunggang isu panas dalam 48–72 jam (Threads beri ruang lebih pada topik trending). Bidang kita: berita brand/baju lokal.
2. Ayat pertama = NOMBOR spesifik + kejutan, berdiri sendiri sebelum "more" (cth. "RM40 juta dalam 24 jam.").
3. Sudut orang dalam yang orang ramai tak nampak — puji dulu, lepas tu pusing ("respect gila marketing dia. yang buat aku tak senang duduk bukan angka jualan.. tapi ni:"). Hasnan tak suka "sebagai orang production" — jangan guna.
4. Soalan yang ada pihak (bukan soalan kosong) supaya orang berdebat dalam reply.
5. Post utama 3–5 baris; ilmu/anggaran 'katakan…' dalam reply sendiri.
Alternatif bila tiada isu panas: "pendapat tak popular: …" dengan nombor spesifik, atau situasi yang buat orang cakap "ni aku".
Jangan: kritik/tuduh brand yang dinamakan, reka fakta, menjual. Fakta isu WAJIB disemak dari berita.

## Tangga 1 juta (matlamat Hasnan 18 Dis: satu post capai 1,000,000 view dalam 2027)
Naik setangga demi setangga — jangan lompat. Rekod terbaik semasa: 3,876 view (14 Dis, 'kasut mahal dengan tee lusuh').
- Tangga 1: 4K, 5K, 6K, 7K, 8K, 9K, 10K (naik 1K setiap kali)
- Tangga 2: 20K, 30K, 40K, 50K, 60K, 70K, 80K, 90K, 100K (naik 10K)
- Tangga 3: 200K, 300K … 1,000,000 (naik 100K)
Setiap audit harian:
1. Rekod terbaik baharu? Kemas kini baris "Rekod terbaik semasa" di atas dan catat dalam AUDIT_LOG.md.
2. Tangga seterusnya = sasaran minggu ini. Bedah post yang paling hampir (hook, format, topik, masa, isu semasa) dan ulang unsur yang menang dengan topik baharu — jangan salin ayat.
3. Setiap hari sekurang-kurangnya SATU post 'cubaan tangga' ikut format Hook 100K (isu panas 48–72 jam bila ada; kalau tiada, pendapat tak popular dengan nombor spesifik).
4. Bila 3 cubaan berturut-turut tak naik tangga, tukar satu pemboleh ubah sahaja (hook, topik, masa, atau panjang) dan catat hipotesis.

## Data Threads Insights (screenshot Hasnan 19 Dis, 30 hari)
- View naik 44% berbanding bulan lepas, TAPI interaksi (like/reply/repost) jatuh.
- Hampir semua penonton di Malaysia. Umur: 25–34 = 46%, 35–44 = 26%, 18–24 = 16%, 45–54 = 8%.
- Jantina: wanita 43%, lelaki 37%, lain 21%. → Jangan tulis seolah-olah untuk lelaki sahaja ('semua lelaki patut…'). Guna 'orang', 'korang', sudut keluarga (beli baju untuk suami/ayah/anak), unisex.
- Penonton = orang bekerja & ibu bapa muda: topik kerja, keluarga, bajet, raya, beli untuk orang lain.
- Waktu paling aktif (MYT): Isnin 2–5 ptg (13K), Selasa 5–8 mlm (12.9K), Rabu 8–11 mlm (12.7K).
- Slot mulai 20 Dis: 08:30 dipindah ke slot puncak → Isnin 15:00, Selasa 18:30, Rabu 21:00, hari lain 15:00. Slot 10:30, 12:30, 17:00 kekal. (4 post sehari.)
- Interaksi: setiap post tutup dgn soalan yg senang jawab (A atau B / undi / 'setuju?'), bukan soalan terbuka panjang.

## Jadual Jan–Mac 2027 (ditulis 19 Dis atas permintaan Hasnan: "human touch, jangan pelik, yang tak best jangan post")
- 3 post sehari (kualiti > kuantiti): 10:30 roast/banding · 12:30 salah faham/tips (Rabu & Ahad = thread perbincangan 2–3 bahagian) · petang/malam ikut waktu aktif: Isnin 15:00, Selasa 18:30, Rabu 21:00 (masa Ramadan 8 Feb–8 Mac: 22:30, elak terawih), hari lain 17:00.
- Musim: 4 Jan sekolah buka · 6–7 Feb Tahun Baru Cina · 8 Feb awal Ramadan · 9 Mac jangkaan Hari Raya (sahkan bila diumum; laras post 8–10 Mac jika tarikh berubah) · 6–14 Mac cuti penggal.
- Semua post: soalan senang dijawab di hujung, sudut keluarga/kerja, tulis untuk semua jantina, tiada fakta angka yang tak disemak, tiada cerita peribadi rekaan.
- Audit harian boleh tukar post yang kalah 3 hari berturut dan masukkan isu semasa (Komen Industri) bila ada berita sebenar.
- KEMAS KINI 19 Dis 22:50 (arahan Hasnan): jangan topik membosankan (basuh/jemur/keluarga). FOKUS: dunia brand, fashion, custom made, pembuatan pakaian.
  · 10:30 = roast dunia brand ('brand baru launch 20 design sekali.. setuju?') + roast fashion yg kuat.
  · 12:30 = ilmu kilang & custom made (silkscreen vs DTF, sulam ikut jumlah jahitan, sublimation, MOQ, size set, grading, tech pack, lab dip, lot kain, QC, lead time, baju korporat/jersi/event, tempahan raya).
  · petang = dunia brand & fashion (identiti brand, drop, produk teras, harga, unboxing, custom made untuk event, fashion lokal).
  · Rabu & Ahad 12:30 = thread perbincangan brand/fashion.

## Audit @aiz.9m (20 Dis) — model 'hybrid' yg Hasnan suka
Profil: Brand Strategist, ex-CEO GLC, 20+ tahun. 2,793 follower, 191K view terkini; capai 1.0J view dalam 30 hari (16 Okt–14 Nov 2026). Post pinned: perkenalan diri + pengalaman.
Post paling kuat (like/reply):
- 'ramai yg masa sekolah tak pandai, tapi bila kerja paling berjaya. kenapa agaknya eh? 🤔' — 10.5K like, 622 reply.
- 'dulu aku kerja MAS.. "pilot eh?".. ye mat..' (stereotaip + dialog + punchline) — 2K like, 251 reply.
- 'Millennials vs Gen Z bila stress kat kerja' — 578 like. Isu semasa + soalan moral (adik-beradik, masuk campur vs ambil berat) — 493 like, 93 reply.
- Lawak dalaman industri: '"bro tolong buat logo sat.. untuk member pun nak charge?"' 96 like 43 reply; 'nak premium, nak siap esok, bajet RM150. ini bukan brief, ini ujian kehidupan 🤣' 43 like.
- Tips bisnes serius (cash flow, harga, hire attitude) = 9–92 like (bina autoriti, bukan viral). Post English & fakta branding abstrak = paling lemah (3–15 like).
Formula hybrid:
1. Pemerhatian hidup orang Malaysia (universal) dilihat dari kanta kerja sendiri → viral.
2. Lawak dalaman industri dlm format dialog pendek + punchline ('ye mat..', 'ini bukan X, ini Y 🤣').
3. Soalan terbuka yg semua orang boleh jawab: 'kenapa agaknya eh? 🤔', 'korang jenis mana?'.
4. Senarai 'dua jenis orang' / 'jenis 1, jenis 2'.
5. Sekali-sekala tips bisnes yg konkrit (bukan teori abstrak).
6. Suara peribadi 'aku', emoji 😂🤣🤔, BM santai.
Dipakai: 60 post slot petang Jan–Mac 2027 (abstrak 'brand bukan logo', dsb.) diganti dgn post hybrid dunia baju/brand/kilang + kehidupan Malaysia (simpanan: 'hybrid ala aiz.9m'). JANGAN tulis pengalaman peribadi Hasnan yg tak berlaku; guna 'kalau kerja kilang baju, mesti pernah kena..' / 'perasan tak..'.

## Struktur ayat @aiz.9m → 14 pattern TMX LAB (20 Dis, v2)
Pembetulan: post English pendek gaya aforisme dia boleh meletup juga ('You can be the smartest person in the room…' = 5.1K like). Dia menang dengan STRUKTUR, bukan topik.
Mekanik asas dia: satu ayat satu baris • baris 1 = bingkai ('aku perasan', 'ramai ingat', 'aku nak tanya') • badan = benda konkrit (angka RM, nama benda, situasi) • penutup = aforisme 2 klausa ATAU soalan pilihan • emoji hujung baris, 1–2 je.
JANGAN salin frasa dia ('ye mat', 'ujian kehidupan', 'kenapa agaknya eh', 'satu benda pasal rakyat malaysia yang aku tak faham'). Guna struktur, ayat kita sendiri.
| # | Pattern | Rangka |
|---|---|---|
| P1 | Ulangan 3 baris | 'tukar X, tapi Y masih Z' ×3 → satu ayat kesimpulan |
| P2 | Dulu / sekarang | dua baris kontras → twist atau kesimpulan |
| P3 | Senarai hajat | 'nak..' ×4–5 + kekangan mustahil → punchline |
| P4 | Dua harga / dua orang | 'ada A..' 'ada B..' → beza sebenar → soalan |
| P5 | Analogi luar | baju = tayar / rumah / kedai makan → 2 baris → soalan |
| P6 | Mitos dibetulkan | 'ramai ingat..' → 'sebenarnya tak.' → bukti 2 baris → aforisme |
| P7 | Kamus / ayat seram | kutipan ayat customer → maksud sebenar |
| P8 | Babak langkah demi langkah | minggu 1, 2, 3.. / hari 1, 3, 7.. → punchline |
| P9 | Pilihan A/B | dua pilihan dengan angka konkrit → 'jujur' |
| P10 | Experiment SATU | 'sebut SATU..' crowdsource |
| P11 | Senarai watak | '- yang..' ×4 → 'korang watak mana?' |
| P12 | Kira-kira | pecahan kos / kos sekali pakai → soalan |
| P13 | Aforisme 2 baris | 'X buat orang A. Y buat orang B.' (berdiri sendiri) |
| P14 | Kerja tersembunyi | 'nampak biasa je kan?' → senarai yang tak nampak → penutup lembut |
Peraturan: jangan guna pattern sama dua post berturut-turut. Satu post = satu pattern. Topik kekal dunia baju / brand / kilang / custom made.

## Bedah post BRANDING @aiz.9m (20 Dis, 52 post, Sep–Dis 2026) — keutamaan Hasnan
Angka (like/reply/repost):
- 'Sebut SATU Malaysian brand yang underrated. Produk bagus, service bagus, tapi tak ramai kenal.' = 2K / 519 / 438 ← paling kuat. Crowdsource: penonton jadi penyumbang, komen penuh nama brand.
- Pujian + kritik halus logo baru brand sebenar (TYPO: 'overall suka, cuma huruf o terlalu bulat.. aku je ke terlebih tengok?') = 81 / 38.
- Dialog 2 watak, harga sama ('Logo RM3,000. Mamat 1: gila mahal. Mamat 2: dapat apa?') + analogi kereta = 52 / 12.
- Percanggahan customer → punchline ('gambar AI tak nak, photographer mahal, output nak premium. Expectation BMW, bajet Perodua') = 50 / 17.
- 'Customer tak tengok brand melalui logo je. Dia tengok: – cara reply – proposal – staff..' = 36.
- Soalan kontras ('kedai signboard buruk, menu A4 tapi beratur, kedai sebelah cantik tapi kosong. apa buat orang datang balik?') = 12 like / 20 reply.
- PALING LEMAH (1–7 like): ceramah abstrak 'rebranding bukan tukar logo', 'brand ialah apa orang nampak berulang kali'.
Kesimpulan: branding menang bila ada BENDA SEBENAR (nama brand dari penonton, harga RM, watak, situasi kedai) + ruang untuk penonton bercakap. Teori branding kosong = mati.
Pattern branding TMX LAB (dunia baju):
- BR1 Crowdsource 'sebut SATU brand baju lokal yang..' (underrated / setia bukan sebab sale / kain paling sedap / packaging / CS).
- BR2 Dua watak harga sama ('orang A: gila mahal. orang B: kain apa?') → 'harga sama, nampak benda lain'.
- BR3 Senarai hajat bercanggah → punchline 'harapan butik, bajet pasar malam'.
- BR4 'customer kenal brand korang melalui: –..' senarai titik sentuh (DM, parcel, saiz, lepas basuh).
- BR5 Soalan kontras (feed biasa tapi sold out vs photoshoot majalah tapi stok penuh).
- BR6 Kitaran anak panah (sales slow → design baru → sale → ..).
- BR7 Premium palsu vs premium sebenar (kotak emas, jahitan senget).
- BR8 Aforisme 2 baris ('design buat orang follow. kualiti buat orang tag kawan.').
- BR9 Kritik brand sebenar — HANYA bila ada berita/perubahan sebenar yg disahkan web search; puji dulu, kritik satu detail, tutup 'aku je ke?'. Audit harian boleh guna bila ada isu semasa.
Penempatan: 40 post branding (topic_tag 'Branding') ganti 16 post tips rumah/basuh 21–31 Dis + 24 post petang Q1 yang bukan branding.

## Siri "brand 0→pakar" (20 Dis) — permintaan Hasnan: awareness pasal brand, dari orang tak tahu sampai pakar
Konsep beza dari Aiz: Aiz pemerhatian rawak; kita KELAS BERPERINGKAT. 36 post, Isnin/Khamis/Sabtu 12:30, 4 Jan – 27 Mac 2027. Penanda hujung: 'brand 0→pakar · n/36'.
Tahap 0 Kenal (1–7): brand vs logo, logo tak terangkan produk, Nike $35, Uniqlo salah eja, Lacoste buaya, brand = janji, ujian tutup logo.
Tahap 1 Faham (8–15): positioning, target, Muji 'tanpa jenama', harga = mesej, cap dagangan MyIPO 10 thn, Adidas beli 3 jalur dari Karhu, Adidas/Puma adik-beradik, 3 ujian nama.
Tahap 2 Bina (16–24): identiti visual, label leher, hang tag, tone of voice, packaging, brand story, ulangan, warna, crowdsource konsisten.
Tahap 3 Kembang (25–30): Zara ~0.3% iklan, collab, drop terhad, brand extension, lesen (Lacoste–Izod), merch vs brand.
Tahap 4 Pakar (31–36): Gap 2010 tarik balik logo dlm seminggu, Tropicana 2009 jualan -20%, brand equity, OEM, brand architecture, penutup.
Semua fakta disahkan web search 20 Dis (Nike/Oregonian & about.nike.com; Lacoste.com; Wikipedia Karhu/Adidas; NPR/CNN Gap; Uniqlo Wikipedia/SCMP; Muji.eu; Zara RetailGazette; MyIPO gov.uk/Chambers; Tropicana AgEcon/AdAge).

## Data sendiri (stats.json, 19 Dis) — penemuan
- Reach jatuh mendadak sejak 15 Dis: median view/post 116 → 15; harian 1–3.7K → 24–141. Bukan sebab kandungan (format sama), padan dgn tarikh post 15 Dis keluar 3 kali. Perlu: Hasnan padam 2 salinan & semak Account status.
- Follower 25 je. Aiz 2.8K. Pertumbuhan follower perlu tindakan manual (reply bernas di bawah post akaun besar bidang sama).
- Sebelum 15 Dis, slot terbaik 17:00 (median 245) & 08:30 (163); paling lemah 20:30 (63) & 21:00 (34).
- Post ilmu 'benda yg orang tak tahu' (combed cotton 855, cotton 30s bukan 30% 581, ketiak kuning 731) = antara top selepas roast 3.8K → sokong siri brand 0→pakar.
- Post berakhir soalan/'setuju?' median view lebih rendah (46 vs 128) walaupun reply lebih. Peraturan baru: maksimum 1 dari 3 post sehari tutup dgn soalan; selebihnya tutup dgn ayat padu (gaya Aiz).

## KEMASKINI 20 Dis 09:40 — siri "brand 0→pakar" dibesarkan ke 60 post (gantikan versi 36)
Mula HARI INI 20 Dis 15:00 (#1). Dis: 12:30 pada 21,22,23,24,26,28,29,30. Jan–Mac: 12:30 setiap Isnin/Selasa/Khamis/Sabtu (kecuali 9 Mac = post terima kasih raya). #60 penutup 31 Mac 12:30. Penanda 'brand 0→pakar · n/60'. JANGAN ubah susunan/nombor siri ini dalam audit harian.
Tahap 0 Kenal (1–10): brand=perangai, logo tak terangkan produk, Nike $35, wordmark dulu baru simbol, H&M (Hennes='milik dia'), brand=janji, ujian tutup logo, Chuck Taylor jurujual, nama pengasas vs rekaan, persona brand.
Tahap 1 Faham (11–22): positioning, target, harga=mesej, hero product (Dr. Martens 1460 >40% jualan), MyIPO 10 thn, Adidas–Karhu, Dassler, 3 ujian nama, nama inggeris vs melayu, Padini (1971 kilang → 1975 brand), tagline, awareness vs recall.
Tahap 2 Bina (23–38): identiti visual, Levi's red tab 1936, jahitan kuning Dr. Martens, tapak merah Louboutin, kotak oren Hermès (WW2), Tiffany Blue cap dagangan 1998/'1837 Blue', detail signature, kuiz teka brand, label, hang tag, tone, packaging, warna, brand story, ulangan, crowdsource konsisten.
Tahap 3 Kembang (39–49): Zara ~0.3% iklan, collab, Supreme–Barbara Kruger, drop, ambassador, extension, lesen Lacoste–Izod, merch vs brand, Patagonia 'Don't Buy This Jacket' 2011, 'est.', rivet Levi's 1873.
Tahap 4 Pakar (50–60): Burberry trench WW1, Gap 2010, Tropicana 2009, 4 soalan sebelum rebrand, brand equity, first copy curi reputasi, OEM, architecture, balas kritikan, 5 langkah brand kecil, penutup.
Dibuang sebab dah pernah post: Uniqlo salah eja (12 Dis), Lacoste logo dada (14 Dis/30 Nov), Muji (20 Dis 12:30), Ralph Lauren tali leher (11 Dis).
Peraturan soalan di hujung diguna 20 Dis: 43 'setuju?' dibuang supaya maksimum 1 post bersoalan sehari (20 Dis–31 Mac).

## Akaun rujukan struktur (20 Dis) — tiru CARA tulis pasal brand, bukan isi
Senarai: @aiz.9m (brand strategist, 2.8K follower), @faizrazakdesign (brand designer, 1.8K follower, 118K view), @tuanzury (Virtual CFO / corporate, 1.2K follower, 334K view). Ketiga-tiga dalam satu rangkaian (ConnectdX). Audit harian boleh tambah akaun sejenis bila jumpa (akaun pendidikan brand/bisnes BM, BUKAN akaun jual servis design).
Struktur baru dari @faizrazakdesign:
- F1 Perumpamaan berbentuk thread: 'ada satu team lumba, dua driver, kereta sama..' → soalan 'masalah kereta atau driver?' → reply: pengajaran. (kita: 'bayangkan dua kedai baju sebelah-menyebelah..', 9 Jan 17:00)
- F2 Reaksi pada kejadian brand sebenar (cara kedai balas customer) + satu baris English padu ('Don't fight your customer, but shape them.'). HANYA bila ada kejadian sebenar yg disahkan.
- F3 Penutup dwibahasa: isi BM, satu ayat English di hujung.
- F4 Bio terbalik: 'Orang selalu cari saya bila nak rebrand. Jangan klik link bawah ni 👇🏻'.
Struktur baru dari @tuanzury:
- Z1 Tajuk HURUF BESAR baris pertama ('KERJA GILA', 'STRATEGY CUKAI', 'BAPAK MAHAL!').
- Z2 Thread berguna bernombor 1/5 ('BISNES OWNER, APA YG ADA 2027 NI?' = 153 like, 55 repost, 69 share — share/simpan paling tinggi). (kita: 'BRAND OWNER, 5 BENDA NAK SETTLE SEBELUM 2027', 28 Dis 15:00)
- Z3 'ramai tahu X. ramai tahu Y. tapi ramai tak tahu..' — dedah hubungan tersembunyi. (kita: Padini–Vincci–Seed–Brands Outlet 16 Jan; H&M–COS 30 Jan)
- Z4 Kes sebenar klien dgn 'bukan nama sebenar' + keputusan tegas — HANYA dgn kes sebenar dari Hasnan.
- Z5 Kontras 'sebelum ni.. / kali ni..'; Z6 'saya beri contoh:' dgn kira-kira RM; Z7 tutup dgn kata-kata orang terkenal.
Fakta: Padini (1975), Vincci (1981), Miki (1987), Seed (1990) oleh Yong Pang Chaun — thefinance.sg; Brands Outlet melalui anak syarikat Yee Fong Hung — fifthperson; COS = brand portfolio pertama H&M Group — hmgroup.com.

## 21 Dis — JANGAN nampak AI (arahan Hasnan)
- Buang penanda siri 'brand 0→pakar · n/60' dari semua post. Siri dikenal pasti melalui field JSON "siri": "brand0pakar" sahaja, tiada dalam teks. Post penutup tak sebut '60 post'.
- DILARANG dalam teks post: penanda siri/nombor bahagian, simbol anak panah (→), em dash (—), en dash (–) sebagai bullet atau sambung ayat. Guna titik, koma, '-' biasa, atau baris baru.
- Jangan label post macam kursus ('tahap', 'bahagian', 'siri', 'kuliah'). Tulis macam orang biasa bersembang.

## 25 Dis — ROMBAKAN: topik borak harian + tulisan MESTI nampak manusia (arahan Hasnan)
Data: sejak 15 Dis view sehari 42–168 (dulu 1–3.6K). Post branding abstrak 2–17 view. Paling tinggi minggu ni: cerita asal nama brand sebenar (H&M 62, Nike 55).
Topik baru: campur (1) isu/benda yang orang Malaysia TENGAH borak minggu tu (sekolah buka, gaji januari, sale, cuti, viral harian yg selamat), (2) perangai orang Malaysia dgn baju/kasut, (3) cerita asal nama brand sebenar (fakta disemak). Elak politik, jenayah, gangguan seksual, isu agama yg tajam, nama orang biasa.
SEMAK "NAMPAK AI" sebelum simpan setiap post (WAJIB):
- JANGAN tutup dgn kata hikmat 2 baris simetri ('X buat orang A. Y buat orang B.', 'itu bukan X. itu Y.', 'nama boleh buka pintu..'). Tutup dgn reaksi biasa, lawak, atau berhenti je.
- JANGAN pembuka templat: 'ramai ingat..', 'ramai tak tahu..', 'satu benda pasal..', 'fakta..', 'rahsia..', 'sebenarnya tak.'
- JANGAN istilah korporat: identiti, konsisten, persepsi, strategi, nilai, aset, positioning (kecuali dlm lawak).
- JANGAN senarai bernombor/titik bertindih kecuali memang lawak format (pagi raya 7:00/7:30..).
- JANGAN 'setuju?' berulang. Maks 1 post bersoalan sehari.
- BOLEH & GALAK: singkatan biasa (yg, x, mmg, je, la, kot, tu, ni), '..', reaksi (haih, aduh, serius), ayat tak sempurna, panjang pendek tak sama, emoji 0–1.
- Uji: kalau ayat tu boleh keluar dari mulut kawan kat mamak, OK. Kalau bunyi macam slaid seminar, tulis semula.
Dibuat 25 Dis: 43 post 26 Dis–10 Jan ditulis semula (topik borak), 8 cerita brand dikekalkan tapi penutup hikmat dibuang, 26 tajuk Jan–Mac yang ada ≥2 tanda AI ditulis semula, 17 'setuju?' dibuang. Baki: 10:30 roast Jan–Mac masih ada penutup hikmat (cth 'itu bukan percaya. itu berjudi.') — audit harian kemaskan sikit-sikit.

## 25 Dis 23:30 — JADUAL BARU (susun ikut data, atas permintaan Hasnan)
Data slot sebelum 15 Dis (median view): 17:00 = 245 · 08:30 = 163 · 12:30 = 131 · 10:30 = 79 · 20:30 = 63 · 21:00 = 34. Slot 10:30 & 21:00 paling lemah, jadi dibuang.
- Mulai 26 Dis: semua 10:30 → 08:30 (orang scroll pagi sebelum/awal kerja).
- Dis (26–31): 08:30 · 12:30 · 15:00/17:00 (4 sehari kekal).
- Jan–Mac: 08:30 · 12:30 · 17:00 setiap hari, KECUALI Selasa petang 18:30 (Insights: Selasa aktif 5–8pm).
- Ramadan (8 Feb–8 Mac): petang → 22:00 (lepas terawih; 17:00 orang sibuk siap berbuka).
- Susunan jenis: 08:30 = ringan/lawak/borak semasa · 12:30 = cerita asal brand / ilmu (orang baca masa rehat) · petang = perangai baju / soalan (satu soalan sehari je).
Backup posting: :36 pada 8,12,18,22 · :06 pada 15,17,21 · :52 pada 9,12,17,19.

## 25 Dis — BACA TREND & FOKUS (arahan Hasnan)
Prinsip: setiap bulan ada satu tema besar yang semua orang tengah rasa. Kenal pasti, fokus konten ke situ, dan alert Hasnan bila ada trend besar.
Isyarat dari Hasnan (JANGAN tulis dalam post): sales bisnes pakaian perlahan 3 bulan (Okt–Dis 2026). Maksudnya owner bisnes kecil tengah rasa tekanan sama, jadi tema 'ekonomi slow / survive bisnes' ialah topik yang dekat dengan penonton 25–44 thn.
KALENDAR TREND Jan–Mac 2027 (tarikh disemak):
- Disember: sale hujung tahun, cuti sekolah, beli barang sekolah, ekonomi slow, azam tahun baru.
- Januari: sekolah buka 4 Jan, belanja sekolah, gaji januari panjang, bisnes perlahan awal tahun, owner bisnes survive.
- Februari: Tahun Baru Cina 6–7 Feb, Ramadan mula ~8 Feb, bazar ramadan, tempahan baju raya, duit raya, bajet raya ketat.
- Mac: Raya ~9–10 Mac, balik kampung, baju raya sedondon, raya sakan vs raya jimat, 'barai' lepas raya (duit habis, sales slump).
- Sepanjang masa: harga barang naik, sales slow, cara survive bisnes & family.
Cara: ayat borak biasa, kongsi rasa yang sama, tanya cara orang handle. JANGAN beri nasihat kewangan spesifik, JANGAN sebut TMX Factory, JANGAN mengeluh berlebihan.
Radar trend mingguan: tugas setiap Ahad malam imbas trend Malaysia & dunia, kemas kini threads/TREND.md, laras post 7 hari depan (maks 10), dan alert Hasnan.

## 25 Dis 23:45 — PERATURAN TERAS (Hasnan): TREND = PINTU, BRANDING = RUMAH
- Sentiasa tengok data trend (stats.json + web search), tapi JANGAN lari dari branding.
- Topik trending dipakai sebagai cangkuk; isi/penutup mesti sentuh brand, baju, fesyen atau bisnes bila boleh (cth: Rembayung → nama yang orang sanggup tunggu; 'jom mamak' → kategori jadi brand; beg sekolah semua ada brand).
- Campuran sehari (3 post): sekurang-kurangnya 2 post sentuh branding/brand/baju. Post trend tulen (tiada kaitan brand langsung) maks 1 sehari.
- Cerita asal nama brand sebenar kekal format teras (12:30).
