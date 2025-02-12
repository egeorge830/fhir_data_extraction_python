import requests
import pandas as pd
from pathlib import Path

url = 'http://137.184.71.65:8080/fhir/Observation/8'
data_folder = Path('data')

def data_folder_a():
    data_folder.mkdir(parents=True, exist_ok=True)
    return data_folder

def error_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        return None

def observations_a(json_data):
    observation = {
        'Resource Type': json_data.get('resourceType', ''),
        'Resource ID': json_data.get('id', ''),
        'Status': json_data.get('status', ''),
        'Text': json_data.get('text', {}).get('div', ''),
        'Subject': json_data.get('subject', {}).get('reference', ''),
        'Performer': json_data.get('performer', [{}])[0].get('reference', ''),
        'Effective Date/Time': json_data.get('effectiveDateTime', ''),
        'Systolic Value': json_data.get('component', [{}])[0].get('valueQuantity', {}).get('value', ''),
        'Diastolic Value': json_data.get('component', [{}])[1].get('valueQuantity', {}).get('value', '')
    }
    return observation

def patient(patient_list, patient_detail):
    patient_list.append(patient_detail)
    return patient_list

def patient_csv(patient_list, data_directory):
    patient_df = pd.DataFrame(patient_list)
    csv_file_path = data_directory / 'blood_pressure.csv'
    patient_df.to_csv(csv_file_path, index=False)

