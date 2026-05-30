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

pilihan = st.selectbox("Pilihan Bangun Datar", ["Persegi", "Persegi Panjang", "Lingkaran"])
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
    case _:
        st.error("Terjadi kesalahan.")