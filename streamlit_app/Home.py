import pandas as pd
import streamlit as st
from utils import display_init

# Page configuration
st.set_page_config(
    page_title="Platonic solids",
    page_icon="🧊",
    layout="wide",
)

# Set style and logo
display_init()

# Bottom part of the sidebar
# with st.sidebar:
#   pass

st.markdown("""
<h1><span>Platonic solids</span></h1>

Platonic solids are convex, regular polyhedra in three-dimensional euclidean space.

Being a regular polyhedron means that :
- the faces are congruent (identical in shape and size) 
- the faces are regular polygons (all angles congruent and all edges congruent) 
- the same number of faces meet at each vertex

There are only five such polyhedra : 
- tetrahedron
- cube
- octahedron
- dodecahedron
- icosahedron

""", unsafe_allow_html=True)

solid_properties = pd.DataFrame(
    {
        "Faces": [4, 6, 8, 12, 20],
        "Vertices": [4, 8, 6, 20, 12],
        "Edges": [6, 12, 12, 30, 30],
    },
    index=["Tetrahedron", "Cube", "Octahedron", "Dodecahedron", "Icosahedron"],
)

st.dataframe(solid_properties, width="content")

st.markdown("---")
# st.markdown("More infos and :star: at [github.com/gdarid/...](https://github.com/gdarid/...)")
st.markdown("More details on platonic solids here : [Wikipedia](https://en.wikipedia.org/wiki/Platonic_solid)")
