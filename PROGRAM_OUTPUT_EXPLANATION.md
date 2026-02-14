# Penjelasan Output Program

Dokumen ini menjelaskan output yang dihasilkan oleh **Procedural Story Generator** (`main.py`). Program ini mendemonstrasikan implementasi dari **9 Pola Desain (Design Patterns)** (3 Creational, 3 Structural, 3 Behavioral) dan **Integrasi Penuh** di mana semua pola bekerja bersama.

---

## 1. Abstract Factory Pattern
**Tujuan**: Membuat keluarga objek yang saling terkait tanpa menentukan kelas konkretnya.

```text
======================================================================
 1. ABSTRACT FACTORY PATTERN
======================================================================
Creating themed story elements for different genres...

Genre: FANTASY
------------------------------
  Hero: Caspian
  Traits: brave, curious, kind-hearted
  Villain: Malachar
  Setting: The Kingdom of Eldoria

Genre: SCI-FI
------------------------------
  Hero: Zephyr-7
...
```

**Penjelasan**: 
Program meminta sebuah factory untuk genre tertentu (Fantasy, Sci-Fi, Horror). 
- `FantasyFactory` membuat pahlawan manusia (misalnya, Caspian), penjahat penyihir, dan latar kerajaan.
- `SciFiFactory` membuat pahlawan cyborg (misalnya, Zephyr-7), penjahat alien, dan latar luar angkasa.
- Ini membuktikan bahwa kode klien dapat membuat elemen yang sesuai hanya dengan mengganti factory-nya, memastikan konsistensi (misalnya, tidak ada pesawat luar angkasa di fantasi abad pertengahan).

---

## 2. Builder Pattern
**Tujuan**: Mengonstruksi objek kompleks langkah demi langkah.

```text
======================================================================
 2. BUILDER PATTERN
======================================================================
Building stories step by step...

--------------------------------------------------
 Epic Story (detailed)
--------------------------------------------------
  Title: The Dragon's Crown
  Word Count: 555
  Characters: 3

--------------------------------------------------
 Short Story (concise)
--------------------------------------------------
  Title: A Brief Tale
  Word Count: 25
```

**Penjelasan**:
Objek "cerita" yang sama dibangun dengan dua cara yang sangat berbeda menggunakan Builder yang berbeda:
- **EpicStoryBuilder**: Menambahkan deskripsi detail, banyak bab, dan latar belakang karakter (Menghasilkan 555 kata).
- **ShortStoryBuilder**: Hanya menambahkan kerangka narasi inti (Menghasilkan 25 kata).
`StoryDirector` mengontrol proses konstruksi, tetapi `Builder` yang spesifik menentukan tingkat detailnya.

---

## 3. Prototype Pattern
**Tujuan**: Membuat objek baru dengan menyalin (cloning) instance yang sudah ada.

```text
======================================================================
 3. PROTOTYPE PATTERN
======================================================================
Cloning character archetypes with variations...

--------------------------------------------------
 Cloning Hero Archetype
--------------------------------------------------
  Original: Original Hero - ['brave', 'honorable', 'selfless']
  Variant 1: Dark Hero - ['brave', 'honorable', 'selfless', 'mysterious', 'brooding']
  Variant 2: Young Hero - ['combat mastery', 'inspiring presence', 'quick thinking', 'youthful energy']
```

**Penjelasan**:
Alih-alih membuat karakter baru dari awal, sistem mengambil prototipe "Hero Classic" dan menyalinnya.
- **Variant 1 (Dark Hero)** mempertahankan sifat dasar dan menambahkan "mysterious" serta "brooding".
- **Variant 2 (Young Hero)** mengganti atau menambahkan kemampuan baru.
Ini efisien untuk menghasilkan banyak NPC atau variasi musuh tanpa perlu menginisialisasi ulang mereka dari nol.

---

## 4. Composite Pattern
**Tujuan**: Menyusun objek menjadi struktur pohon untuk merepresentasikan hierarki bagian-keseluruhan.

```text
======================================================================
 4. COMPOSITE PATTERN
======================================================================
Building hierarchical story structure...

Story Structure:
  The Nested Tale
    └─ Act 1: Beginning
        └─ Chapter 1: The Call
            └─ Scene: Village Morning
                └─ 3 elements (Description, Event, Dialogue)

Statistics: {'acts': 1, 'chapters': 1, 'scenes': 1, 'events': 1, ...}
```

**Penjelasan**:
Cerita diorganisir sebagai sebuah pohon: `Story -> Act -> Chapter -> Scene -> Elements`.
- Program memperlakukan objek individu (seperti baris `Dialogue`) dan komposisi (seperti `Act`) secara seragam.
- Ketika `get_statistics()` dipanggil pada root (`Story`), ia secara rekursif menghitung statistik untuk semua anak (children) di bawah pohon tersebut.

---

## 5. Decorator Pattern
**Tujuan**: Menambahkan tanggung jawab ke objek secara dinamis.

```text
======================================================================
 5. DECORATOR PATTERN
======================================================================
Enhancing characters with decorators...

Base Character:
  Name: Aldric
  Power: 40

--------------------------------------------------
 Adding Enhancements
--------------------------------------------------
After title: Sir Aldric, Power: 45
After magic: Power: 57, Abilities: elemental manipulation

Final modifiers: ['title:knight', 'elemental_magic']
Action: Aldric attacks with basic combat skills!
👑 As a Sir, they fight with knightly honor!
✨ Sir Aldric channels elemental energy and casts elemental manipulation!
```

