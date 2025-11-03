import streamlit as st

# st.write('hello world')

todos=[]
new_todo = st.text_input("할 일을 입력하세요.",
                         placeholder="예:장보기,운동하기,책읽기")
submit = st.button("추가하기")
