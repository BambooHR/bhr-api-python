# EmployeeTimeOffUpdatePolicyAssignmentV1

Data contract for partially updating an employee's time off policy assignment. Both fields are optional but at least one must be supplied; a field left out keeps its current value. Neither field accepts null, and `endDate` is server managed and not accepted.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**policy_id** | **int** | The id of the time off policy to reassign the employee to. Must be an existing, non-deleted policy in the same time off category as the assignment being updated. The assignment keeps its effective date unless &#x60;effectiveDate&#x60; is supplied too, so the employee&#39;s history for the category is recalculated under the new policy from that date. | [optional] 
**effective_date** | **date** | The new date the assignment takes effect, in ISO 8601 format (YYYY-MM-DD). For accruing policies this is the accrual basis date. Must not precede the employee&#39;s hire date, and on an assignment that has already ended must not pass its end date. | [optional] 

## Example

```python
from bamboohr_sdk.models.employee_time_off_update_policy_assignment_v1 import EmployeeTimeOffUpdatePolicyAssignmentV1

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeTimeOffUpdatePolicyAssignmentV1 from a JSON string
employee_time_off_update_policy_assignment_v1_instance = EmployeeTimeOffUpdatePolicyAssignmentV1.from_json(json)
# print the JSON string representation of the object
print(EmployeeTimeOffUpdatePolicyAssignmentV1.to_json())

# convert the object into a dict
employee_time_off_update_policy_assignment_v1_dict = employee_time_off_update_policy_assignment_v1_instance.to_dict()
# create an instance of EmployeeTimeOffUpdatePolicyAssignmentV1 from a dict
employee_time_off_update_policy_assignment_v1_from_dict = EmployeeTimeOffUpdatePolicyAssignmentV1.from_dict(employee_time_off_update_policy_assignment_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


