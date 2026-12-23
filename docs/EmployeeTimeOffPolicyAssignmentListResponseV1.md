# EmployeeTimeOffPolicyAssignmentListResponseV1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[EmployeeTimeOffPolicyAssignmentV1]**](EmployeeTimeOffPolicyAssignmentV1.md) | Collection of employee time off policy assignments | [optional] 
**meta** | [**EmployeeTimeOffPolicyAssignmentListResponseV1Meta**](EmployeeTimeOffPolicyAssignmentListResponseV1Meta.md) |  | [optional] 
**links** | [**EmployeeTimeOffPolicyAssignmentListResponseV1Links**](EmployeeTimeOffPolicyAssignmentListResponseV1Links.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.employee_time_off_policy_assignment_list_response_v1 import EmployeeTimeOffPolicyAssignmentListResponseV1

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeTimeOffPolicyAssignmentListResponseV1 from a JSON string
employee_time_off_policy_assignment_list_response_v1_instance = EmployeeTimeOffPolicyAssignmentListResponseV1.from_json(json)
# print the JSON string representation of the object
print(EmployeeTimeOffPolicyAssignmentListResponseV1.to_json())

# convert the object into a dict
employee_time_off_policy_assignment_list_response_v1_dict = employee_time_off_policy_assignment_list_response_v1_instance.to_dict()
# create an instance of EmployeeTimeOffPolicyAssignmentListResponseV1 from a dict
employee_time_off_policy_assignment_list_response_v1_from_dict = EmployeeTimeOffPolicyAssignmentListResponseV1.from_dict(employee_time_off_policy_assignment_list_response_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


