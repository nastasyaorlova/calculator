import streamlit as st
import pandas as pd

st.set_page_config(page_title="Фракционный балл ВШЭ", layout="centered")

st.title("Калькулятор фракционного балла ВШЭ")

st.markdown("""
Методика: 
- Вклад автора = (аффилиаций ВШЭ / всех аффилиаций автора)  
- Фракционный балл ВШЭ = сумма вкладов / общее число авторов
""")

# Количество авторов
n = st.number_input("Количество авторов", min_value=1, step=1)

# Исходная таблица
df = pd.DataFrame({
    "Автор": [f"Автор {i+1}" for i in range(n)],
    "Всего аффилиаций": [1]*n,
    "Аффилиаций ВШЭ": [0]*n
})

# Таблица, редактируемая пользователем
edited_df = st.data_editor(df, num_rows="dynamic")

if st.button("Рассчитать"):
    total_authors = len(edited_df)
    effective_hse = 0

    for i, row in edited_df.iterrows():
        total_aff = row["Всего аффилиаций"]
        hse_aff = row["Аффилиаций ВШЭ"]

        if total_aff > 0 and hse_aff > 0:
            effective_hse += hse_aff / total_aff

    fb_hse = effective_hse / total_authors if total_authors > 0 else 0

    st.subheader("Результаты")
    st.write(f"📌 Эффективных авторов ВШЭ: **{effective_hse:.4f}**")
    st.write(f"👥 Всего авторов: **{total_authors}**")
    st.write(f"🎯 Итоговый фракционный балл ВШЭ: **{fb_hse:.4f}**")
