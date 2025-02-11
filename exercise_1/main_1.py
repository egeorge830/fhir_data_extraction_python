import requests
import pandas as pd
from pathlib import Path

data_folder = Path('data')
data_folder.mkdir(parents=True, exist_ok=True)

url = 'http://137.184.71.65:8080/fhir/Patient'
response = requests.get(url)

if response.status_code == 200:
    json_data = response.json()

    patients_info = json_data.get('entry', [])

    patient_list = []

    for patient in patients_info[:5]:
        patient_resource = patient.get('resource', {})

        address = patient_resource.get('address', [{}])[0]
        address_line = ' '.join([
            address.get('line', [''])[0],
            address.get('city', ''),
            address.get('district', ''),
            address.get('state', ''),
            address.get('postalCode', '')
        ])

        patient_details = {
            'ID': patient_resource.get('id', ''),
            'First Name': patient_resource.get('name', [{}])[0].get('given', [''])[0],
            'Last Name': patient_resource.get('name', [{}])[0].get('family', ''),
            'Gender': patient_resource.get('gender', ''),
            'Birth Date': patient_resource.get('birthDate', ''),
            'Deceased': patient_resource.get('deceasedBoolean', False),
            'Full Address': address_line
        }

        patient_list.append(patient_details)

    patient_df = pd.DataFrame(patient_list)

    csv_file_path = data_folder / 'patient_data.csv'
    patient_df.to_csv(csv_file_path, index=False)
    print(f"Patient data saved to {csv_file_path}")


