# CompanyLocationCountryV1

Country for the location. Fields are null when the location has no country.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Country id | 
**name** | **str** | Country name | 
**iso_code** | **str** | ISO code for the country | 

## Example

```python
from bamboohr_sdk.models.company_location_country_v1 import CompanyLocationCountryV1

# TODO update the JSON string below
json = "{}"
# create an instance of CompanyLocationCountryV1 from a JSON string
company_location_country_v1_instance = CompanyLocationCountryV1.from_json(json)
# print the JSON string representation of the object
print(CompanyLocationCountryV1.to_json())

# convert the object into a dict
company_location_country_v1_dict = company_location_country_v1_instance.to_dict()
# create an instance of CompanyLocationCountryV1 from a dict
company_location_country_v1_from_dict = CompanyLocationCountryV1.from_dict(company_location_country_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


