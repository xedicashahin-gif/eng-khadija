import streamlit as st, re, math
st.set_page_config(page_title="پلاتفۆرما هندسی", layout="wide")
st.title("پلاتفۆرما هندسی")
st.caption("2D / 3D • SketchUp • Estimation • Rendering")
t1,t2,t3,t4 = st.tabs(["بارکرنا فایلێ","حسابکەر","Estimation","Chat"])
with t1:
    f = st.file_uploader("فایلێ خوە باربکە", type=["dxf","dwg","png","jpg","jpeg","pdf","skp","rvt"])
    if f: st.success(f"فایل هاتە بارکرن: {f.name} ({f.size/1024:.1f} KB)")
    if f and f.type.startswith("image"): st.image(f)
with t2:
    area = st.number_input("رووبەر (m²)", 0.0, 10000.0, 200.0)
    st.write(f"کۆنکریتێ بناغەی تقریبەن: {area*0.15:.1f} m³")
    st.write(f"چیمەنتو تقریبەن: {area*0.35:.1f} تەن")
    st.write(f"بلۆک تقریبەن: {int(area*55)} دانە")
with t3:
    area2 = st.number_input("رووبەرێ ئاڤاکرنێ (m²)", 0.0, 10000.0, 200.0, key="e")
    price = st.number_input("نرخێ مەترێ ($)", 0.0, 5000.0, 350.0)
    st.success(f"تێچوونا تقریبی: ${area2*price:,.0f}")
with t4:
    q = st.text_input("پرسیارا خوە بنڤیسە")
    if st.button("بفرێکە") and q:
        nums = [float(x) for x in re.findall(r"[0-9]+(?:\.[0-9]+)?", q)]
        a = nums[0] if nums else 200
        if "چیمەنتو" in q or "cement" in q.lower():
            st.write(f"بو {a:g} مەتر چوارگۆشە، چیمەنتو تقریبەن {a*0.35:.1f} تەنە، ئانکو نێزیکی {int(a*7)} کیسێن 50 کیلۆیی.")
        elif "کۆنکریت" in q or "concrete" in q.lower():
            st.write(f"بو {a:g} مەتر چوارگۆشە، کۆنکریت تقریبەن {a*0.15:.1f} m³ یە.")
        elif "بلۆک" in q or "block" in q.lower():
            st.write(f"بو {a:g} مەتر چوارگۆشە، بلۆک تقریبەن {int(a*55)} دانەیە.")
        elif "پارە" in q or "تێچوون" in q or "نرخ" in q:
            st.write(f"بو {a:g} مەتر چوارگۆشە، تێچوون تقریبەن ${a*350:,.0f} یە ب نرخێ $350 بو مەترێ.")
        else:
            st.write("ئەز دشێم بەرسڤا ڤان بدەم: چیمەنتو، کۆنکریت، بلۆک، تێچوون. نموونە: چەند چیمەنتو بو 200 مەتر پێدڤییە؟")
