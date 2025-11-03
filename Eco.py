import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="ЕКО-МОНІТОР", page_icon="🌿", layout="centered")

st.title("🌿 ЕКО-МОНІТОР — шкільний сервіс для контролю споживання ресурсів")
st.markdown("Введіть дані про споживання електроенергії та води. Дані зберігаються у локальний CSV-файл.")

# Назва файлу для збереження даних
file_path = "eco_data.csv"

# Якщо файл існує, завантажуємо дані
if os.path.exists(file_path):
    df = pd.read_csv(file_path)
else:
    df = pd.DataFrame(columns=["Дата", "Електроенергія (кВт·год)", "Вода (л)"])

# Форма введення
st.subheader("➕ Додати нові дані")
with st.form("data_form"):
    date = st.date_input("Дата")
    electricity = st.number_input("Електроенергія (кВт·год)", min_value=0.0, step=0.01)
    water = st.number_input("Вода (л)", min_value=0.0, step=0.01)
    submitted = st.form_submit_button("Додати запис")

    if submitted:
        new_data = pd.DataFrame({
            "Дата": [date],
            "Електроенергія (кВт·год)": [electricity],
            "Вода (л)": [water]
        })

        # Якщо файл існує, додаємо нові дані до старих
        if os.path.exists(file_path):
            old_data = pd.read_csv(file_path)
            df = pd.concat([old_data, new_data], ignore_index=True)
        else:
            df = new_data

        df.to_csv(file_path, index=False)
        st.success("✅ Запис додано")

# Відображення останніх записів
st.subheader("📋 Останні записи")
st.dataframe(df.tail(10))

# Графіки
if not df.empty:
    st.subheader("📊 Графік споживання")
    fig, ax = plt.subplots()
    ax.plot(pd.to_datetime(df["Дата"]), df["Електроенергія (кВт·год)"], label="Електроенергія (кВт·год)")
    ax.plot(pd.to_datetime(df["Дата"]), df["Вода (л)"], label="Вода (л)")
    ax.set_xlabel("Дата")
    ax.set_ylabel("Споживання")
    ax.legend()
    st.pyplot(fig)
