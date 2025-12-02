import streamlit as st
import random

LETTERS = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]
NUMBERS = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
SYMBOLS = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '+', '=', '[', ']', '{', '}', ';', ':', ',', '.', '<', '>', '/', '?']


st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #1f1c2c, #928dab);
        color: #f0f2f6;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    h1 {
        color: #ffffff;
        text-align: center;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
    }
    h2 {
        color: #cccccc;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    div[data-testid="stForm"] label {
        color: #e0e0e0;
        font-weight: 600;
    }
    div.stButton > button {
        background-color: #38a169;
        color: white;
        font-weight: bold;
        padding: 10px 24px;
        border-radius: 8px;
        border: none;
        transition: background-color 0.3s ease;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        width: 100%;
        margin-top: 15px;
    }
    div.stButton > button:hover {
        background-color: #27784f;
    }
    [data-testid="stCodeBlock"] {
        background-color: #1a202c;
        border: 2px solid #4a5568;
        border-radius: 8px;
        padding: 20px;
        font-size: 1.25rem;
        color: #48bb78;
        text-align: center;
        font-family: monospace;
        user-select: all;
        margin-top: 1rem;
    }
    .block-container {
        max-width: 700px;
        padding: 1rem;
    }
</style>
""", unsafe_allow_html=True)


def generate_password(num_letters, num_numbers, num_symbols):
    password_list = []

    for _ in range(num_letters):
        password_list.append(random.choice(LETTERS))

    for _ in range(num_numbers):
        password_list.append(random.choice(NUMBERS))

    for _ in range(num_symbols):
        password_list.append(random.choice(SYMBOLS))

    random.shuffle(password_list)

    return "".join(password_list)


st.title("🛡️ REAPER Password Generator")
st.header("Create Highly Secure Passwords in Seconds")

with st.form(key='password_form'):
    st.markdown("---")
    col1, col2, col3 = st.columns(3)

    with col1:
        input_letters = st.number_input(
            "Number of Letters",
            min_value=0,
            value=8,
            step=1,
            key='letters'
        )
    with col2:
        input_numbers = st.number_input(
            "Number of Numbers",
            min_value=0,
            value=4,
            step=1,
            key='numbers'
        )
    with col3:
        input_symbols = st.number_input(
            "Number of Symbols",
            min_value=0,
            value=4,
            step=1,
            key='symbols'
        )

    generate_button = st.form_submit_button("Generate Password")

st.markdown("---")

if generate_button:
    total_length = input_letters + input_numbers + input_symbols
    if total_length == 0:
        st.error("Please specify at least one character type to generate a password.")
    else:
        new_password = generate_password(
            int(input_letters),
            int(input_numbers),
            int(input_symbols)
        )
        st.session_state['generated_password'] = new_password

if 'generated_password' in st.session_state:
    st.subheader("Your Generated Password:")
    st.code(st.session_state['generated_password'], language='text')
    st.success(f"Password Length: {len(st.session_state['generated_password'])} characters. Click 'Generate Password' again for a new one!")

st.markdown("""
<div style="text-align: center; margin-top: 30px; color: #a0aec0;">
    <p>Thank you for using the REAPER Password Generator!</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.title("How to Run")
st.sidebar.info("""
1. Save the code above as `app.py`.
2. Open your terminal in the same directory.
3. Run the command:
   `streamlit run app.py`
""")
