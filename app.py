import streamlit as st
import requests
import base64
from datetime import datetime
from streamlit_js_eval import get_geolocation

st.set_page_config(page_title="FOD Report Group", layout="centered")

st.title("📸 Laporan FOD ke Grup WA")

# --- KONFIGURASI ---
# Ganti dengan API Key ImgBB Anda
API_KEY = "d15d1dd744019c92a391bd2154d015b9" 

# Ambil Lokasi GPS
loc = get_geolocation()

if loc:
    lat = loc['coords']['latitude']
    lon = loc['coords']['longitude']
    maps_link = f"https://www.google.com/maps?q={lat},{lon}"
    st.success("📍 GPS Terkunci")

    foto = st.camera_input("Ambil Foto Temuan")
    keterangan = st.text_input("Jenis Temuan (Misal: Baut, Aluminium, Batu)")

    if st.button("📲 BUAT LAPORAN KE GRUP WA"):
        if foto and keterangan:
            with st.spinner('Sedang mengunggah foto...'):
                try:
                    # 1. Upload ke ImgBB
                    img_bytes = foto.getvalue()
                    encoded_string = base64.b64encode(img_bytes).decode()
                    res = requests.post(
                        "https://api.imgbb.com/1/upload",
                        data={"key": API_KEY, "image": encoded_string}
                    )
                    url_foto = res.json()["data"]["url"]

                    # 2. Susun Pesan
                    waktu = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                    pesan = (
                        f"*LAPORAN TEMUAN FOD*%0A"
                        f"--------------------------%0A"
                        f"🕒 *Waktu:* {waktu}%0A"
                        f"🔎 *Temuan:* {keterangan}%0A"
                        f"📍 *Lokasi:* {maps_link}%0A"
                        f"🖼️ *Link Foto:* {url_foto}%0A"
                        f"--------------------------"
                    )
                    
                    # Link share WA (Tanpa nomor, supaya bisa pilih grup)
                    wa_share_url = f"https://wa.me/?text={pesan}"
                    
                    st.success("✅ Foto berhasil diunggah!")
                    st.link_button("KLIK UNTUK PILIH GRUP WA", wa_share_url, use_container_width=True)
                except:
                    st.error("Gagal unggah foto. Cek API Key ImgBB Anda.")
        else:
            st.warning("Ambil foto dan isi keterangan dulu!")
else:
    st.info("🔄 Mencari lokasi... Pastikan GPS HP aktif.")
