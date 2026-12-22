# TimeOffPolicyVersionListResponseV1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[TimeOffPolicyVersionV1]**](TimeOffPolicyVersionV1.md) | Collection of time off policy versions | [optional] 
**meta** | [**EmployeeTimeOffPolicyAssignmentListResponseV1Meta**](EmployeeTimeOffPolicyAssignmentListResponseV1Meta.md) |  | [optional] 
**links** | [**EmployeeTimeOffPolicyAssignmentListResponseV1Links**](EmployeeTimeOffPolicyAssignmentListResponseV1Links.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_policy_version_list_response_v1 import TimeOffPolicyVersionListResponseV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffPolicyVersionListResponseV1 from a JSON string
time_off_policy_version_list_response_v1_instance = TimeOffPolicyVersionListResponseV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffPolicyVersionListResponseV1.to_json())

# convert the object into a dict
time_off_policy_version_list_response_v1_dict = time_off_policy_version_list_response_v1_instance.to_dict()
# create an instance of TimeOffPolicyVersionListResponseV1 from a dict
time_off_policy_version_list_response_v1_from_dict = TimeOffPolicyVersionListResponseV1.from_dict(time_off_policy_version_list_response_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


