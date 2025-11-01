import streamlit as st

st.title("Streamlit デプロイ練習アプリ")
st.write("こんにちは！これは Streamlit Community Cloud にデプロイするテストアプリです。")

name = st.text_input("あなたの名前を教えてください：")
if name:
    st.success(f"ようこそ、{name}さん！")
