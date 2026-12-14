import streamlit as st

from database import initialize_database, save_contact_message


def inject_styles() -> None:
    """Apply the original Northstar visual style without separate asset files."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

        :root {
          --ink: #202b38;
          --muted: #647181;
          --paper: #fbfaf7;
          --accent: #d7f36a;
          --line: #e8e7e1;
          --blue: #163a55;
        }

        [data-testid="stAppViewContainer"] {
          background: var(--paper);
          color: var(--ink);
          font-family: "DM Sans", sans-serif;
        }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stSidebar"] { display: none; }
        .block-container {
          max-width: 1120px;
          padding: 1.25rem 1.5rem 2rem;
        }
        h1, h2, h3 {
          color: var(--ink);
          font-family: "Manrope", sans-serif !important;
          letter-spacing: -0.055em;
          line-height: 1.12;
        }
        .brand {
          color: var(--ink);
          font: 800 1.45rem "Manrope", sans-serif;
          letter-spacing: -0.07em;
          padding-top: .28rem;
        }
        .brand span { color: #76921c; }
        .st-key-topbar {
          border-bottom: 1px solid rgb(32 43 56 / 9%);
          margin-bottom: 1.5rem;
          padding: .2rem 0 .75rem;
        }
        [data-testid="stRadio"] [role="radiogroup"] {
          justify-content: flex-end;
          gap: .35rem;
        }
        [data-testid="stRadio"] label {
          border-radius: 999px;
          color: var(--muted);
          padding: .35rem .85rem;
          transition: background .16s ease, color .16s ease;
        }
        [data-testid="stRadio"] label:has(input:checked) {
          background: #e9eddb;
          color: var(--ink);
        }
        [data-testid="stRadio"] label p { font-size: .9rem; }
        .eyebrow {
          color: #758b35;
          font-size: .76rem;
          font-weight: 700;
          letter-spacing: .16em;
          margin: 0 0 .9rem;
          text-transform: uppercase;
        }
        .hero-title {
          color: white;
          font: 600 clamp(3rem, 8vw, 6rem)/1.04 "Manrope", sans-serif;
          letter-spacing: -.06em;
          margin: 0 0 1.25rem;
        }
        .hero-title span { color: var(--accent); }
        .hero-copy {
          color: rgb(255 255 255 / 76%);
          font-size: clamp(1rem, 2vw, 1.15rem);
          max-width: 510px;
        }
        .st-key-hero {
          background:
            radial-gradient(circle at 92% 18%, transparent 0 12rem, rgb(215 243 106 / 12%) 12.05rem 12.1rem, transparent 12.15rem),
            radial-gradient(circle at 98% 5%, transparent 0 16rem, rgb(215 243 106 / 12%) 16.05rem 16.1rem, transparent 16.15rem),
            var(--blue);
          border-radius: 3px;
          color: white;
          margin: 0 0 4.5rem;
          min-height: 390px;
          overflow: hidden;
          padding: clamp(2.5rem, 7vw, 5.5rem);
        }
        .st-key-hero [data-testid="stVerticalBlock"] { gap: .7rem; }
        .st-key-hero .eyebrow { color: var(--accent); }
        .st-key-hero [data-testid="stButton"] button {
          background: var(--accent);
          border: 0;
          color: var(--ink);
          font-weight: 700;
          margin-top: .75rem;
        }
        .st-key-hero [data-testid="stButton"] button:hover {
          background: #e2ff78;
          border: 0;
          color: var(--ink);
          transform: translateY(-2px);
        }
        .section-center { text-align: center; }
        .section-center p:not(.eyebrow) {
          color: var(--muted);
          margin-left: auto;
          margin-right: auto;
          max-width: 580px;
        }
        .page-heading {
          font: 600 clamp(2.8rem, 7vw, 5.5rem)/1.06 "Manrope", sans-serif;
          letter-spacing: -.06em;
          margin: .2rem 0 1.2rem;
        }
        .page-heading span { color: #819d32; }
        .page-lead {
          color: var(--muted);
          font-size: 1.1rem;
          max-width: 520px;
        }
        .st-key-story-card, .st-key-contact-card {
          background: #fff;
          border: 1px solid var(--line);
          border-radius: 3px;
          padding: clamp(1.5rem, 5vw, 3.5rem);
        }
        .story-mark {
          color: #e3e7d8;
          font: 800 7rem/1 "Manrope", sans-serif;
          letter-spacing: -.12em;
        }
        .st-key-footer {
          border-top: 1px solid var(--line);
          color: var(--muted);
          margin-top: 4rem;
          padding-top: 1.2rem;
          text-align: center;
        }
        [data-testid="stForm"] {
          background: white;
          border: 1px solid var(--line);
          border-radius: 3px;
          padding: clamp(1.25rem, 4vw, 2.5rem);
        }
        [data-testid="stForm"] [data-testid="stFormSubmitButton"] button {
          background: var(--accent);
          border: 0;
          color: var(--ink);
          font-weight: 700;
        }
        @media (max-width: 640px) {
          .block-container { padding: .8rem 1rem 1.5rem; }
          .st-key-hero { margin-bottom: 3rem; min-height: 340px; }
          [data-testid="stRadio"] label { padding: .3rem .55rem; }
          [data-testid="stRadio"] label p { font-size: .82rem; }
          .story-mark { font-size: 5rem; }
        }
        @media (prefers-reduced-motion: reduce) {
          *, *::before, *::after {
            scroll-behavior: auto !important;
            transition-duration: .01ms !important;
          }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_navigation() -> str:
    left, right = st.columns([1, 2], vertical_alignment="center")
    with left:
        st.markdown('<div class="brand">Northstar<span>.</span></div>', unsafe_allow_html=True)
    with right:
        return st.radio(
            "Navigate",
            ("Home", "About", "Contact"),
            horizontal=True,
            label_visibility="collapsed",
            key="page_nav",
        )


def go_to_about() -> None:
    st.session_state["page_nav"] = "About"


def render_home() -> None:
    with st.container(key="hero"):
        st.markdown('<p class="eyebrow">A simple place to start</p>', unsafe_allow_html=True)
        st.markdown(
            '<h1 class="hero-title">Make room for<br><span>what’s next.</span></h1>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p class="hero-copy">A clean, considered foundation for sharing your work and building something meaningful.</p>',
            unsafe_allow_html=True,
        )
        st.button(
            "Discover our story  →",
            on_click=go_to_about,
            type="primary",
        )

    st.markdown(
        """
        <div class="section-center">
          <p class="eyebrow">Clear by design</p>
          <h2>Good ideas deserve<br>a thoughtful home.</h2>
          <p>Northstar is a simple starting point for your next project. Make it your own, add your voice, and share what matters.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    st.markdown('<p class="section-center"><strong>Let’s talk →</strong></p>', unsafe_allow_html=True)


