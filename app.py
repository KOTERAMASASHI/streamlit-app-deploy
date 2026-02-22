import streamlit as st
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

st.title("専門家LLMアプリ")

st.write("質問を入力し、専門家タイプを選択してください。")

# 入力フォーム
user_input = st.text_input("質問を入力してください")

# ラジオボタン
expert_type = st.radio(
    "専門家タイプを選択",
    ["ビジネスコンサルタント", "心理カウンセラー"]
)

def get_llm_response(user_input, expert_type):

    if expert_type == "ビジネスコンサルタント":
        system_message = "あなたは優秀なビジネスコンサルタントです。論理的に回答してください。"
    else:
        system_message = "あなたは優しい心理カウンセラーです。共感を持って回答してください。"

    llm = ChatOpenAI(model="gpt-4o-mini")

    messages = [
        SystemMessage(content=system_message),
        HumanMessage(content=user_input)
    ]

    response = llm.invoke(messages)

    return response.content

if user_input:
    answer = get_llm_response(user_input, expert_type)
    st.write("### 回答")
    st.write(answer)