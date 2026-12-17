# Praktikum 11 — Pemodelan Graf (Adjacency Matrix & List) dan Traversal BFS/DFS

## Identitas Mahasiswa

| | |
|---|---|
| **Nama** | Sutrisno Gande |
| **NIM** | 250403010013 |
| **Kelas** | A |




## Hasil Eksekusi Program

```
python praktikum_11.py
```
> **Screenshot eksekusi program:** 
> `![Output program]![alt text](image.png)

## Hasil Unittest

```
python -m unittest test_praktikum_11.py -v
```


> **Screenshot unittest:** 
> `![Output unittest]![alt text](image-1.png)

## Jawaban Pertanyaan Analisis

### Analisis 1 — Pola simetri Adjacency Matrix

Pada graf **tak berarah (undirected)**, matriks bersifat **simetris terhadap
diagonal utama**: `matrix[i][j] == matrix[j][i]` untuk semua `i, j`. Hal ini
terlihat pada hasil cetakan, misalnya sisi (0, 1) mengisi `matrix[0][1]` dan
`matrix[1][0]` sekaligus. Penyebabnya adalah `add_edge()` menulis dua sel
(`matrix[u][v]` dan `matrix[v][u]`) karena sisi tak berarah dapat dilalui
dua arah. Diagonal utama bernilai 0 karena tidak ada *self-loop*.

Jika `directed=True`, `add_edge(u, v)` hanya mengisi `matrix[u][v]`. Sisi
(u → v) tidak otomatis berarti ada (v → u), sehingga **simetri hilang**:
`matrix[u][v] = 1` tetapi `matrix[v][u]` tetap 0 (kecuali ada sisi balik yang
ditambahkan terpisah). Matriks berarah umumnya hanya terisi satu sisi dari
diagonal untuk tiap pasangan sisi searah, dan jumlah sel bernilai non-nol
sama dengan jumlah sisi (bukan dua kali jumlah sisi).

### Analisis 2 — Mengapa `visited.add(neighbor)` saat enqueue, bukan dequeue

Jika penandaan dilakukan saat **dequeue**, simpul yang sudah masuk antrean
tetapi belum dikeluarkan masih dianggap "belum dikunjungi". Simpul lain yang
bertetangga dengannya dapat memasukkannya ke antrean **berulang kali**.
Akibatnya:

1. Simpul yang sama muncul **duplikat** di antrean dan diproses lebih dari
   sekali (hasil traversal ganda).
2. Antrean membengkak dan kerja algoritma membesar melebihi `O(V + E)`.
3. Pada graf bersiklus, risiko pengulangan berlebih/tidak efisien meningkat.

Contoh pada graf rute: Surabaya dan Blitar sama-sama bertetangga dengan simpul
lain yang akhirnya menuju Kediri. Tanpa penandaan saat enqueue, Kediri bisa
masuk antrean dua kali (dari Blitar dan dari Mojokerto). Dengan menandai saat
**enqueue**, setiap simpul masuk antrean **tepat satu kali** sehingga
kompleksitas tetap `O(V + E)`, dan juga menjamin urutan level BFS tetap
benar.

### Analisis 3 — BFS menjamin jalur terpendek, DFS tidak

BFS menjelajah **level demi level**: semua simpul berjarak 1 sisi dikunjungi
dahulu, lalu berjarak 2 sisi, dan seterusnya, karena antrean bersifat FIFO.
Sehingga saat `goal` pertama kali ditemukan, simpul itu pasti dicapai lewat
**jumlah sisi minimum**. Dalam `shortest_path_bfs`, jalur `Malang → Blitar →
Kediri` (2 hop) ditemukan sebelum jalur alternatif `Malang → Surabaya →
Mojokerto → Kediri` (3 hop).

DFS menelusuri satu cabang sedalam mungkin (LIFO/rekursi) sebelum mundur.
Simpul `goal` bisa ditemukan lebih dulu lewat cabang panjang. Pada hasil DFS
di atas, Kediri dicapai lewat `Malang → Surabaya → Mojokerto → Kediri`
(3 hop), padahal jalur terpendeknya 2 hop. DFS tidak membandingkan panjang
jalur, sehingga jalur pertama yang ditemukan **tidak dijamin terpendek**.
