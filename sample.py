import streamlit as st

st.title("私の初めてのStreamlitアプリ")

name = st.text_input("お名前を教えてください")
# name2 = st.text_input("お名前を教えてください")

if st.button("挨拶する"):
    st.success(f"こんにちは、{name}さん！これはPythonで動いています。")
