import streamlit as st
import pandas as pd

st.set_page_config(page_title="Engineering App", layout="wide")
st.title("پلاتفۆرما هندسی")
st.caption("2D / 3D • SketchUp • Estimation • Rendering")

tab1, tab2, tab3, tab4 = st.tabs(["بارکرنا فایلێ", "Estimation", "حیسابکەر", "Chat"])

with tab1:
    st.subheader("فایلێ ئۆتۆکادێ یان پلانێ بار بکە")
    f = st.file_uploader("DXF, DWG, PNG, JPG", type=["dxf","dwg","png","jpg","jpeg","pdf"])
    if f:
        st.success(f"فایل گەهشت: {f.name} ({round(f.size/1024,1)} KB)")
        if f.type.startswith("image"):
            st.image(f)
        st.info("هەنگاڤا بهێت: گوهۆڕین بو 3D و SketchUp")
    wall_h = st.slider("بلندیا دیواری (مەتر)", 2.5, 4.0, 3.2, 0.1)
    floors = st.number_input("ژمارا قاتان", 1, 10, 1)

with tab2:
    st.subheader("Estimation - نرخێن دهۆکێ")
    data = [
        ["Concrete C35", "m3", 73, 63],
        ["Rebar Grade 500", "ton", 6.7, 550],
        ["Hollow block wall", "m2", 320, 12],
        ["Floor tiles Turkish 60x120", "m2", 200, 18],
        ["MDF door", "pcs", 8, 130],
        ["Aluminum window", "m2", 15, 130],
    ]
    df = pd.DataFrame(data, columns=["Item","Unit","Qty","Price USD"])
    df["Total USD"] = df["Qty"] * df["Price USD"]
    edited = st.data_editor(df, num_rows="dynamic")
    edited["Total USD"] = edited["Qty"] * edited["Price USD"]
    st.metric("کۆی گشتی USD", f"${edited['Total USD'].sum():,.0f}")
    st.download_button("Download Excel CSV", edited.to_csv(index=False), "estimation.csv")

with tab3:
    st.subheader("حیسابکەرێ هەیکەلی")
    span = st.number_input("Span (m)", 1.0, 12.0, 5.0)
    st.write(f"Beam depth suggested: {span/12*100:.0f} cm")
    area = st.number_input("Area (m2)", 10.0, 1000.0, 200.0)
    st.write(f"Concrete approx: {area*0.365:.1f} m3")
    st.write(f"Steel approx: {area*0.0335:.2f} ton")

with tab4:
    st.subheader("Chatا هندسی")
    q = st.text_input("پرسیارا خو بنڤیسە")
    if q:
        st.write("بەرسڤ دێ ل سەر بنەمایێ ACI 318 و Eurocode بیت. پرسیارا تە:", q)
