# CompanyLocationV1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | List value id for the location. Pass this value as &#x60;jobLocation&#x60; on Create Job Opening (&#x60;create-job-opening&#x60;). Not the &#x60;id&#x60; from Locations &gt; List job locations (&#x60;get-locations&#x60;). | 
**name** | **str** | Location name. Corresponds to &#x60;label&#x60; on Locations &gt; List job locations (&#x60;get-locations&#x60;). | 
**description** | **str** | Location description. Null when not included. | 
**city** | **str** | City. Null when the location has none. | 
**state** | [**CompanyLocationStateV1**](CompanyLocationStateV1.md) |  | 
**country** | [**CompanyLocationCountryV1**](CompanyLocationCountryV1.md) |  | 
**zipcode** | **str** | ZIP or postal code. Null when the location has none. | 
**address_line1** | **str** | First address line. Null when the location has none. | 
**address_line2** | **str** | Second address line. Null when the location has none. | 
**phone** | **str** | Phone number. Null when not included. | 

## Example

```python
from bamboohr_sdk.models.company_location_v1 import CompanyLocationV1

# TODO update the JSON string below
json = "{}"
# create an instance of CompanyLocationV1 from a JSON string
company_location_v1_instance = CompanyLocationV1.from_json(json)
# print the JSON string representation of the object
print(CompanyLocationV1.to_json())

# convert the object into a dict
company_location_v1_dict = company_location_v1_instance.to_dict()
# create an instance of CompanyLocationV1 from a dict
company_location_v1_from_dict = CompanyLocationV1.from_dict(company_location_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


