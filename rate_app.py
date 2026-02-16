import streamlit as st
import requests

#Select base-currency
currency_option = st.text_input("通貨コードを入力してください", "EUR")
st.write(currency_option, "を選択中")

num = st.number_input("金額を入力してください")
input_number = str(num)
st.write("入力金額：", input_number, currency_option)

@st.cache_data
def get_exchange_rate(base, target):
    url = f"https://api.frankfurter.app/latest?from={base}&to={target}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        rate = data["rates"][target]
        return rate
    else:
        st.write(f"{currency_option}は非対応です")
        st.stop()

#Get currency rate
rate = get_exchange_rate(currency_option,"JPY")
st.write(f"1 {currency_option} = {rate} JPY")

#Calculate user's input
JPY_amount = num * rate
st.write(f"{input_number} {currency_option} = {JPY_amount:.2f} JPY")