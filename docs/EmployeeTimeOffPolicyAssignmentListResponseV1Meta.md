# EmployeeTimeOffPolicyAssignmentListResponseV1Meta


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** |  | [optional] 
**page_size** | **int** |  | [optional] 
**total_pages** | **int** |  | [optional] 
**total_items** | **int** |  | [optional] 

## Example

```python
from bamboohr_sdk.models.employee_time_off_policy_assignment_list_response_v1_meta import EmployeeTimeOffPolicyAssignmentListResponseV1Meta

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeTimeOffPolicyAssignmentListResponseV1Meta from a JSON string
employee_time_off_policy_assignment_list_response_v1_meta_instance = EmployeeTimeOffPolicyAssignmentListResponseV1Meta.from_json(json)
# print the JSON string representation of the object
print(EmployeeTimeOffPolicyAssignmentListResponseV1Meta.to_json())

# convert the object into a dict
employee_time_off_policy_assignment_list_response_v1_meta_dict = employee_time_off_policy_assignment_list_response_v1_meta_instance.to_dict()
# create an instance of EmployeeTimeOffPolicyAssignmentListResponseV1Meta from a dict
employee_time_off_policy_assignment_list_response_v1_meta_from_dict = EmployeeTimeOffPolicyAssignmentListResponseV1Meta.from_dict(employee_time_off_policy_assignment_list_response_v1_meta_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


