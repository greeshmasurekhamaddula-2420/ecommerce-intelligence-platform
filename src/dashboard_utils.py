from pathlib import Path
import streamlit as st

DASHBOARD_PATH = Path("dashboard")


def show_dashboard(folder_name):
    folder = DASHBOARD_PATH / folder_name

    if not folder.exists():
        st.error(f"{folder_name} not found.")
        return

    images = sorted(folder.glob("*.png"))

    if not images:
        st.warning("No charts available.")
        return

    # Display two charts per row
    for i in range(0, len(images), 2):

        col1, col2 = st.columns(2)

        with col1:
            image = images[i]
            title = image.stem.replace("_", " ").title()
            st.subheader(title)
            st.image(str(image), use_container_width=True)

        if i + 1 < len(images):
            with col2:
                image = images[i + 1]
                title = image.stem.replace("_", " ").title()
                st.subheader(title)
                st.image(str(image), use_container_width=True)

        st.divider()