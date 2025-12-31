import base64
import os
import streamlit as st

from utils_plot import get_figure_from_vertices_and_edges

def load_css():
    css_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "css", "style.css")
    try:
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass  # CSS is missing


def add_logo():
    """Add logo in the sidebar"""
    logo_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "images", "logo.png")
    
    if os.path.exists(logo_path):
        # Use the logo
        with open(logo_path, "rb") as f:
            data = f.read()
        encoded = base64.b64encode(data).decode()
        
        st.markdown(
            f"""
            <style>
                [data-testid="stSidebarNav"] {{
                    background-image: url(data:image/png;base64,{encoded});
                    background-repeat: no-repeat;
                    padding-top: 240px;
                    background-position: center 20px;
                    background-size: 150px;
                }}
                [data-testid="stSidebarNav"]::before {{
                    content: "Platonic solids";
                    display: block;
                    text-align: center;
                    font-family: var(--font-title);
                    font-weight: 600;
                    color: var(--text-primary);
                    font-size: 1.5rem;
                    margin-top: 10px;
                    margin-bottom: 10px;
                    background: linear-gradient(135deg, #0C5715 0%, #7EEA8C 100%);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    background-clip: text;
                }}
            </style>
            """,
            unsafe_allow_html=True,
        )
    else:
        # No logo
        st.markdown(
            """
            <style>
                [data-testid="stSidebarNav"] {
                    padding-top: 80px;
                }
                [data-testid="stSidebarNav"]::before {
                    content: "Platonic solids";
                    display: block;
                    text-align: center;
                    font-family: var(--font-title);
                    font-weight: 600;
                    color: var(--text-primary);
                    font-size: 1.5rem;
                    margin-top: 20px;
                    margin-bottom: 10px;
                    background: linear-gradient(135deg, #0C5715 0%, #7EEA8C 100%);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    background-clip: text;
                }
            </style>
            """,
            unsafe_allow_html=True,
        )


def display_init():
    load_css()
    add_logo()

def set_solid(solid_getter, title, url_end):
    # Page configuration
    st.set_page_config(page_title=title, page_icon="🔍")

    # Set style and logo
    display_init()

    st.markdown(f"""
    <h1><span>{title}</span></h1>
    """, unsafe_allow_html=True)

    # Get solid data
    vertices, edges = solid_getter()

    # Show figure
    fig = get_figure_from_vertices_and_edges(vertices, edges)
    st.plotly_chart(fig, width='content', height='content')

    st.markdown("---")
    st.markdown(f"More details here : [{title}](https://en.wikipedia.org/wiki/{url_end})")
