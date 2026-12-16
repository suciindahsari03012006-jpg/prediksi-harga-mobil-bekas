import streamlit as st
import pandas as pd
import joblib
import os

# Konfigurasi halaman
st.set_page_config(
    page_title="Prediksi Harga Mobil Bekas",
    page_icon="🚗",
    layout="centered"
)

# Judul aplikasi
st.title("🚗 Prediksi Harga Mobil Bekas")
st.write(
    "Aplikasi ini memprediksi harga mobil bekas "
    "menggunakan algoritma Regresi Linear Berganda."
)

# Informasi model
st.subheader("Informasi Model")
st.write("Algoritma: Regresi Linear Berganda")
st.write("Dataset: Used Cars (4.009 baris)")
st.write("Fitur: 5 atribut")
st.write("MAE: 30600.5905")
st.write("RMSE: 141019.9159")
st.write("R²: 0.0271")

# Lokasi model
MODEL_PATH = "model_mobil_pipeline.pkl"

# Memuat model dengan caching
@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

# Memeriksa keberadaan model
if not os.path.exists(MODEL_PATH):
    st.error(
        "File model tidak ditemukan. "
        "Pastikan model_mobil_pipeline.pkl "
        "berada satu folder dengan app.py."
    )
    st.stop()

# Memuat model
try:
    model = load_model()
except Exception as e:
    st.error(f"Gagal memuat model: {e}")
    st.stop()

st.divider()

# Form input
st.subheader("Masukkan Data Mobil")

model_year = st.number_input(
    "Tahun Produksi Mobil",
    min_value=1900,
    max_value=2026,
    value=2020,
    step=1
)

milage = st.number_input(
    "Jarak Tempuh (mil)",
    min_value=0,
    max_value=1000000,
    value=50000,
    step=1000
)

fuel_type = st.selectbox(
    "Jenis Bahan Bakar",
    ["Gasoline", "E85 Flex Fuel", "Hybrid",
     "Diesel", "Plug-In Hybrid", "Electric"]
)

accident = st.selectbox(
    "Riwayat Kecelakaan",
    [
        "None reported",
        "At least 1 accident or damage reported"
    ]
)

clean_title = st.selectbox(
    "Status Clean Title",
    ["Yes", "No"]
)

# Tombol prediksi
if st.button("Prediksi Harga Mobil", type="primary"):

    # Validasi input
    if model_year <= 0 or milage < 0:
        st.error("Periksa kembali input yang dimasukkan.")

    else:
        # Menyiapkan data input
        data_input = pd.DataFrame([{
            "model_year": model_year,
            "milage": milage,
            "fuel_type": fuel_type,
            "accident": accident,
            "clean_title": clean_title
        }])

        # Melakukan prediksi
        try:
            hasil = model.predict(data_input)[0]

            if hasil < 0:
                st.warning(
                    "Hasil prediksi negatif. "
                    "Periksa kembali data input."
                )
            else:
                st.success("Prediksi berhasil!")
                st.metric(
                    "Perkiraan Harga Mobil",
                    f"${hasil:,.2f}"
                )

                st.caption(
                    "Hasil merupakan estimasi model, "
                    "bukan harga jual pasti."
                )

        except Exception as e:
            st.error(f"Terjadi kegagalan prediksi: {e}")
