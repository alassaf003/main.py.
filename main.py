import streamlit as st
import pandas as pd
from datetime import datetime
import qrcode
from io import BytesIO

# --- 1. إعدادات الهوية البصرية (نفس صورك) ---
st.set_page_config(page_title="نظام Hogo للنقل", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #0e1117; color: white; }
    .stButton>button { 
        background: linear-gradient(90deg, #6c5ce7 0%, #a29bfe 100%); 
        color: white; border-radius: 12px; height: 3em; font-weight: bold;
    }
    .card { background-color: #1e272e; padding: 20px; border-radius: 15px; border: 1px solid #3d4e5e; }
    </style>
    """, unsafe_allow_html=True)

# --- 2. إدارة الجلسة والدخول ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.markdown("<h1 style='text-align: center; color: #6c5ce7;'>HOGO LOGIN</h1>", unsafe_allow_html=True)
    with st.container():
        user = st.text_input("اسم المستخدم")
        pw = st.text_input("كلمة المرور", type="password")
        if st.button("تسجيل الدخول"):
            if user == "admin" and pw == "123": # يمكنك تغييرها لاحقاً
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("خطأ في البيانات")
    st.stop()

# --- 3. لوحة التحكم الرئيسية (بعد الدخول) ---
st.sidebar.title("🕋 نظام Hogo - 11 فرع")
branch = st.sidebar.selectbox("الفرع الحالي", ["المركز الرئيسي - الرياض", "فرع القصيم", "فرع مكة", "فرع الدمام"])
page = st.sidebar.radio("القائمة", ["لوحة التحكم (الإيرادات)", "حجز باص جديد", "إدارة السماسرة"])

if page == "لوحة التحكم (الإيرادات)":
    st.header(f"📊 تقارير {branch}")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("إيراد اليوم", "4,500 ريال", "+15%")
    c2.metric("ركاب اليوم", "120 ركاب", "+5%")
    c3.metric("مقاعد متاحة", "15", "-2")
    c4.metric("عمولات السماسرة", "450 ريال")

elif page == "حجز باص جديد":
    st.header("🎟️ نموذج حجز رحلة ذكي")
    
    with st.expander("1️⃣ بيانات الرحلة والسكن", expanded=True):
        col1, col2 = st.columns(2)
        route = col1.selectbox("المسار", ["رياض -> مكة", "مكة -> مدينة", "طلب خاص (عائلة)"])
        room = col2.selectbox("نوع السكن", ["سياحي مشترك", "غرفة ثنائية خاصة", "بدون سكن"])
    
    with st.expander("2️⃣ خريطة الباص (توزيع المقاعد)"):
        st.write("اختر المقعد المناسب للعميل:")
        bus_cols = st.columns(5)
        for i in range(1, 46):
            col_idx = (i-1) % 5
            if col_idx == 2: # ممر
                bus_cols[col_idx].write("||")
            else:
                bus_cols[col_idx].checkbox(f"M{i}", key=f"seat_{i}")

    with st.expander("3️⃣ البيانات المالية والدفع"):
        total = st.number_input("المبلغ الإجمالي", value=150)
        paid = st.number_input("المبلغ المدفوع", value=0)
        st.warning(f"المتبقي: {total - paid} ريال")

    if st.button("إصدار التذكرة و QR Code"):
        st.success("تم الحجز بنجاح!")
        # توليد QR Code
        qr_data = f"Booking: {route} | Branch: {branch} | Paid: {paid}"
        qr_img = qrcode.make(qr_data)
        buf = BytesIO()
        qr_img.save(buf, format="PNG")
        st.image(buf, caption="تذكرة العميل الذكية")

elif page == "إدارة السماسرة":
    st.header("🤝 حسابات السماسرة والوكلاء")
    broker_data = {
        "اسم السمسار": ["أحمد علي", "محمد خالد", "شركة البركة"],
        "عدد الركاب": [15, 8, 22],
        "العمولة المستحقة": ["150 ريال", "80 ريال", "220 ريال"],
        "الحالة": ["مدفوع", "معلق", "معلق"]
    }
    st.table(pd.DataFrame(broker_data))

