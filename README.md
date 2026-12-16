# Prediksi Harga Mobil Bekas

## Deskripsi Proyek
Aplikasi ini digunakan untuk memprediksi harga mobil bekas berdasarkan lima atribut kendaraan menggunakan algoritma Regresi Linear Berganda.

## Dataset
Dataset yang digunakan adalah Used Cars dengan 4.009 data dan 12 atribut.

## Fitur Model
1. model_year
2. milage
3. fuel_type
4. accident
5. clean_title

Target prediksi: price.

## Algoritma
Regresi Linear Berganda dengan preprocessing dalam satu pipeline.

## Evaluasi Model
- MAE: 30600.5905
- RMSE: 141019.9159
- R²: 0.0271

## File Proyek
- app.py: aplikasi Streamlit.
- model_mobil_pipeline.pkl: model dan preprocessing.
- requirements.txt: daftar library dan versinya.

## Cara Menjalankan Aplikasi
1. Install library:
   pip install -r requirements.txt

2. Jalankan aplikasi:
   streamlit run app.py

## Keterangan
Hasil prediksi merupakan estimasi harga berdasarkan model, bukan harga jual pasti.
