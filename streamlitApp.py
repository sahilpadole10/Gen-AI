import streamlit as st
import pandas as pd
st.markdown("""
<style>
.title {
    text-align: center;
    font-size: 50px;
    font-weight: bold;
    color: white;
}
</style>

<h1 class="title">Sahil Padole</h1>
""", unsafe_allow_html=True)
st.title("what's on your mind today ?")
input_text = st.text_input("Ask anything")

name = st.text_input("Enter Your Name:")
if st.button("Greet"):
     st.success(f"Hellow, {name}!")

upload_file = st.file_uploader("upload a csv",type= 'csv')
if upload_file:
      df = pd.read_csv(upload_file)
      st.dataframe(df)

st.header("This is a header")
st.subheader("This is a subheader")
st.markdown("**Bold**, *Italic, Code [Link] (https://streamlit.io)")
st.code("for i in range(5): print(i)", language="python")

st.text_input("What's your name?") 

st.text_area("Write something...")

st.number_input("Pick a number", min_value=0, max_value=100) 

st.slider("Choose a range", 0, 100)

st.selectbox("Select a fruit", ["Apple", "Banana", "Mango"])

st.multiselect("Choose toppings", ["Cheese", "Tomato", "Olives"])

st.radio("Pick one", ["Option A", "Option B"])

st.checkbox("I agree to the terms")



option = st.radio("Choose view", ["Show chart", "Show table"])

if option == "Show chart":
    st.write("Displaying chart...")
elif option == "Show table":
    st.write("Displaying table...")

with st.form("login_form"):
   username = st.text_input("Username")
   password = st.text_input("Password", type="password")
   submitted = st.form_submit_button("Login")

if submitted:
    st.success(f"Welcome, {username}!")

st.image("https://th.bing.com/th/id/OIP.TlEd1P3_Q4NqsviyCGXAnQHaHY?w=175&h=180&c=7&r=0&o=7&pid=1.7&rm=3", caption="Sample Image")

st.video("https://www.youtube.com/watch?v=VqgUkExPvLY")
st.sidebar.title("Navigation")
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Electrical Dashboard", layout="wide")

st.title("⚡ Electrical Dashboard")

# Sidebar
st.sidebar.header("Controls")

option = st.sidebar.radio(
    "Choose View",
    ["Dashboard", "Chart", "Table", "Statistics"]
)

# Sample data
df = pd.DataFrame({
    "Voltage": np.random.randint(210, 250, 20),
    "Current": np.random.uniform(1, 10, 20).round(2),
})

df["Power"] = (df["Voltage"] * df["Current"]).round(2)

if option == "Dashboard":
    col1, col2, col3 = st.columns(3)

    col1.metric("Average Voltage", f"{df['Voltage'].mean():.1f} V")
    col2.metric("Average Current", f"{df['Current'].mean():.2f} A")
    col3.metric("Average Power", f"{df['Power'].mean():.2f} W")

elif option == "Chart":
    st.subheader("Voltage Chart")
    st.line_chart(df["Voltage"])

    st.subheader("Current Chart")
    st.area_chart(df["Current"])

    st.subheader("Power Chart")
    st.bar_chart(df["Power"])

elif option == "Table":
    st.subheader("Electrical Data")
    st.dataframe(df)

elif option == "Statistics":
    st.subheader("Statistics")
    st.write(df.describe())

# Download button
csv = df.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download CSV",
    csv,
    "electrical_data.csv",
    "text/csv"
)