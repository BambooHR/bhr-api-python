# CompanyLocationStateV1

State for the location. Fields are null when the location has no state.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | State id | 
**name** | **str** | State name | 
**abbrev** | **str** | State abbreviation | 
**iso_code** | **str** | ISO code for the state | 

## Example

```python
from bamboohr_sdk.models.company_location_state_v1 import CompanyLocationStateV1

# TODO update the JSON string below
json = "{}"
# create an instance of CompanyLocationStateV1 from a JSON string
company_location_state_v1_instance = CompanyLocationStateV1.from_json(json)
# print the JSON string representation of the object
print(CompanyLocationStateV1.to_json())

# convert the object into a dict
company_location_state_v1_dict = company_location_state_v1_instance.to_dict()
# create an instance of CompanyLocationStateV1 from a dict
company_location_state_v1_from_dict = CompanyLocationStateV1.from_dict(company_location_state_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


