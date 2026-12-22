import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Graphic Design Queue Booking Software",
    page_icon="📜"
)

#กำหนดราคาสเกลงาน
prices = {
    "half-body rough sketch":150,
    "Full Body Painted":350,
    "Chibi":250
}

#แสดงหัวข้อเว็บไซต์
st.title("📜Graphic Design Queue Booking Software")
st.write("โปรแกรมจองคิวงานกราฟิก")

st.divider()

#แสดงประเภทตั๋ว
st.subheader("ประเภทสเกล")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("half-body rough sketch")
  st.write("150 บาท")

with col2:
  st.info("Full Body Painted")
  st.write("350 บาท")

with col3:
  st.info("Chibi")
  st.write("250 บาท")

st.divider()

#แบบฟอร์มสั่งการจอง
st.subheader("แบบฟอร์มการจอง")
name = st.text_input("กรอกชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกประเภทสเกล",
    ["half-body rough sketch","Full Body Painted","Chibi"]
)
quantity = st.number_input(
    "จำนวนงาน",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาสเกลงาน
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อสเกล: ",price,"บาท")
st.write("จำนวน: ",quantity,"งาน")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งการจองงาน
if st.button("ยืนยันการจองงาน"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("ลงข้อมูลเรียบร้อยแล้ว!")

    st.subheader("สรุปข้อมูลผู้ซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("ประเภทสเกล:",ticket)
    st.write("จำนวน:",quantity,"ใบ")
    st.write("ราคาต่องาน:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("Graphic Design Queue Booking Software")
