# optimasi-campuran-biodiesel

Optimasi campuran bahan baku biodiesel dengan Linear Programming (PuLP) pada batasan mutu SNI 7182:2015, cek kelayakan, dan analisis sensitivitas angka setana.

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
