# EmployeeTimeOffCreatePolicyAssignmentV1

Data contract for assigning a time off policy to an employee. New assignments are always open ended, so no end date is accepted.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**policy_id** | **int** | The id of the time off policy to assign. Must be an existing, non-deleted policy. | 
**effective_date** | **date** | The date the assignment takes effect, in ISO 8601 format (YYYY-MM-DD). For accruing policies this is the accrual basis date. Must not precede the employee&#39;s hire date. Required for every policy type, including discretionary and manual policies. | 

## Example

```python
from bamboohr_sdk.models.employee_time_off_create_policy_assignment_v1 import EmployeeTimeOffCreatePolicyAssignmentV1

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeTimeOffCreatePolicyAssignmentV1 from a JSON string
employee_time_off_create_policy_assignment_v1_instance = EmployeeTimeOffCreatePolicyAssignmentV1.from_json(json)
# print the JSON string representation of the object
print(EmployeeTimeOffCreatePolicyAssignmentV1.to_json())

# convert the object into a dict
employee_time_off_create_policy_assignment_v1_dict = employee_time_off_create_policy_assignment_v1_instance.to_dict()
# create an instance of EmployeeTimeOffCreatePolicyAssignmentV1 from a dict
employee_time_off_create_policy_assignment_v1_from_dict = EmployeeTimeOffCreatePolicyAssignmentV1.from_dict(employee_time_off_create_policy_assignment_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


