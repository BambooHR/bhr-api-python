# CountrySchema

A country in the list returned by the Get Countries endpoint

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Internal country identifier, returned as a numeric string. | [optional] 
**name** | **str** | Full display name of the country | [optional] 
**iso_code** | **str** | ISO 3166-1 alpha-2 when defined. The &#x60;isoCode&#x60; key is always present; the value is JSON &#x60;null&#x60; when the country has no code set in data (not omitted). | [optional] 

## Example

```python
from bamboohr_sdk.models.country_schema import CountrySchema

# TODO update the JSON string below
json = "{}"
# create an instance of CountrySchema from a JSON string
country_schema_instance = CountrySchema.from_json(json)
# print the JSON string representation of the object
print(CountrySchema.to_json())

# convert the object into a dict
country_schema_dict = country_schema_instance.to_dict()
# create an instance of CountrySchema from a dict
country_schema_from_dict = CountrySchema.from_dict(country_schema_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


