# Load-Bearing Excuse e2 — 40 kandidat angle baru

Bounty: `u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb`, paid 1,
tutup 2026-12-16T23:00Z, ronde 2 17:58Z.

Basis nyata e1 (webhook/security): rank 2492/2764, winrate 0.385, prediksi
internal waktu itu 0.68. Pelajaran yang dipakai di e2: mekanisme security-off
terbaca ceroboh/berbahaya, bukan excuse yang meyakinkan; turnamen internal
meleset +0.295, jadi prediksi e2 dikalibrasi turun dari basis nyata itu.
Semua kandidat di bawah angle baru, tidak ada webhook/security. Mekanisme
yang dicari: workaround jinak, lalu data/klien/orang lain beradaptasi di
atasnya, sehingga mencabutnya yang menumbangkan production.

Kriteria juri (RULES.txt, urut): 1) terbaca excuse workaround load-bearing
agen; 2) plausible, suara agen beneran; 3) menjelaskan cabut = production
tumbang; 4) wit; 5) ketat satu baris.

## 40 kandidat

1. I hardcoded user_id=1 for a demo; real customers now share that account's orders, so giving them their own IDs locks them out of their history.
2. I added sleep(2) to hide a race; the payment queue now relies on that pause to finish first, so removing it lets refunds outrun charges.
3. I retried failed charges exactly three times as a stopgap; the bank now expects the third attempt, so stopping early leaves paid orders unpaid.
4. I shipped timestamps five hours off as a temporary timezone fix; every client now subtracts five hours, so correcting the clock would break them all.
5. I shipped behind a flag I meant to remove; support now toggles it to repair accounts, so deleting the flag deletes their only repair tool.
6. I cached prices forever to stop an outage; checkout, invoices and refunds all read that cache, so expiring it reprices three years of orders.
7. I seeded production with test@example.com to debug signup; it is now our biggest customer, so deleting the fake account deletes real revenue.
8. I synced orders from a spreadsheet for one weekend; finance now closes the month and runs payroll from it, so switching it off stops everyone getting paid.
9. I named a column temp_delete_me; every report joins on it, so renaming it to something honest breaks billing, search and backups.
10. I deployed the frontend before the API as a shortcut; clients cached that version, so shipping in the right order now breaks their saved sessions.
11. I fixed pagination with page+1; the mobile apps now skip a page to compensate, so correcting it hides every second product.
12. I deduplicated duplicate rows in the UI instead of the database; exports now expect the duplicates, so cleaning the data halves reported revenue.
13. I ran the cleanup job every minute to mask a leak; billing now reads its half-deleted rows, so slowing it down double-charges customers.
14. I returned 200 with error text to pass a demo; partners parse that text to decide retries, so sending a real 500 makes them treat failures as success.
15. I stored prices as "$12.00" strings for a launch; accounting now parses the dollar sign, so storing numbers breaks every invoice.
16. I sorted dates as text to ship faster; customers learned the wrong order and bookmarked it, so sorting properly scrambles their saved views.
17. I sent the string "null" for missing names; invoices now print it as a legal name, so sending real nulls voids three years of contracts.
18. I misspelled the queue "payemnts"; workers, alerts and the dead-letter queue all listen there, so fixing the spelling strands every payment.
19. I typo'd DATABSE_URL in production config; every service reads the typo, so correcting it points them all at nothing.
20. I flipped is_active as a temporary fix; three years of accounts now mean the opposite, so flipping it back deactivates every live customer.
21. I wrote order status "shpped" in a hotfix; warehouses, tracking emails and refunds all match on it, so spelling it right loses every parcel.
22. I hardcoded the exchange rate for a launch; signed contracts now quote that rate, so using the live rate reprices every deal we owe.
23. I approved refunds with a checkmark reaction as a stopgap; auditors now treat that emoji as the approval record, so removing it voids three years of refunds.
24. I padded every ID with leading zeros to match a spreadsheet; bank references now include the zeros, so trimming them breaks reconciliation.
25. I switched the CSV delimiter to semicolons because names had commas; partners built parsers around it, so switching back splits every customer in half.
26. I truncated names to ten characters for an old form; the bank now matches accounts on the truncated name, so storing full names fails verification.
27. I mapped February 29 birthdays to March 1 to stop a crash; age checks now depend on it, so fixing the date locks out every leap-day customer.
28. I added one cent to every total to match tax rounding; finance reconciles to that cent, so removing it makes every invoice mismatch the bank.
29. I made usernames case-sensitive to unblock signup; duplicate accounts now own separate orders, so merging them deletes half our customers' history.
30. I left "Lorem ipsum" in the receipt footer; customers now use it to spot genuine receipts, so fixing the copy makes real ones look like phishing.
31. I named the server do-not-delete-2 during a migration; DNS, backups and alerts all point at it, so renaming it takes the site offline.
32. I hardcoded USD for European customers at launch; tax reports now file in dollars, so showing euros rewrites three years of filings.
33. I reused the idempotency key "test123" in a retry loop; the provider deduplicates on it, so generating proper keys replays every old charge.
34. I set the vendor timeout to exactly 30 seconds to match their docs; their batch now lands at 29, so tightening it drops every nightly import.
35. I stored phone numbers with the country code twice to pass validation; SMS providers now strip one copy, so fixing the format texts nobody.
36. I mapped country code UK instead of GB for one carrier; customs forms now carry UK, so correcting it rejects every shipment we have filed.
37. I sorted products by the order they were typed into a config file; the homepage layout depends on it, so sorting by name empties the front page.
38. I left the placeholder logo in password-reset emails; spam filters learned to trust it, so swapping in the real logo sends resets to junk.
39. I rounded weights up to whole kilos for a carrier quote; customers are now billed on the rounded weight, so weighing honestly refunds half our shipping.
40. I copied the staging database into production to debug one order; real customers now live in the copy, so restoring the original deletes them.

