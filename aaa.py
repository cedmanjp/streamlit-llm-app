import streamlit as st

st.title("サンプルアプリ①　簡単なwebアプリ")

input_message= st.text_input("文字数のカウントとなるテキストを入力してください")
text_count=len(input_message)

if st.button("実行"):
    st.write(f"入力された文字数は{text_count}文字です。")
      






