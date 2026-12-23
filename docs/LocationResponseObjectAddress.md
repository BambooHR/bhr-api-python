# LocationResponseObjectAddress

Address information for the location

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address1** | **str** | Address line 1. Null for a remote location, or a location with no saved address | [optional] 
**address2** | **str** | Address line 2 | [optional] 
**city** | **str** | City name. Null for a remote location, or a location with no saved address | [optional] 
**state_id** | **str** | State identifier. Null for a remote location, or a location with no saved address | [optional] 
**state** | [**LocationResponseObjectAddressState**](LocationResponseObjectAddressState.md) |  | [optional] 
**zipcode** | **str** | Postal code. Null for a remote location, or a location with no saved address | [optional] 
**country_id** | **str** | Country identifier. Null for a remote location, or a location with no saved address | [optional] 
**country** | [**LocationResponseObjectAddressCountry**](LocationResponseObjectAddressCountry.md) |  | [optional] 
**timezone** | **str** | Timezone name | [optional] 
**remote_location** | **bool** | Whether this is a remote location | [optional] 

## Example

```python
from bamboohr_sdk.models.location_response_object_address import LocationResponseObjectAddress

# TODO update the JSON string below
json = "{}"
# create an instance of LocationResponseObjectAddress from a JSON string
location_response_object_address_instance = LocationResponseObjectAddress.from_json(json)
# print the JSON string representation of the object
print(LocationResponseObjectAddress.to_json())

# convert the object into a dict
location_response_object_address_dict = location_response_object_address_instance.to_dict()
# create an instance of LocationResponseObjectAddress from a dict
location_response_object_address_from_dict = LocationResponseObjectAddress.from_dict(location_response_object_address_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


