# Panduan Upload ke GitHub

Berikut adalah langkah-langkah untuk mengunggah proyek **Procedural Story Generator** Anda ke GitHub.

## Prasyarat
Pastikan Anda sudah memiliki akun GitHub dan Git sudah terinstal di komputer Anda.

## Langkah 1: Buat Repository Baru di GitHub
1.  Buka [GitHub.com](https://github.com) dan login.
2.  Klik tombol **+** di pojok kanan atas, lalu pilih **New repository**.
3.  Isi **Repository name** (contoh: `procedural-story-generator`).
4.  Pilih **Public** atau **Private** sesuai keinginan.
5.  **JANGAN** centang "Add a README file", ".gitignore", atau "license" (karena kita akan mengimpor kode yang sudah ada).
6.  Klik **Create repository**.
7.  Salin URL repository Anda (akan terlihat seperti: `https://github.com/USERNAME/procedural-story-generator.git`).

## Langkah 2: Inisialisasi Git di Komputer Lokal
Buka terminal (Command Prompt atau PowerShell) di folder proyek Anda:
`d:\ccdp\challenge-ccdp-master\Targaryen_TUBES_CCDP`

Jalankan perintah berikut satu per satu:

1.  **Inisialisasi Git**:
    ```bash
    git init
    ```

2.  **Tambahkan semua file ke staging area**:
    ```bash
    git add .
    ```
    *(Perintah ini akan menambahkan semua file kecuali yang ada di `.gitignore`)*

3.  **Buat commit pertama**:
    ```bash
    git commit -m "Initial commit: Upload Procedural Story Generator"
    ```

4.  **Ubah nama branch utama menjadi `main` (jika belum)**:
    ```bash
    git branch -M main
    ```

## Langkah 3: Hubungkan dan Upload ke GitHub
Gantikan `URL_REPOSITORY_ANDA` dengan URL yang Anda salin di Langkah 1.

1.  **Hubungkan ke repository GitHub**:
    ```bash
    git remote add origin URL_REPOSITORY_ANDA
    ```

2.  **Upload (Push) kode Anda**:
    ```bash
    git push -u origin main
    ```

## Selesai!
Sekarang kode Anda sudah ada di GitHub. Anda bisa merefresh halaman repository di browser untuk melihat hasilnya.
