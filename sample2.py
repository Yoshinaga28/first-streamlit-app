import streamlit as st
import pandas as pd
import numpy as np

st.title("Streamlit デモアプリ")

st.write("こんにちは、これは最初のステップです！")

st.title("入力の取得")

name = st.text_input("お名前を教えてください")

age = st.slider("年齢を選択", 0, 100, 25)

if name:
    st.write(f"{name}さん({age}歳)、ようこそ！")

st.title("ボタンの利用")

if st.button("おみくじを引く"):
    st.balloons()
    st.success("大吉です！")

st.title("選択UI")

option = st.selectbox(
    "好きなフルーツは？",
    ["りんご", "バナナ", "メロン"]
)

size = st.radio("サイズを選択", ["S", "M", "L"])

st.write(f"選んだのは：{option}の{size}サイズです。")

st.title("データの表示")

df = pd.DataFrame({
    "名前" : ["田中", "佐藤", "鈴木"],
    "得点" : [85, 92, 78],
})

st.dataframe(df)

st.table(df)

st.title("グラフの描画")

chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns = ["A", "B", "C"]
)

st.line_chart(chart_data)

st.sidebar.title("設定メニュ")

user_id = st.sidebar.text_input("ID入力")
mode = st.sidebar.selectbox("モード", ["閲覧", "編集"])

st.write(f"メイン画面：現在のモードは{mode}です。")

st.title("レイアウト分割")

col1, col2 = st.columns(2)

with col1:
    st.header("左側")
    st.write("ここには画像や説明を入れます。")

with col2:
    st.header("右側")
    st.button("右側のボタン")

st.title("ファイルアップロード")

uploaded_file = st.file_uploader("CSVファイルを選択してください", type = "csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("プレビュー：")
    st.dataframe(df.head())

st.title("カウンター(状態保持)")

if "count" not in st.session_state:
    st.session_state.count = 0

increment = st.button("カウントアップ")
if increment:
    st.session_state.count += 1

st.write(f"現在のカウント：{st.session_state.count}")
