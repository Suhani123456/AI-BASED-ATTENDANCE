import streamlit as st
from pymongo import MongoClient
import random

# MongoDB Connection
client = MongoClient(
    "mongodb://127.0.0.1:27017/?directConnection=true&serverSelectionTimeoutMS=2000&appName=mongosh+2.8.3"
)

db = client["attendance_system"]
users = db["users"]

# Session State
if "login" not in st.session_state:
    st.session_state.login = False

if "email" not in st.session_state:
    st.session_state.email = ""

# Sidebar
menu = st.sidebar.selectbox(
    "Menu",
    ["Home", "SignIn", "SignUp", "Dashboard", "Profile"]
)

# HOME
if menu == "Home":

    st.title("🤖 AI Attendance System")
    st.write("Welcome to Smart Attendance System")
    st.image(
        "https://cdn-icons-png.flaticon.com/512/4712/4712035.png",
        width=200
    )
    st.success("Use Sidebar to Navigate")

# LOGIN
elif menu == "SignIn":

    st.title("🔐 Login Page")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("SignIn"):

        user = users.find_one(
            {"email": email, "password": password}
        )

        if user:

            st.session_state.login = True
            st.session_state.email = email

            st.success("Login Successful 🎉")

        else:

            st.error("Invalid Email or Password")

# REGISTER
elif menu == "SignUp":

    st.title("📝 Register Page")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input(
        "Password",
        type="password"
    )

    live_photo = st.camera_input(
        "Upload Your Live Picture"
    )

    if st.button("SignUp"):

        if name and email and password and live_photo:

            old = users.find_one(
                {"email": email}
            )

            if old:

                st.error("Email already exists")

            else:

                count = random.randrange(1, 10000)

                filename = "img" + str(count) + ".jpg"

                with open(filename, "wb") as f:

                    f.write(
                        live_photo.getvalue()
                    )

                users.insert_one({

                    "name": name,
                    "email": email,
                    "password": password,
                    "photo": filename

                })

                st.success(
                    "Registration Successful 🎉"
                )

        else:

            st.error("Fill all fields")

# DASHBOARD
elif menu == "Dashboard":

    st.title("📊 Dashboard")

    if st.button(
        "📷 Start AI Attendance"
    ):

        st.info(
            "AI Attendance Started"
        )

    if st.button(
        "📅 View Attendance"
    ):

        st.success(
            "Today Attendance : 85%"
        )

# PROFILE PAGE
elif menu == "Profile":

    st.header(
        "🤖 AI BASED ATTENDANCE SYSTEM"
    )

    if not st.session_state.login:

        st.warning(
            "Please Login First"
        )

    else:

        c1, c2, c3 = st.columns(3)

        # CHANGE PASSWORD
        with c1:

            if st.button(
                "CHANGE PASSWORD",
                use_container_width=True
            ):

                old_pass = st.text_input(
                    "Old Password",
                    type="password"
                )

                new_pass = st.text_input(
                    "New Password",
                    type="password"
                )

                if st.button(
                    "Update Password"
                ):

                    user = users.find_one({

                        "email":
                        st.session_state.email,

                        "password":
                        old_pass

                    })

                    if user:

                        users.update_one(

                            {
                                "email":
                                st.session_state.email
                            },

                            {
                                "$set":
                                {
                                    "password":
                                    new_pass
                                }
                            }

                        )

                        st.success(
                            "Password Changed"
                        )

                    else:

                        st.error(
                            "Old Password Wrong"
                        )

        # SEE PROFILE
        with c2:

            if st.button(
                "See Profile",
                use_container_width=True
            ):

                data = users.find_one({

                    "email":
                    st.session_state.email

                })

                st.success(
                    "User Profile"
                )

                st.text_input(
                    "Name",
                    data["name"]
                )

                st.text_input(
                    "Email",
                    data["email"]
                )

                st.text_input(
                    "Password",
                    data["password"]
                )

        # LOGOUT
        with c3:

            if st.button(
                "Logout",
                use_container_width=True
            ):

                st.session_state.login = False
                st.session_state.email = ""

                st.success(
                    "Logout Successful"
                )
