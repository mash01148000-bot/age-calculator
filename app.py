from datetime import date, datetime
import streamlit as st

# إعدادات الصفحة
st.set_page_config(page_title="حاسبة العمر الذكية", page_icon="⏳")

st.title("⏳ حاسبة العمر الذكية")
st.write("اختار تاريخ ميلادك عشان تعرف تفاصيل عمرك بدقة!")

# 1. اختيار تاريخ الميلاد من نتيجة
birth_date = st.date_input(
    "تاريخ ميلادك:",
    value=date(2011, 1, 1),
    min_value=date(1920, 1, 1),
    max_value=date.today(),
)

if st.button("احسب تفاصيلي"):
  now = datetime.now()
  birth_datetime = datetime.combine(birth_date, datetime.min.time())

  # حساب الفرق الدقيق
  diff = now - birth_datetime
  total_days = diff.days
  total_seconds = int(diff.total_seconds())
  total_minutes = total_seconds // 60
  total_hours = total_minutes // 60
  total_weeks = total_days // 7
  total_months = int(total_days / 30.4375)
  years = total_days // 365

  # 2. تحديد الجيل بناءً على سنة الميلاد
  year = birth_date.year
  if year >= 2013:
    gen = "جيل ألفا (Gen Alpha) 🚀"
  elif year >= 1997:
    gen = "جيل زد (Gen Z) 🎮"
  elif year >= 1981:
    gen = "جيل الألفية (Millennials) 💻"
  else:
    gen = "جيل الطيبين 🌟"

  # 3. حساب الأيام المتبقية لعيد الميلاد القادم
  today = date.today()
  next_birthday = date(today.year, birth_date.month, birth_date.day)
  if next_birthday < today:
    next_birthday = date(today.year + 1, birth_date.month, birth_date.day)
  days_to_birthday = (next_birthday - today).days

  # عرض النتيجة الأساسية والجيل
  st.success(f"عمرك الحالي تقريباً **{years}** سنة — وأنت من **{gen}**")

  # عرض بطاقات الأرقام
  col1, col2, col3 = st.columns(3)
  col1.metric("الشهور", f"{total_months:,}")
  col2.metric("الأسابيع", f"{total_weeks:,}")
  col3.metric("الأيام", f"{total_days:,}")

  col4, col5, col6 = st.columns(3)
  col4.metric("الساعات", f"{total_hours:,}")
  col5.metric("الدقائق", f"{total_minutes:,}")
  col6.metric("الثواني", f"{total_seconds:,}")

  st.divider()

  # 4. رسالة عيد الميلاد والاحتفال
  if days_to_birthday == 0:
    st.balloons()
    st.info("🎉 كل سنة وأنت طيب! النهارده عيد ميلادك! 🎂")
  else:
    st.info(f"🎂 فاضل **{days_to_birthday}** يوم بالظبط على عيد ميلادك الجاي!")


