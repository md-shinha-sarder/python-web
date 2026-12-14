import streamlit as st

from database import initialize_database, save_contact_message


def render_home() -> None:
    st.title("Make room for what’s next.")
    st.write(
        "A clean, considered foundation for sharing your work and building "
        "something meaningful."
    )
    st.subheader("Good ideas deserve a thoughtful home.")
    st.write(
        "Northstar is a simple starting point for your next project. "
        "Make it your own, add your voice, and share what matters."
    )


def render_about() -> None:
    st.title("Built for the next chapter.")
    st.write("Every great project starts with a clear direction.")
    st.subheader("Simple, intentional, and ready to grow.")
    st.write(
        "Northstar is a lightweight website starter designed to keep the "
        "focus on your ideas. Use this page to tell visitors who you are, "
        "what you do, and what guides your work."
    )
    st.write(
        "Replace this sample copy with your own story and make the site a "
        "reflection of your team, business, or personal project."
    )


def render_contact() -> None:
    st.title("Good things start with a hello.")
    st.write("Have a question or an idea to explore? We’d be glad to hear from you.")

    with st.form("contact_form", clear_on_submit=True):
        name = st.text_input("Name", max_chars=100)
        email = st.text_input("Email", max_chars=254)
        message = st.text_area("Message", max_chars=5000)
        submitted = st.form_submit_button("Send message", type="primary")

    if submitted:
        try:
            save_contact_message(name=name, email=email, message=message)
        except ValueError as error:
            st.error(str(error))
        else:
            st.success("Thanks for reaching out. Your message has been received.")


def main() -> None:
    st.set_page_config(page_title="Northstar", page_icon="✦", layout="centered")
    initialize_database()

    st.sidebar.title("Northstar")
    page = st.sidebar.radio("Navigate", ("Home", "About", "Contact"))

    if page == "Home":
        render_home()
    elif page == "About":
        render_about()
    else:
        render_contact()

    st.divider()
    st.caption("Thoughtful work. Made for what’s next.")


if __name__ == "__main__":
    main()
