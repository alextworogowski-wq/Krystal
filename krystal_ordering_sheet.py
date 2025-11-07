import streamlit as st

st.title("🥦 Krystal Vendor Ordering Sheet Guide")

# Step 1: Choose order day
order_day = st.selectbox("Which day are you placing the order on?", 
                         ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"])

# Delivery mapping
delivery_schedule = {
    "Sunday": ["Monday", "Tuesday"],
    "Monday": ["Wednesday"],
    "Tuesday": ["Thursday"],
    "Wednesday": ["Friday"],
    "Thursday": ["Saturday"]
}

# Build-to numbers (pars)
build_to = {
    "Broccoli": 6,
    "Carrot half moon": 2,
    "Squash yellow": 1,
    "Squash green": 1,
    "Red pepper": 2,
    "Green pepper": 2,
    "1 inch cut onion": 2,
    "Carrot matchsticks": 2,
    "Cabbage shredded": 2,
    "1/2 inch cut onion": 2,
    "Brussel sprouts": 1,
    "Scallions": 1
}

# Units per item
units = {
    "Broccoli": "boxes",
    "Carrot half moon": "1/3 pans",
    "Squash yellow": "1/3 pans",
    "Squash green": "1/3 pans",
    "Red pepper": "1/3 pans",
    "Green pepper": "1/3 pans",
    "1 inch cut onion": "1/3 pans",
    "Carrot matchsticks": "1/2 pans",
    "Cabbage shredded": "1/2 pans",
    "1/2 inch cut onion": "1/3 pans",
    "Brussel sprouts": "2/3 pans",
    "Scallions": "boxes"
}

# Step 2: Gather inventory on hand
st.header("Current Inventory on Hand")
on_hand = {}
for item in build_to:
    on_hand[item] = st.number_input(f"{item} ({units[item]} on hand):", min_value=0.0, step=0.5)

# Step 3: If Sunday, also ask what’s coming in Monday
incoming_monday = {}
if order_day == "Sunday":
    st.header("Incoming Product for Monday (what’s already being delivered)")
    for item in build_to:
        incoming_monday[item] = st.number_input(f"{item} coming in Monday ({units[item]}):", min_value=0.0, step=0.5)

if st.button("Calculate Order"):
    st.subheader("📦 Order Summary")

    delivery_days = delivery_schedule[order_day]

    for day in delivery_days:
        st.write(f"### {day} Order")
        for item, par in build_to.items():
            if order_day == "Sunday" and day == "Tuesday":
                to_order = par - (on_hand[item] + incoming_monday[item])
            else:
                to_order = par - on_hand[item]
            to_order = max(0, to_order)
            st.write(f"- {item}: **{to_order} {units[item]}**")
