import requests
import pandas as pd
from pathlib import Path

def data_folder_1():
    data_folder = Path('data')
    data_folder.mkdir(parents=True, exist_ok=True)
    return data_folder

def patient(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        return None

def patient_details(json_data):
    patient_1 = json_data.get('entry', [])
    patient_list = []

    for i in patient_1[5:10]:
        patient_data = i.get('resource', {})

        address= patient_data.get('address', [{}])[0]
        full_address = ' '.join([
            address.get('line', [''])[0],
            address.get('city', ''),
            address.get('district', ''),
            address.get('state', ''),
            address.get('postalCode', '')
        ])

        patient_detail = {
            'Resource Type': patient_data.get('resourceType', ''),
            'Resource ID': patient_data.get('id', ''),
            'Active': patient_data.get('active', ''),
            'Patient ID': patient_data.get('id', ''),
            'Given Name': patient_data.get('name', [{}])[0].get('given', [''])[0],
            'Family Name': patient_data.get('name', [{}])[0].get('family', ''),
            'Gender': patient_data.get('gender', ''),
            'Date of Birth (YYYY-MM-DD)': patient_data.get('birthDate', ''),
            'Deceased': patient_data.get('deceasedBoolean', False),
            'Full Address': full_address
        }

        patient_list.append(patient_detail)

      return patient_list

def patient_csv(patient_list, data_directory):
    patient_df = pd.DataFrame(patient_list)
    csv_file_path = data_directory / 'patient_records.csv'
    patient_df.to_csv(csv_file_path, index=False)
