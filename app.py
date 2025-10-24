import streamlit as st
import database as db
from patient import Patient
from department import Department
from doctor import Doctor
from prescription import Prescription
from medical_test import Medical_Test
from scheme import Scheme   # <-- NEW SCHEME MODULE
import config
import sqlite3 as sql

# ----------------- VERIFICATION HELPERS -----------------

def verify_edit_mode_password():
    edit_mode_password = st.sidebar.text_input('Enter edit mode password', type='password', key="edit_mode")
    if edit_mode_password == config.edit_mode_password:
        st.sidebar.success('Verified')
        return True
    elif edit_mode_password == '':
        st.empty()
    else:
        st.sidebar.error('Invalid edit mode password')
        return False

def verify_dr_mls_access_code():
    dr_mls_access_code = st.sidebar.text_input('Enter doctor/MLS access code', type='password', key="mls_access")
    if dr_mls_access_code == config.dr_mls_access_code:
        st.sidebar.success('Verified')
        return True
    elif dr_mls_access_code == '':
        st.empty()
    else:
        st.sidebar.error('Invalid access code')
        return False

# ----------------- PATIENTS MODULE -----------------
def patients():
    st.header('PATIENTS')
    option_list = ['', 'Add patient', 'Update patient', 'Delete patient', 'Show complete patient record', 'Search patient']
    option = st.sidebar.selectbox('Select function', option_list, key="patients")
    p = Patient()
    if option in [option_list[1], option_list[2], option_list[3]] and verify_edit_mode_password():
        if option == option_list[1]:
            st.subheader('ADD PATIENT')
            p.add_patient()
        elif option == option_list[2]:
            st.subheader('UPDATE PATIENT')
            p.update_patient()
        elif option == option_list[3]:
            st.subheader('DELETE PATIENT')
            try:
                p.delete_patient()
            except sql.IntegrityError:
                st.error('This entry cannot be deleted as other records are using it.')
    elif option == option_list[4]:
        st.subheader('COMPLETE PATIENT RECORD')
        p.show_all_patients()
    elif option == option_list[5]:
        st.subheader('SEARCH PATIENT')
        p.search_patient()

# ----------------- DOCTORS MODULE -----------------
def doctors():
    st.header('DOCTORS')
    option_list = ['', 'Add doctor', 'Update doctor', 'Delete doctor', 'Show complete doctor record', 'Search doctor']
    option = st.sidebar.selectbox('Select function', option_list, key="doctors")
    dr = Doctor()
    if option in [option_list[1], option_list[2], option_list[3]] and verify_edit_mode_password():
        if option == option_list[1]:
            st.subheader('ADD DOCTOR')
            dr.add_doctor()
        elif option == option_list[2]:
            st.subheader('UPDATE DOCTOR')
            dr.update_doctor()
        elif option == option_list[3]:
            st.subheader('DELETE DOCTOR')
            try:
                dr.delete_doctor()
            except sql.IntegrityError:
                st.error('This entry cannot be deleted as other records are using it.')
    elif option == option_list[4]:
        st.subheader('COMPLETE DOCTOR RECORD')
        dr.show_all_doctors()
    elif option == option_list[5]:
        st.subheader('SEARCH DOCTOR')
        dr.search_doctor()

# ----------------- PRESCRIPTIONS MODULE -----------------
def prescriptions():
    st.header('PRESCRIPTIONS')
    option_list = ['', 'Add prescription', 'Update prescription', 'Delete prescription', 'Show prescriptions of a particular patient']
    option = st.sidebar.selectbox('Select function', option_list, key="prescriptions")
    m = Prescription()
    if option in [option_list[1], option_list[2], option_list[3]] and verify_dr_mls_access_code():
        if option == option_list[1]:
            st.subheader('ADD PRESCRIPTION')
            m.add_prescription()
        elif option == option_list[2]:
            st.subheader('UPDATE PRESCRIPTION')
            m.update_prescription()
        elif option == option_list[3]:
            st.subheader('DELETE PRESCRIPTION')
            m.delete_prescription()
    elif option == option_list[4]:
        st.subheader('PRESCRIPTIONS OF A PARTICULAR PATIENT')
        m.prescriptions_by_patient()

