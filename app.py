import streamlit as st
import pandas as pd
import re
from datetime import date

st.set_page_config(
    page_title="Gaming Tournament Registration",
    page_icon="🎮",
    layout="centered"
)

st.title("🎮 Gaming Tournament Registration System")
st.write("Register for the upcoming gaming tournament by filling in the details below.")

if "registered_users" not in st.session_state:
    st.session_state.registered_users = []


def validate_name(name):
    pattern = r"^[A-Za-z ]{2,50}$"
    return re.fullmatch(pattern, name.strip()) is not None


def validate_email(email):
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.fullmatch(pattern, email.strip()) is not None


def validate_phone(phone):
    pattern = r"^[6-9][0-9]{9}$"
    return re.fullmatch(pattern, phone.strip()) is not None


def validate_gamertag(gamertag):
    pattern = r"^[A-Za-z0-9_]{3,20}$"
    return re.fullmatch(pattern, gamertag.strip()) is not None


def validate_player_id(player_id):
    pattern = r"^GAM[0-9]{4}$"
    return re.fullmatch(pattern, player_id.strip()) is not None


with st.form("gaming_registration_form"):

    st.subheader("📝 Player Registration")

    full_name = st.text_input(
        "Full Name *",
        placeholder="Enter your full name"
    )

    email = st.text_input(
        "Email Address *",
        placeholder="example@gmail.com"
    )

    phone = st.text_input(
        "Phone Number *",
        placeholder="Enter 10-digit phone number"
    )

    gamertag = st.text_input(
        "Gamer Tag *",
        placeholder="Example: ShadowX"
    )

    player_id = st.text_input(
        "Player ID *",
        placeholder="Example: GAM1234"
    )

    age = st.number_input(
        "Age *",
        min_value=13,
        max_value=60,
        value=18,
        step=1
    )

    gender = st.radio(
        "Gender *",
        ["Male", "Female", "Other"]
    )

    game = st.selectbox(
        "Select Game *",
        [
            "Fortnite",
            "Valorant",
            "Counter-Strike 2",
            "PUBG",
            "Minecraft"
        ]
    )

    tournament_date = st.date_input(
        "Tournament Date *",
        min_value=date.today()
    )

    game_modes = st.multiselect(
        "Preferred Game Modes *",
        [
            "Solo",
            "Duo",
            "Squad",
            "Team Deathmatch",
            "Battle Royale"
        ]
    )

    experience = st.text_area(
        "Gaming Experience",
        placeholder="Describe your gaming experience..."
    )

    terms = st.checkbox(
        "I agree to the tournament rules and conditions. *"
    )

    submit = st.form_submit_button(
        "🎮 Register Player"
    )


if submit:

    errors = []

    if not full_name.strip():
        errors.append("Please enter your full name.")

    if not email.strip():
        errors.append("Please enter your email address.")

    if not phone.strip():
        errors.append("Please enter your phone number.")

    if not gamertag.strip():
        errors.append("Please enter your gamer tag.")

    if not player_id.strip():
        errors.append("Please enter your player ID.")

    if not game_modes:
        errors.append("Please select at least one game mode.")

    if not terms:
        errors.append("Please agree to the tournament rules and conditions.")

    if full_name.strip() and not validate_name(full_name):
        errors.append(
            "Invalid name. Name should contain only letters and spaces."
        )

    if email.strip() and not validate_email(email):
        errors.append(
            "Please enter a valid email address."
        )

    if phone.strip() and not validate_phone(phone):
        errors.append(
            "Please enter a valid 10-digit Indian phone number."
        )

    if gamertag.strip() and not validate_gamertag(gamertag):
        errors.append(
            "Invalid gamer tag. Use 3-20 letters, numbers, or underscores."
        )

    if player_id.strip() and not validate_player_id(player_id):
        errors.append(
            "Invalid Player ID. Format must be GAM followed by 4 digits."
        )

    for user in st.session_state.registered_users:
        if user["Player ID"] == player_id.strip():
            errors.append("This Player ID is already registered.")
            break

    if errors:

        st.error("❌ Registration failed. Please correct the following:")

        for error in errors:
            st.warning(error)

    else:

        registration_record = {
            "Full Name": full_name.strip(),
            "Email": email.strip(),
            "Phone": phone.strip(),
            "Gamer Tag": gamertag.strip(),
            "Player ID": player_id.strip(),
            "Age": age,
            "Gender": gender,
            "Game": game,
            "Tournament Date": tournament_date,
            "Game Modes": ", ".join(game_modes),
            "Gaming Experience": experience.strip()
        }

        st.session_state.registered_users.append(
            registration_record
        )

        st.success("Registration completed successfully! 🎉")
        st.balloons()


if st.session_state.registered_users:

    st.divider()

    st.subheader("📋 Registered Players")

    registered_df = pd.DataFrame(
        st.session_state.registered_users
    )

    st.dataframe(
        registered_df,
        use_container_width=True
    )

    st.info(
        f"Total Registered Players: "
        f"{len(registered_df)}"
    )

