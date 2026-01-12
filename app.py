import requests

url="https://www.mercadolivre.com.br/apple-iphone-13-128-gb-meia-noite-distribuidor-autorizado/p/MLB1018500844?pdp_filters=item_id:MLB4381812076#is_advertising=true&searchVariation=MLB1018500844&backend_model=search-backend&position=1&search_layout=grid&type=pad&tracking_id=c1c54f03-6a9c-4203-aa18-c640d08ce9ae&ad_domain=VQCATCORE_LST&ad_position=1&ad_click_id=YWU1NTM5YTEtYmFmZC00ZjJlLWJmYzEtMDA5OGY0ZWJhM2Ez"

response = requests.get(url)
print(response)

