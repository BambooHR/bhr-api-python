# TimeOffCreateDenialV1

Data contract for denying a time off request. All fields are optional.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**manager_note** | **str** | An optional note recorded on the request by the approver. Maximum 1024 characters. | [optional] 
**bypass** | **bool** | Changes who may deny, not what denying does. A denial always discards the remaining approval steps, so the request ends in DENIED either way. When false the caller must be a current approver on the chain; when true the caller is instead authorized by permission to bypass the remaining approvers. Denying while off the current step without this flag returns 409. | [optional] [default to False]

## Example

```python
from bamboohr_sdk.models.time_off_create_denial_v1 import TimeOffCreateDenialV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffCreateDenialV1 from a JSON string
time_off_create_denial_v1_instance = TimeOffCreateDenialV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffCreateDenialV1.to_json())

# convert the object into a dict
time_off_create_denial_v1_dict = time_off_create_denial_v1_instance.to_dict()
# create an instance of TimeOffCreateDenialV1 from a dict
time_off_create_denial_v1_from_dict = TimeOffCreateDenialV1.from_dict(time_off_create_denial_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


