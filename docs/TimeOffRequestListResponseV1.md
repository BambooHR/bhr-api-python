# TimeOffRequestListResponseV1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[TimeOffRequestV1]**](TimeOffRequestV1.md) | Collection of time off requests | [optional] 
**meta** | [**EmployeeTimeOffPolicyAssignmentListResponseV1Meta**](EmployeeTimeOffPolicyAssignmentListResponseV1Meta.md) |  | [optional] 
**links** | [**TimeOffRequestListResponseV1Links**](TimeOffRequestListResponseV1Links.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_request_list_response_v1 import TimeOffRequestListResponseV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffRequestListResponseV1 from a JSON string
time_off_request_list_response_v1_instance = TimeOffRequestListResponseV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffRequestListResponseV1.to_json())

# convert the object into a dict
time_off_request_list_response_v1_dict = time_off_request_list_response_v1_instance.to_dict()
# create an instance of TimeOffRequestListResponseV1 from a dict
time_off_request_list_response_v1_from_dict = TimeOffRequestListResponseV1.from_dict(time_off_request_list_response_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


