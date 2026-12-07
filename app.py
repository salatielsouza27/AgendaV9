import streamlit as st

from database.connection import Base
from database.connection import engine

import database.models

Base.metadata.create_all(
    bind=engine
)

st.set_page_config(
    page_title="BeautySchedule V9",
    layout="wide"
)

st.title("BeautySchedule V9")

st.success(
    "Sistema iniciado com sucesso."
)
