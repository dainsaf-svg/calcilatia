import streamlit as st

st.set_page_config(page_title="Calcilatia", page_icon="🏛️", layout="centered")

#  Background
st.markdown(
    """
    <style>
    .stApp {
        background: Black Minimal(to right, #0f172a, #1e293b);
    }

    h1 {
        text-align: center;
        color: #38bdf8;
        animation: glow 2s infinite alternate;
    }

    @keyframes glow {
        from { text-shadow: 0 0 10px #38bdf8; }
        to { text-shadow: 0 0 25px #38bdf8; }
    }

    /* ✨ Fade-in animation */
    .fade-in {
        animation: fadeIn 1.2s ease-in;
    }

    @keyframes fadeIn {
        0% { opacity: 0; transform: translateY(10px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🏛️ Roman to Integer Converter")
st.write("Convert Roman numerals into integers instantly ⚡")
st.info("Examples: IX = 9 | XIV = 14 | MCM = 1900")


def roman_to_int(numeral):
    final_answer = 0

    if "CM" in numeral:
        final_answer += 900
        numeral = numeral.replace("CM", "")
    if "CD" in numeral:
        final_answer += 400
        numeral = numeral.replace("CD", "")
    if "XC" in numeral:
        final_answer += 90
        numeral = numeral.replace("XC", "")
    if "XL" in numeral:
        final_answer += 40
        numeral = numeral.replace("XL", "")
    if "IX" in numeral:
        final_answer += 9
        numeral = numeral.replace("IX", "")
    if "IV" in numeral:
        final_answer += 4
        numeral = numeral.replace("IV", "")

    for i in numeral:
        if i == "M":
            final_answer += 1000
        elif i == "D":
            final_answer += 500
        elif i == "C":
            final_answer += 100
        elif i == "L":
            final_answer += 50
        elif i == "X":
            final_answer += 10
        elif i == "V":
            final_answer += 5
        elif i == "I":
            final_answer += 1

    return final_answer


# 🎯 Center input
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    roman = st.text_input("Enter Roman numeral:")


# 🔢 Result with animation
if roman:
    result = roman_to_int(roman.upper())

    st.markdown(
        f"""
        <div class="fade-in" style="
            background-color:#111827;
            padding:25px;
            border-radius:15px;
            text-align:center;
            color:white;
            font-size:24px;
            margin-top:20px;
            box-shadow: 0px 4px 12px rgba(0,0,0,0.3);
        ">
            🔢 Result: {result}
        </div>
        """,
        unsafe_allow_html=True
    )


# ⚙️ Sidebar
st.sidebar.title("⚙️ About")
st.sidebar.write("Roman Numeral Converter built with Streamlit 🚀")