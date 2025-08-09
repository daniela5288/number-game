import random
import streamlit as st

# 網頁基本設定
st.set_page_config(page_title="猜數字小遊戲", page_icon="🎯", layout="centered")

st.title("🎯 猜數字小遊戲（1~1000）")
st.caption("提示：按「送出」後會告訴你太大或太小～")

# 只在第一次進來時設定答案與次數
if "secret" not in st.session_state:
    st.session_state.secret = 69
if "tries" not in st.session_state:
    st.session_state.tries = 0

# 玩家輸入（只允許 1~1000 的整數）
guess = st.number_input("請輸入你的猜測：", min_value=1, max_value=1000, step=1)
submit = st.button("送出")

# 判斷結果
if submit:
    st.session_state.tries += 1
    if guess > st.session_state.secret:
        st.warning("你是傻逼嗎?太大了")
    elif guess < st.session_state.secret:
        st.warning("你的腦子裝屎嗎?太小了")
    else:
        st.success(f"✅ 終於答對了 你找回你的腦子了嗎?答案是 {st.session_state.secret}，你總共猜了 {st.session_state.tries} 次")
        # 猜中後提供再玩一次
        if st.button("再玩一次"):
            st.session_state.secret = random.randint(1, 1000)
            st.session_state.tries = 0
            st.rerun()