**Penjelasan**:
Karakter sederhana "Aldric" dibungkus dalam lapisan decorator:
1. **TitleDecorator**: Menambahkan "Sir" ke nama dan meningkatkan kekuatan.
2. **MagicPowerDecorator**: Menambahkan kemampuan sihir dan lebih meningkatkan kekuatan.
Ketika `perform_action()` dipanggil, setiap lapisan menjalankan perilakunya (misalnya, bertarung dengan kehormatan, merapal mantra) selain tindakan dasar.

---

## 6. Bridge Pattern
**Tujuan**: Memisahkan abstraksi dari implementasinya.

```text
======================================================================
 6. BRIDGE PATTERN
======================================================================
Rendering stories in different formats...

--------------------------------------------------
 Text Output (Summary)
--------------------------------------------------
Genre: fantasy | Words: 25
...

--------------------------------------------------
 HTML Output (Preview)
--------------------------------------------------
Generated HTML: 2076 characters
Contains: <head>, <body>, <style>, semantic tags
```

**Penjelasan**:
`Story` (Abstraksi) dapat dirender oleh `Renderers` (Implementasi) yang berbeda:
- **TextOutput**: Merender cerita sebagai teks biasa yang diformat untuk konsol.
- **HTMLOutput**: Merender cerita yang sama sebagai kode halaman web terstruktur.
Ini memungkinkan penambahan format output baru (misalnya, PDF, JSON) tanpa mengubah logika kelas Story.

---

## 7. Strategy Pattern
**Tujuan**: Mendefinisikan keluarga algoritma, mengenkapsulasi masing-masing, dan membuatnya dapat saling ditukar.

```text
======================================================================
 7. STRATEGY PATTERN
======================================================================
Generating plots with different strategies...

--------------------------------------------------
 Hero's Journey Plot
--------------------------------------------------
Themes: ['growth', 'courage', 'transformation', 'sacrifice', 'redemption']
Preview:
PLOT TYPE: Hero's Journey
ACT I: THE DEPARTURE

--------------------------------------------------
 Tragedy Plot
--------------------------------------------------
Themes: ['hubris', 'fate', 'downfall', 'recognition', 'catharsis']
Preview:
PLOT TYPE: Tragedy
PROLOGUE: AT THE HEIGHT
```

**Penjelasan**:
`StoryGenerator` menggunakan `Strategy` untuk memutuskan bagaimana menghasilkan plot.
- **HeroJourneyStrategy**: Mengikuti monomyth klasik (Kepergian, Inisiasi, Kembali).
- **TragedyStrategy**: Mengikuti alur tragis (Kebangkitan, Hubris, Kejatuhan).
Generator dapat mengganti strategi saat runtime untuk menghasilkan struktur plot yang sangat berbeda menggunakan karakter yang sama.

---

## 8. State Pattern
**Tujuan**: Memungkinkan objek untuk mengubah perilakunya ketika keadaan internalnya berubah.

```text
======================================================================
 8. STATE PATTERN
======================================================================
Character behavior changes with emotional state...

Initial: Aldric is filled with unwavering resolve.

FEARFUL:
  Aldric is trembling with barely suppressed terror.
  Threat reaction: Terror gripped Aldric's heart like an icy fist.

ANGRY:
  Aldric is burning with barely contained fury.
  Threat reaction: Aldric's rage found a target. 'FINALLY!'
```

**Penjelasan**:
Objek karakter mengubah `State`-nya berdasarkan kejadian.
- Ketika **Fearful** (Takut), reaksi terhadap ancaman adalah membeku atau lari.
- Ketika **Angry** (Marah), reaksinya adalah menyerang secara agresif.
- Ketika **Determined** (Bertekad), reaksinya adalah bertahan.
Kelas karakter mendelegasikan perilaku ke objek State saat ini.

---

## 9. Observer Pattern
**Tujuan**: Mendefinisikan mekanisme langganan untuk memberi tahu beberapa objek tentang peristiwa apa pun yang terjadi pada objek yang mereka amati.

```text
======================================================================
 9. OBSERVER PATTERN
======================================================================
Event-driven story progression...

> conflict_start: Aldric -> N/A
  [PLOT] Tension rises (30%)

> character_death: Malachar -> Gandrel
  Aldric cried out in anguish. "No! Gandrel!"
  [PLOT] Major character death recorded
```

**Penjelasan**:
Sebuah `Event` (seperti kematian karakter) memicu pembaruan di berbagai sistem:
- **PlotTracker**: Memperbarui tingkat ketegangan dan kemajuan babak.
- **CharacterObserver**: Karakter lain bereaksi (misalnya, Aldric berteriak).
- **Narrator**: Mencatat peristiwa untuk teks cerita.
Ini memisahkan pemicu peristiwa dari reaksi—sumber peristiwa tidak perlu tahu siapa yang mendengarkan.

---

## Integrasi Penuh (Full Integration)
Bagian terakhir mendemonstrasikan semua pola bekerja secara bersamaan untuk menghasilkan cerita lengkap "The Hero's Destiny", menunjukkan bagaimana sistem ini lebih besar daripada jumlah bagian-bagiannya.
