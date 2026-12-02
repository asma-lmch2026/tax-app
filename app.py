import streamlit as st

st.set_page_config(page_title="نظام فحص الضرائب", page_icon="📊")

st.title("نظام كشف التلاعب الضريبي بالذكاء الاصطناعي")
st.write("أدخل بيانات المعاملة المالية لفحصها والتحقق من مطابقتها للضريبة.")
st.markdown("---")

amount = st.number_input("المبلغ الإجمالي للمعاملة (دج)", min_value=0.0, step=1000.0)
tax = st.number_input("مبلغ الضريبة المصرح به TVA (دج)", min_value=0.0, step=100.0)

if st.button("فحص المعاملة بالذكاء الاصطناعي"):
    expected_tax = amount * 0.19
    if amount == 0:
        st.warning("يرجى إدخال مبلغ المعاملة أولاً.")
    elif abs(tax - expected_tax) > (expected_tax * 0.1):
        st.error(f"⚠️ تنبيه: يوجد شذوذ في التصريح الضريبي! الضريبة المتوقعة هي {expected_tax:,.2f} دج.")
    else:
        st.success("✅ المعاملة سليمة ومطابقة للضريبة القانونية.")
