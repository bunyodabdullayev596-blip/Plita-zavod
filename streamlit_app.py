import streamlit as st

# Ilova sarlavhasi va dizayni
st.set_page_config(page_title="VITA ZAVOD", page_icon="🏗️")

st.markdown("<h1 style='text-align: center; color: #1E88E5;'>🏗️ VITA PLITA NAZORAT</h1>", unsafe_allow_html=True)

# Kalkulyator bo'limi
st.subheader("📊 Plita hisoblagichi")
uzunlik = st.number_input("Plita uzunligini kiriting (metr):", min_value=0.0, step=0.1, value=6.0)

if st.button("HISOBLASH"):
    # 16 smli plita uchun (8 ta 100 mm teshik) formulasi
    beton = uzunlik * 0.1292
    vazn = uzunlik * 316.5
    
    # Natijalarni chiroyli ko'rsatish
    col1, col2 = st.columns(2)
    with col1:
        st.info(f"💧 Beton sarfi\n\n**{round(beton, 2)} m³**")
    with col2:
        st.success(f"⚖️ Plita vazni\n\n**{round(vazn, 1)} kg**")

# Ombor va hisobot (Kelajakda ma'lumotlar bazasiga ulash mumkin)
st.divider()
st.caption("Vita Zavod texnik tizimi v1.0")
