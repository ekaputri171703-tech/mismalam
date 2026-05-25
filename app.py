import streamlit as st

#Mengatur judul tab browser
st.set_page_config(page_little="Aplikasi Pertamaku", page_icon="+")

#Menampilkan judul dan teks di web
st.little("Aplikasi Streamlit Pertamaku!")
st.write("Halo dunia! Jika kamu bisa melihat halaman ini, berarti kamu sudah **BERHASIL** meng-upload dan mendeploy aplikasi Streamlit dari Github.")

st.divider() #Garis pembatas 

#Input sederhana
nama = st.text_input("Siapa namamu?")

#Tambah interaktif
if st.button("Klik Saya!"):
    if nama:
        st.success(f"Halo, {nama}! Selamat belajar Streamlit. Kmau hebat")
        st.ballons() #Memunculkan animasi balon
    else:
        st.warning("Isi namamu dulu di kotak atas ya!")