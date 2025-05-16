import pandasdmx
import requests
from requests.auth import HTTPBasicAuth

# Tus credenciales
username = 'jad.baba@ren21.net'
password = 'X@kA3&8MTMq7rgAA'
session = requests.Session()
session.auth = HTTPBasicAuth(username, password)


# Define the IEA source info
iea_info = {
    'id': 'OECD.IEA',
    'name': 'International Energy Agency SDMX',
    'url': 'https://sis-cc-nsi-stable.iea.org/rest',
    'supports': {
        'data': True,
        'datastructure': True,
        'dataflow': True,
        'codelist': True,
        'categoryscheme': True
    },
    'defaults': {
        'agency_id': 'OECD.IEA'
    }
}

# Register the source
pandasdmx.add_source(
    id=iea_info['id'],
    url=iea_info['url'],
    info=iea_info
)

# Crea el cliente con sesión autenticada
iea = pandasdmx.Request(source="OECD.IEA", session=session)

# # Query dataflow structure
response = iea.get(resource_type="dataflow", resource_id="WORLDBAL", params={"references": "all"})