def render_about() -> None:
    st.markdown('<p class="eyebrow">About Northstar</p>', unsafe_allow_html=True)
    st.markdown(
        '<h1 class="page-heading">Built for the<br><span>next chapter.</span></h1>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="page-lead">Every great project starts with a clear direction. This is a place to share yours.</p>',
        unsafe_allow_html=True,
    )
    st.write("")
    with st.container(key="story-card"):
        left, right = st.columns([0.8, 1.2], gap="large")
        with left:
            st.markdown('<p class="eyebrow">Our approach</p>', unsafe_allow_html=True)
            st.markdown('<div class="story-mark">N.</div>', unsafe_allow_html=True)
        with right:
            st.subheader("Simple, intentional, and ready to grow.")
            st.write(
                "Northstar is a lightweight website starter designed to keep the "
                "focus on your ideas. Use this page to tell visitors who you are, "
                "what you do, and what guides your work."
            )
            st.write(
                "Replace this sample copy with your own story and make the site "
                "a reflection of your team, business, or personal project."
            )


def render_contact() -> None:
    st.markdown('<p class="eyebrow">Get in touch</p>', unsafe_allow_html=True)
    st.markdown(
        '<h1 class="page-heading">Good things start<br><span>with a hello.</span></h1>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="page-lead">Have a question or an idea to explore? We’d be glad to hear from you.</p>',
        unsafe_allow_html=True,
    )

    st.write("")
    with st.container(key="contact-card"):
        st.markdown('<p class="eyebrow">Say hello</p>', unsafe_allow_html=True)
        st.subheader("Let’s start a conversation.")
        st.write("Reach out and tell us a little about what you have in mind.")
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
    st.set_page_config(page_title="Northstar", page_icon="✦", layout="wide")
    initialize_database()
    inject_styles()

    with st.container(key="topbar"):
        page = render_navigation()

    if page == "Home":
        render_home()
    elif page == "About":
        render_about()
    else:
        render_contact()

    with st.container(key="footer"):
        st.caption("Northstar.  ·  Thoughtful work. Made for what’s next.")


if __name__ == "__main__":
    main()
