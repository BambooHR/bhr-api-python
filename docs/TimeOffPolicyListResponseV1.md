# TimeOffPolicyListResponseV1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[TimeOffPolicyV1]**](TimeOffPolicyV1.md) | Collection of time off policies | [optional] 
**meta** | [**EmployeeTimeOffPolicyAssignmentListResponseV1Meta**](EmployeeTimeOffPolicyAssignmentListResponseV1Meta.md) |  | [optional] 
**links** | [**EmployeeTimeOffPolicyAssignmentListResponseV1Links**](EmployeeTimeOffPolicyAssignmentListResponseV1Links.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_policy_list_response_v1 import TimeOffPolicyListResponseV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffPolicyListResponseV1 from a JSON string
time_off_policy_list_response_v1_instance = TimeOffPolicyListResponseV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffPolicyListResponseV1.to_json())

# convert the object into a dict
time_off_policy_list_response_v1_dict = time_off_policy_list_response_v1_instance.to_dict()
# create an instance of TimeOffPolicyListResponseV1 from a dict
time_off_policy_list_response_v1_from_dict = TimeOffPolicyListResponseV1.from_dict(time_off_policy_list_response_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


