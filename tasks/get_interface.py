import logging
import requests
from requests.auth import HTTPBasicAuth
import json

logging.basicConfig(
    level=logging.INFO,
    format='%(name)s - %(levelname)s - %(message)s'
)

HOST = '192.168.1.101'
USER = 'student'
PASS = 'Meilab123'

BASE_URL = f'http://{HOST}/restconf/api/running/'

def get_interfaces(append_url, interface_name):

    url = BASE_URL + append_url + interface_name

    auth = HTTPBasicAuth(USER, PASS)

    headers = {
        'Accept': 'application/vnd.yang.data+json'
    }

    params = {
        'deep': True
    }

    response = requests.get(
        url,
        auth=auth,
        headers=headers,
        params=params
    )

    return response.text

print(
    get_interfaces(
        "interfaces/interface/",
        "GigabitEthernet1?verbose"
    )
)
