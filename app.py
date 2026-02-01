# Hapus baris NOMOR_WA_TUJUAN, ganti kode tombolnya menjadi ini:

if st.button("📲 KIRIM LAPORAN KE GRUP WA"):
    if foto and keterangan:
        with st.spinner('Mengunggah foto...'):
            try:
                # 1. Upload ke ImgBB (sama seperti sebelumnya)
                img_bytes = foto.getvalue()
                encoded_string = base64.b64encode(img_bytes).decode()
                res = requests.post(
                    "https://api.imgbb.com/1/upload",
                    data={"key": IMGBB_API_KEY, "image": encoded_string}
                )
                url_foto = res.json()["data"]["url"]

                # 2. Susun Pesan
                waktu = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                pesan = (
                    f"*LAPORAN TEMUAN FOD*%0A"
                    f"🕒 *Waktu:* {waktu}%0A"
                    f"🔎 *Temuan:* {keterangan}%0A"
                    f"📍 *Lokasi:* {maps_link}%0A"
                    f"🖼️ *Foto:* {url_foto}"
                )
                
                # LINK SHARE (Tanpa nomor tujuan, agar bisa pilih grup)
                wa_share_url = f"https://wa.me/?text={pesan}"
                
                st.success("Foto Berhasil diunggah!")
                st.link_button("PILIH GRUP WHATSAPP", wa_share_url, use_container_width=True)
                
            except Exception as e:
                st.error("Gagal upload foto.")
