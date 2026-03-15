import streamlit as st
import re
import pandas as pd

st.title("クトゥルフ7版 ダイスチェッカー")

uploaded_file = st.file_uploader("ココフォリアHTMLログをアップロード", type="html")

if uploaded_file:
    text = uploaded_file.read().decode("utf-8")

    pattern = r'\[(.*?)\]\s(.*?)\s:.*?＞\s\d+\s＞\s\d+\s＞\s(.*?)成功'
    matches = re.findall(pattern, text)

    data = {}

    for channel, name, result in matches:
        if name not in data:
            data[name] = {
                "クリティカル":0,
                "イクストリーム":0,
                "ハード":0,
                "レギュラー":0
            }

        if result in data[name]:
            data[name][result] += 1

    df = pd.DataFrame(data).T

    st.write("ダイス結果")
    st.dataframe(df)