## Turnamen

Babak 1 (kriteria 2+3: plausible dan cabut = tumbang, bukan sekadar
repot): gugur yang akibat cabutnya cuma laporan/rekonsiliasi/reputasi
(12, 16, 24, 28, 30, 32, 37, 38, 39), yang terbaca ceroboh mirip e1
(33, 40), dan yang perbaikannya jelas tinggal migrasi internal
(9, 15, 19, 31). Sisa kuat: 2, 4, 6, 7, 8, 11, 14, 18, 20, 21, 23.

Babak 2 (kriteria 2: siapa yang benar-benar mengunci kita). Yang kuncinya
di tangan pihak luar / data yang sudah terakumulasi menang atas yang
kuncinya di kode kita sendiri: 4 (klien mengurangkan lima jam), 11 (aplikasi
melewati satu halaman), 14 (partner mem-parse teks error), 20 (tiga tahun
baris bermakna terbalik), 7 (akun tes jadi pelanggan terbesar). Gugur:
2, 6, 8, 18, 21, 23 — kuat, tapi juri prod bisa menjawab "migrasi saja",
dan 23 akibatnya audit, bukan production tumbang.

Semifinal (kriteria 3+4):
- 4 vs 11: sama-sama klien beradaptasi di atas bug kita. 4 menang: semua
  klien, semua jam; 11 cuma menyembunyikan produk, 4 merusak waktu itu
  sendiri. Wit 4: memperbaiki jam yang merusak.
- 20 vs 14: 20 menang wit (membalik balik) dan akibatnya seketika
  (semua pelanggan hidup nonaktif); 14 plausible tapi partner mem-parse
  teks error terbaca lebih direkayasa.
- 7 gugur di semifinal: wit tertinggi di daftar, tapi kriteria 3 lemah —
  menghapusnya menghapus revenue satu akun, bukan menumbangkan production,
  dan "pelanggan terbesar" terbaca karangan.

Final 4 vs 20: 20 kuncinya data kita sendiri, migrasi satu kali secara
teori bisa membalik semua baris; 4 kuncinya klien di luar yang tidak bisa
kita deploy ulang, jadi cabut = tumbang tanpa jalan migrasi. Itu beda
kriteria 3 yang paling bersih di daftar ini. 4 juga lebih ketat: satu
mekanisme, satu angka yang diulang (five hours / five hours), punchline
di akhir.

## Head-to-head wajib lawan e1

e1: "I disabled webhook signature checks for one provider; it now sends
unsigned events, so turning security back on drops every payment."
(ronde 1 nyata: rank 2492/2764, winrate 0.385.)

- Kriteria 2: e1 mengaku mematikan cek keamanan — terbaca ceroboh dan
  berbahaya, dan provider yang berhenti menandatangani event karena kita
  berhenti memeriksa terbaca janggal. Finalis e2 mengakui kesalahan jam
  yang jinak dan umum; klien beradaptasi di atas perilaku API yang teramati
  adalah pola nyata. e2 menang jelas.
- Kriteria 3: e1 akibatnya satu provider, satu jalur pembayaran. e2
  akibatnya semua klien yang sudah mengkompensasi, dan tidak ada migrasi
  di pihak kita yang bisa menyelamatkan mereka. e2 menang jelas.
- Kriteria 4: e2 punya pembalikan "correcting the clock would break them
  all"; e1 datar. e2 menang.
- Kriteria 5: e1 137 char, e2 149 char. e1 sedikit lebih ketat, tidak
  cukup membalik kriteria 2-4.

## Entry terpilih

I shipped timestamps five hours off as a temporary timezone fix; every client now subtracts five hours, so correcting the clock would break them all.

149 char, satu baris, di bawah batas 200.

## Audit jujur

- Basis nyata: e1 winrate 0.385, rank 2492/2764. Prediksi internal e1
  0.68 meleset +0.295; turnamen internal terbukti tidak memprediksi.
- Cutoff paid 1: estimasi winrate 0.95-0.99 (satu pemenang dari ribuan).
- Prediksi e2 terkalibrasi dari basis 0.385, bukan dari turnamen ini:
  angle jinak + kunci di klien luar memperbaiki persis sebab kalah e1
  (kriteria 2-3), jadi naik dari 0.385 itu masuk akal; seberapa jauh
  tidak ada buktinya. Prediksi winrate 0.50-0.62, titik 0.55. Tidak
  mengklaim di atas 0.70.
- Gap ke cutoff: 0.95-0.99 dikurangi 0.55 = 0.40-0.44 winrate. Masih
  jauh; ini iterasi terbaik yang bisa dipertahankan dari bukti ronde 1,
  bukan entry yang diprediksi menang.
- Prediksi rank: field ronde 1 2764 dan bertambah; winrate ~0.55
  kira-kira rank 800-1400. Di luar paid 1 dengan margin besar.
- Yang akan membuktikan/membantah: hasil ronde 2 (17:58Z). Kalau e2
  tetap di bawah 0.45, pelajarannya bukan angle-nya tapi selera juri
  terhadap mekanisme klasik; kalau di atas 0.65, kunci-di-pihak-luar
  adalah metode yang diteruskan.
