# Changelog

Semua perubahan penting dicatat di sini. Format mengikuti
[Keep a Changelog](https://keepachangelog.com/id/1.1.0/), versi mengikuti
[Semantic Versioning](https://semver.org/lang/id/).

## [0.5.1] - 2027-01-02

### Diperbaiki

- Instruksi instalasi di README menunjuk ke PyPI (`pipx install skilos`), bukan lagi menyatakan paket belum terbit.

## [0.5.0] - 2026-12-30

### Diubah

- Nama proyek menjadi **skilos** (sebelumnya agent-skill-sync):
  repo, modul `skilos.py`, perintah konsol `skilos`, dan nama
  distribusi PyPI `skilos`. Alamat repo lama otomatis redirect.

### Ditambah

- Demo visual `docs/demo.svg` di dua README: keluaran nyata sync lalu
  check, bukan mockup.
- Metadata paket siap PyPI: README paket bahasa Inggris, deskripsi
  Inggris, tautan Changelog. Belum terbit di PyPI.
- `CONTRIBUTING.md` bahasa Inggris: laporan pemakaian pertama lewat
  template issue, perintah tes, aturan tanpa dependensi, dan catatan
  jujur pesan CLI masih bahasa Indonesia.
- Template issue umpan balik bahasa Inggris
  (`.github/ISSUE_TEMPLATE/first-use-feedback.yml`) di samping yang
  bahasa Indonesia, dan label kedua template diganti `question`
  karena label lama tidak ada di repo sehingga tidak akan terpasang.
- Workflow CI GitHub Actions (`.github/workflows/ci.yml`): tes yang
  sama di Python 3.9 sampai 3.13 pada tiap push dan pull request,
  izin token dibatasi `contents: read`.
- Semua tautan repo di README, metadata paket, dan demo diperbarui ke
  username GitHub baru `yiaw`.
- Jalur terbit PyPI disiapkan: workflow `publish.yml` memakai Trusted
  Publishing (OIDC) saat rilis GitHub diterbitkan, tanpa token PyPI
  tersimpan, plus `RELEASING.md` berisi setup pending publisher satu
  kali. Paketnya sendiri belum terbit di PyPI.

## [0.4.0] - 2026-12-16

### Ditambah

- Pin versi: `sources[].pin` di konfigurasi dan `--pin` di mode
  cepat mengunci sumber ke SHA commit penuh 40 karakter. `check` dan
  `status` membandingkan terpasang lawan pin, bukan commit terbaru.
- Hapus file usang: file yang tercatat di state tapi sudah hilang di
  sumber, termasuk skill yang dicabut dari konfigurasi, ikut dihapus
  dan dilaporkan sebagai `dihapus` di diff dan `--dry-run`. File
  buatan pengguna yang tidak tercatat di state tidak pernah disentuh.
- Paket install: `pyproject.toml` dengan perintah konsol
  `skilos`, bisa dipasang dari GitHub lewat pip atau pipx.
  Belum terbit di PyPI.
- `README.en.md`, dokumentasi bahasa Inggris.
- `examples/cek-update.sh`: pembungkus `check` buat cron, diam kalo
  sudah terbaru, mencetak laporan cuma kalo ada update atau error,
  plus bagian "Pantau update otomatis" di README dengan contoh
  crontab harian.

### Diubah

- Semua file satu sumber diunduh dulu sebelum ada yang ditulis atau
  dihapus, jadi unduhan gagal tidak meninggalkan tujuan setengah jadi.

## [0.3.0] - 2026-12-07

### Ditambah

- Mode cepat tanpa file konfigurasi: `--repo pemilik/nama` plus
  `--skill` yang boleh diulang, jalan di `check`, `status`, dan
  `sync`. `--branch`, `--skills-path`, dan `--include-references`
  buat repo sumber yang susunannya beda. Validasi nama dan path sama
  ketatnya dengan mode konfigurasi.
- `GITHUB_TOKEN` opsional dari environment buat menaikkan batas rate
  API GitHub, tidak pernah disimpan tool ini.
- Bagian "Coba semenit, tanpa konfigurasi" di README dengan keluaran
  nyata, biar pengguna pertama lihat hasil sebelum menulis konfigurasi.

## [0.2.0] - 2026-12-07

### Ditambah

- Sinkron folder `references/` tiap skill secara rekursif, daftar file
  diambil dari API GitHub, path dan nama file berbahaya ditolak.
  Diaktifkan per sumber dengan `include_references: true`.
- `sync --dry-run`: diff hash per file (baru, berubah, sama) tanpa
  menulis file atau state apa pun.
- Banyak folder tujuan dalam satu konfigurasi lewat `targets`
  (nama + path), buat menyinkronkan banyak agen atau workspace dalam
  sekali jalan, dengan laporan dan state per tujuan.
- Perintah `status`: versi terpasang lawan commit terbaru tiap repo
  dan tujuan.
- GitHub Actions CI: tes jalan di Python 3.9 sampai 3.12 pada tiap
  push dan pull request.
- `ROADMAP.md` publik.

### Diubah

- Format state naik ke versi 2, terpisah per folder tujuan. State
  v0.1 lama dibaca dan dimigrasikan otomatis.
- `--target` sekarang boleh diulang buat banyak tujuan dari CLI.
- Laporan sync menyebut jumlah file baru, berubah, dan sama.

## [0.1.0] - 2026-12-07

### Ditambah

- Rilis pertama: `check` dan `sync` file `SKILL.md` dari repo GitHub,
  verifikasi file kosong, hash sha256, state versi, keluaran JSON,
  kode keluar ramah cron.
