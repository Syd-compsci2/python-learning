#This is for the date of contact creation and updating.
from datetime import date
import random 

def create_contact():
    contact_data = {}
    first_name = input("What is your first name?")
    contact_data['first_name'] = first_name
    last_name = input("What is your last name?")
    contact_data['last_name'] = last_name
    phone = int(input("What is your phone number?"))
    if len(str(phone))!=10:
        raise Exception('Phone number is invalid.')
    contact_data['phone'] = phone
    email = input("What is your email address?")
    contact_data['email'] = email
    address_street = input("What is your street address information?")
    contact_data['address'] = {'street':address_street}
    address_city = input('What is your address city name?')
    contact_data['address']['city'] = address_city
    address_state = input("What is your address state name?")
    contact_data['address']['state'] = address_state
    address_zip_code = input("What is your zipcode?")
    contact_data['address']['zip_code'] = address_zip_code
    category = input("OPTIONAL: Please input your catergory. (e.g. work, personal or family)")
    contact_data['category'] = category
    notes = input("OPTIONAL: Are there any notes for this contact form?")
    contact_data['notes'] = notes
    created_date = date.today()
    contact_data['created_date'] = created_date
    contact_data['last_modified'] = date.today()
    return contact_data

def contact database(c_d_b):
    contact_db = {}
    contact_db[] = c_d_b

contact_data_dict = create_contact()
contact_database(contact_data_dict)