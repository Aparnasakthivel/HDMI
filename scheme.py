import streamlit as st
import database as db

class Scheme:
    def add_scheme(self):
        name = st.text_input("Scheme Name")
        description = st.text_area("Description")
        eligibility = st.text_input("Eligibility")
        if st.button("Add Scheme"):
            db.add_scheme(name, description, eligibility)
            st.success("Scheme added successfully!")

    def update_scheme(self):
        # similar to patient update
        pass

    def delete_scheme(self):
        # similar to patient delete
        pass

    def show_all_schemes(self):
        schemes = db.get_all_schemes()
        st.table(schemes)

    def search_scheme(self):
        name = st.text_input("Enter scheme name to search")
        if st.button("Search"):
            results = db.search_scheme(name)
            st.table(results)
