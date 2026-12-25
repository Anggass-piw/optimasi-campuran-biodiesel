# optimasi-campuran-biodiesel

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Energi%20%26%20Air-F59E0B?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Optimasi campuran bahan baku biodiesel dengan Linear Programming (PuLP) pada batasan mutu SNI 7182:2015, cek kelayakan, dan analisis sensitivitas angka setana.

![Preview optimasi-campuran-biodiesel](assets/preview.png)

## Struktur Proyek

```
optimasi-campuran-biodiesel/
├── .gitignore
├── requirements.txt
├── data/
│   ├── feedstock_props.csv
├── src/
│   ├── blend_lp.py
│   ├── sensitivity_plot.py
│   ├── sni_constraints.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/blend_lp.py
python src/sensitivity_plot.py
```

Grafik sensitivitas tersimpan di `sensitivitas_biodiesel.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