# ----------------- MEDICAL TESTS MODULE -----------------
def medical_tests():
    st.header('MEDICAL TESTS')
    option_list = ['', 'Add medical test', 'Update medical test', 'Delete medical test', 'Show medical tests of a particular patient']
    option = st.sidebar.selectbox('Select function', option_list, key="medical_tests")
    t = Medical_Test()
    if option in [option_list[1], option_list[2], option_list[3]] and verify_dr_mls_access_code():
        if option == option_list[1]:
            st.subheader('ADD MEDICAL TEST')
            t.add_medical_test()
        elif option == option_list[2]:
            st.subheader('UPDATE MEDICAL TEST')
            t.update_medical_test()
        elif option == option_list[3]:
            st.subheader('DELETE MEDICAL TEST')
            t.delete_medical_test()
    elif option == option_list[4]:
        st.subheader('MEDICAL TESTS OF A PARTICULAR PATIENT')
        t.medical_tests_by_patient()

# ----------------- DEPARTMENTS MODULE -----------------
def departments():
    st.header('DEPARTMENTS')
    option_list = ['', 'Add department', 'Update department', 'Delete department', 'Show complete department record', 'Search department', 'Show doctors of a particular department']
    option = st.sidebar.selectbox('Select function', option_list, key="departments")
    d = Department()
    if option in [option_list[1], option_list[2], option_list[3]] and verify_edit_mode_password():
        if option == option_list[1]:
            st.subheader('ADD DEPARTMENT')
            d.add_department()
        elif option == option_list[2]:
            st.subheader('UPDATE DEPARTMENT')
            d.update_department()
        elif option == option_list[3]:
            st.subheader('DELETE DEPARTMENT')
            try:
                d.delete_department()
            except sql.IntegrityError:
                st.error('This entry cannot be deleted as other records are using it.')
    elif option == option_list[4]:
        st.subheader('COMPLETE DEPARTMENT RECORD')
        d.show_all_departments()
    elif option == option_list[5]:
        st.subheader('SEARCH DEPARTMENT')
        d.search_department()
    elif option == option_list[6]:
        st.subheader('DOCTORS OF A PARTICULAR DEPARTMENT')
        d.list_dept_doctors()

# ----------------- HEALTH SCHEMES MODULE -----------------
def schemes():
    st.header('HEALTH SCHEMES')
    option_list = ['', 'Add scheme', 'Update scheme', 'Delete scheme', 'Show all schemes', 'Search scheme']
    option = st.sidebar.selectbox('Select function', option_list, key="schemes")
    s = Scheme()
    if option in [option_list[1], option_list[2], option_list[3]] and verify_edit_mode_password():
        if option == option_list[1]:
            st.subheader('ADD SCHEME')
            s.add_scheme()
        elif option == option_list[2]:
            st.subheader('UPDATE SCHEME')
            s.update_scheme()
        elif option == option_list[3]:
            st.subheader('DELETE SCHEME')
            try:
                s.delete_scheme()
            except sql.IntegrityError:
                st.error('This entry cannot be deleted as other records are using it.')
    elif option == option_list[4]:
        st.subheader('ALL HEALTH SCHEMES')
        s.show_all_schemes()
    elif option == option_list[5]:
        st.subheader('SEARCH SCHEME')
        s.search_scheme()

# ----------------- MAIN MENU -----------------
def home():
    db.db_init()
    option = st.sidebar.selectbox(
        'Select module',
        ['', 'Patients', 'Doctors', 'Prescriptions', 'Medical Tests', 'Departments', 'Schemes'],
        key="main_menu"
    )
    if option == 'Patients':
        patients()
    elif option == 'Doctors':
        doctors()
    elif option == 'Prescriptions':
        prescriptions()
    elif option == 'Medical Tests':
        medical_tests()
    elif option == 'Departments':
        departments()
    elif option == 'Schemes':
        schemes()

# ----------------- APP ENTRY -----------------
st.title('HEALTH DATA INFORMATION AND MANAGEMENT SYSTEM')
password = st.sidebar.text_input('Enter password', type='password', key="main_password")
if password == config.password:
    st.sidebar.success('Verified')
    home()
elif password == '':
    st.empty()
else:
    st.sidebar.error('Invalid password')
