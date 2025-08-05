import streamlit as st
import pandas as pd
from PIL import Image
import os
import streamlit.components.v1 as components

st.set_page_config(layout="wide")

# سایدبار با آیکون
with st.sidebar:
   
    selected = st.radio(
        "Choose an Option",
        [
            "🧑 User Information Form",
            "📄 CSV Uploader",
            "🖼️ Image Gallery"
        ]
    )

# بخش User Information Form
if "User Information Form" in selected:
    st.title("User Information Form")

    name = st.text_input("Enter your name")
    age = st.number_input("Enter your age", min_value=0, max_value=120, step=1)
    feedback = st.text_area("Your feedback")
    gender = st.radio("Select your gender", ["Male", "Female", "Other"])
    days_work = st.slider("How many days do you work per week?", 1, 7, 5)
    accept_terms = st.checkbox("I accept the terms and conditions")

    if st.button("Submit"):
        if not accept_terms:
            st.warning("You must accept the terms and conditions to submit the form.")
        else:
            st.success(f"Thank you for submitting, {name}!")
            st.markdown("### Submitted Information")
            st.write(f"**Age:** {age}")
            st.write(f"**Feedback:** {feedback}")
            st.write(f"**Gender:** {gender}")
            st.write(f"**Days Working per Week:** {days_work}")
            st.write("You have accepted the terms and conditions")

# بخش CSV Uploader با قابلیت مرتب‌سازی و جستجو
elif "CSV Uploader" in selected:
    st.title("📄 CSV File Uploader")

    uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.success("File uploaded successfully!")

            # 📌 باکس جستجو روی تمام ستون‌ها
            search_text = st.text_input("🔍 Search in table")

            if search_text:
                df_filtered = df[df.apply(lambda row: row.astype(str).str.contains(search_text, case=False).any(), axis=1)]
            else:
                df_filtered = df

            # 📌 انتخاب ستون برای مرتب‌سازی
            sort_col = st.selectbox("🧮 Select column to sort by", df_filtered.columns)
    

            # 📌 اعمال مرتب‌سازی
          
            df_sorted = df_filtered.sort_values(by=sort_col)

            # ✨ فقط یک جدول نهایی با جستجو و مرتب‌سازی
            st.data_editor(
                df_sorted,
                use_container_width=True,
                hide_index=True,
                num_rows="dynamic"
            )

        except Exception as e:
            st.error(f"Error reading file: {e}")


# بخش Image Gallery با قابلیت حذف و نمایش عنوان
elif "Image Gallery" in selected:
    st.title("🖼️ Image Gallery")

    if "gallery_images" not in st.session_state:
        st.session_state.gallery_images = []

    uploaded_images = st.file_uploader("Upload images", type=["png", "jpg", "jpeg"], accept_multiple_files=True)

    if uploaded_images:
        for image_file in uploaded_images:
            if image_file.name not in [img["name"] for img in st.session_state.gallery_images]:
                st.session_state.gallery_images.append({
                    "name": image_file.name,
                    "image": image_file.read()
                })

    # نمایش عکس‌ها همراه عنوان و دکمه حذف
    if st.session_state.gallery_images:
        st.markdown("## Gallery")
        for idx, img_data in enumerate(st.session_state.gallery_images):
            col1, col2 = st.columns([6, 1])
            with col1:
                st.image(img_data["image"], caption=img_data["name"], use_container_width=True)
            with col2:
                if st.button("❌", key=f"delete_{idx}"):
                    st.session_state.gallery_images.pop(idx)
                    st.experimental_rerun()
