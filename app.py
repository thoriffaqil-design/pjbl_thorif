import streamlit as st

st.set_page_config(
    page_title="Matematika Geometri",
    page_icon=":sparkles:",
)

with st.sidebar:
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.image("geometri.png")
st.title("Bangun Datar")

pilihan = st.selectbox("Pilihan Bangun Datar", ["Persegi", "Persegi Panjang", "Lingkaran", "Segitiga", "Trapesium"])
st.caption("Dibuat dengan :sparkles: oleh Thorif Aqil An-Nafi Pamungkas")


match pilihan:
    case "Persegi":
        st.title("Persegi")
        st.markdown("Menghitung `luas` dan `keliling` persegi.")
        sisi = st.number_input("Masukkan panjang sisi (cm)")
        if st.button("Hitung", type="primary"):
            luas = sisi * sisi
            keliling = 4 * sisi
            st.success(f"Luas Persegi: {luas:.2f} cm² dan kelilingnya adalah {keliling:.2f} cm")
            st.balloons()
    case "Persegi Panjang":
        st.title("Persegi Panjang")
        st.markdown("Menghitung `luas` dan `keliling` persegi panjang.")
        panjang = st.number_input("Masukkan panjang (cm)")
        lebar = st.number_input("Masukkan lebar (cm)")
        if st.button("Hitung", type="primary"):
            luas = panjang * lebar
            keliling = 2 * (panjang + lebar)
            st.success(f"Luas Persegi Panjang: {luas:.2f} cm² dan kelilingnya adalah {keliling:.2f} cm")
            st.balloons()
    case "Lingkaran":
        st.title("Lingkaran")
        st.markdown("Menghitung `luas` dan `keliling` lingkaran.")
        jari_jari = st.number_input("Masukkan jari-jari (cm)")
        if st.button("Hitung", type="primary"):
            luas = 3.14 * jari_jari * jari_jari
            keliling = 2 * 3.14 * jari_jari
            st.success(f"Luas Lingkaran: {luas:.2f} cm² dan kelilingnya adalah {keliling:.2f} cm")
            st.balloons()
    case "Segitiga":
        st.title("Segitiga")
        st.markdown("Menghitung `luas` dan `keliling` segitiga.")
        alas = st.number_input("Masukkan alas (cm)")
        tinggi = st.number_input("Masukkan tinggi (cm)")
        sisi1 = st.number_input("Masukkan sisi 1 (cm)")
        sisi2 = st.number_input("Masukkan sisi 2 (cm)")
        sisi3 = st.number_input("Masukkan sisi 3 (cm)")
        if st.button("Hitung", type="primary"):
            luas = (alas * tinggi) / 2
            keliling = sisi1 + sisi2 + sisi3
            st.success(f"Luas Segitiga: {luas:.2f} cm² dan kelilingnya adalah {keliling:.2f} cm")
            st.snows()
    case "Trapesium":
        st.title("Trapesium")
        st.markdown("Menghitung `luas` dan `keliling` trapesium.")
        sisi_atas = st.number_input("Masukkan sisi atas (cm)")
        sisi_bawah = st.number_input("Masukkan sisi bawah (cm)")
        tinggi = st.number_input("Masukkan tinggi (cm)")
        sisi_miring1 = st.number_input("Masukkan sisi miring 1 (cm)")
        sisi_miring2 = st.number_input("Masukkan sisi miring 2 (cm)")
        if st.button("Hitung", type="primary"):
            luas = ((sisi_atas + sisi_bawah) * tinggi) / 2
            keliling = sisi_atas + sisi_bawah + sisi_miring1 + sisi_miring2
            st.success(f"Luas Trapesium: {luas:.2f} cm² dan kelilingnya adalah {keliling:.2f} cm")
            st.snows()
    case _:
        st.error("Terjadi kesalahan.")
