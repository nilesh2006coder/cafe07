import streamlit as st

st.title("cafe")
st.text("welcome to our cafe")

st.title("chai")

chai_prices = {
    "Masala Chai": 40,
    "Ginger Chai": 35,
    "Cardamom Chai": 45,
    "Tulsi Chai": 30,
    "Lemon Chai": 35,
}

chai = st.selectbox("your fav chai:", list(chai_prices))
st.write(f"You choose: {chai}. excellent choice!")
st.write(f"Price: ₹{chai_prices[chai]}")

with st.expander("Click here to brew your chai"):
    st.write("brewing your chai...")
    st.image("https://hips.hearstapps.com/hmg-prod/images/masala-chai-horizontal-1-jpg-1598453328.jpg?crop=0.673xw:1.00xh;0.192xw,0&resize=1200:*", width=300)
st.success("your chai has been brewed!")

st.title("chocolate")

chocolate_prices = {
    "Dairy Milk": 20,
    "Kit Kat": 15,
    "Perk": 10,
    "Munch": 25,
    "Bournville": 30
}

chocalate = st.selectbox("your fav chocolate:", list(chocolate_prices))
st.write(f"You choose: {chocalate}. excellent choice!")
st.write(f"Price: ₹{chocolate_prices[chocalate]}")


st.title("shakes")

shake_prices = {
    "Vanilla Shake": 50,
    "Chocolate Shake": 60,
    "Strawberry Shake": 55,
    "Mango Shake": 65,
}

shake = st.selectbox("your fav shake:", list(shake_prices))
st.write(f"You choose: {shake}. excellent choice!")
st.write(f"Price: ₹{shake_prices[shake]}")
