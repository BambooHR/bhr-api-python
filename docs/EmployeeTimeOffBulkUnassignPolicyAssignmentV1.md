# EmployeeTimeOffBulkUnassignPolicyAssignmentV1

One time off policy assignment to unassign, by employee and assignment id.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **int** | The internal employee ID of the employee the assignment belongs to: the &#x60;employeeId&#x60; from List Employee Time Off Policies (&#x60;list-employee-time-off-policies&#x60;). Do not use Employee # (&#x60;employeeNumber&#x60;); it may target a different employee. | 
**assignment_id** | **int** | The policy assignment ID: the &#x60;id&#x60; from List Employee Time Off Policies (&#x60;list-employee-time-off-policies&#x60;). | 

## Example

```python
from bamboohr_sdk.models.employee_time_off_bulk_unassign_policy_assignment_v1 import EmployeeTimeOffBulkUnassignPolicyAssignmentV1

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeTimeOffBulkUnassignPolicyAssignmentV1 from a JSON string
employee_time_off_bulk_unassign_policy_assignment_v1_instance = EmployeeTimeOffBulkUnassignPolicyAssignmentV1.from_json(json)
# print the JSON string representation of the object
print(EmployeeTimeOffBulkUnassignPolicyAssignmentV1.to_json())

# convert the object into a dict
employee_time_off_bulk_unassign_policy_assignment_v1_dict = employee_time_off_bulk_unassign_policy_assignment_v1_instance.to_dict()
# create an instance of EmployeeTimeOffBulkUnassignPolicyAssignmentV1 from a dict
employee_time_off_bulk_unassign_policy_assignment_v1_from_dict = EmployeeTimeOffBulkUnassignPolicyAssignmentV1.from_dict(employee_time_off_bulk_unassign_policy_assignment_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


