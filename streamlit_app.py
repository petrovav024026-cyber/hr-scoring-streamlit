import streamlit as st
import requests
from bs4 import BeautifulSoup

st.set_page_config(page_title="HR Scoring", layout="wide")
st.title("📄 HR Scoring: Резюме vs Вакансия")

option = st.radio("Что вы хотите проанализировать?", ["Резюме", "Вакансию"])

url = st.text_input("Вставьте ссылку (или оставьте пустым и введите текст ниже):")

input_text = ""
if url:
    try:
        r = requests.get(url, timeout=5)
        soup = BeautifulSoup(r.text, "html.parser")
        input_text = soup.get_text(separator="\n", strip=True)
        st.success("Текст успешно загружен со страницы!")
    except Exception as e:
        st.error(f"Ошибка при загрузке: {e}")

text = st.text_area("Или вставьте текст вручную:", value=input_text, height=300)

if st.button("🔍 Анализировать"):
    if not text.strip():
        st.warning("Введите текст или укажите ссылку!")
    else:
        # Пока просто считаем количество слов, позже добавим OpenAI
        word_count = len(text.split())
        st.info(f"Текст содержит {word_count} слов.")
