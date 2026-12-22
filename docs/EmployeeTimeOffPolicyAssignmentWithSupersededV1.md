# EmployeeTimeOffPolicyAssignmentWithSupersededV1

An assignment of a time off policy to an employee, together with the assignments in the same category that the write changed to make room for it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The unique identifier for the policy assignment. | [optional] [readonly] 
**employee_id** | **int** | The id of the employee the policy is assigned to. | [optional] 
**policy_id** | **int** | The id of the assigned time off policy. | [optional] 
**category_id** | **int** | The id of the time off category the assigned policy belongs to. Denormalized so callers do not need a second request to resolve the policy. | [optional] 
**effective_date** | **date** | The date the assignment takes effect, in ISO 8601 format (YYYY-MM-DD). For accruing policies this is the accrual basis date. | [optional] 
**end_date** | **date** | The date the assignment ends, in ISO 8601 format (YYYY-MM-DD). Null when the assignment is open ended. Read-only; the server manages it when a successor assignment supersedes this one. | [optional] [readonly] 
**created_at** | **datetime** | UTC timestamp when the assignment was created. | [optional] [readonly] 
**updated_at** | **datetime** | UTC timestamp when the assignment was last updated. Null when the assignment has never been updated. | [optional] [readonly] 
**status** | **str** | The assignment&#39;s lifecycle state. ACTIVE assignments are the ones the list endpoint returns, including those whose &#x60;endDate&#x60; has passed: an ended assignment is still the record of the period it covered. ARCHIVED means the assignment is no longer in effect for any date: a later write starting on or before its effective date replaced or cancelled it, whether or not it had already taken effect. It is kept as history and never returns to the list. SUPERSEDED is the pre-change snapshot kept when an assignment is unassigned or its date or policy is changed; the successor row carries the change. Only ACTIVE appears in list responses; the other two appear inside &#x60;supersededAssignments&#x60; on the write response that produced them. | [optional] [readonly] 
**superseded_assignments** | [**List[EmployeeTimeOffPolicyAssignmentV1]**](EmployeeTimeOffPolicyAssignmentV1.md) | The assignments in the same category that this write changed. An assignment that was in force on the new effective date is end-dated to the day before and keeps status ACTIVE; an assignment starting on or after the new effective date, whether scheduled or already in effect, is ARCHIVED (no longer in effect, kept as history) and no longer appears in the list endpoint; on an update, the assignment that was addressed is kept with its original dates as the SUPERSEDED snapshot. Empty when the write changed nothing else. | [optional] 

## Example

```python
from bamboohr_sdk.models.employee_time_off_policy_assignment_with_superseded_v1 import EmployeeTimeOffPolicyAssignmentWithSupersededV1

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeTimeOffPolicyAssignmentWithSupersededV1 from a JSON string
employee_time_off_policy_assignment_with_superseded_v1_instance = EmployeeTimeOffPolicyAssignmentWithSupersededV1.from_json(json)
# print the JSON string representation of the object
print(EmployeeTimeOffPolicyAssignmentWithSupersededV1.to_json())

# convert the object into a dict
employee_time_off_policy_assignment_with_superseded_v1_dict = employee_time_off_policy_assignment_with_superseded_v1_instance.to_dict()
# create an instance of EmployeeTimeOffPolicyAssignmentWithSupersededV1 from a dict
employee_time_off_policy_assignment_with_superseded_v1_from_dict = EmployeeTimeOffPolicyAssignmentWithSupersededV1.from_dict(employee_time_off_policy_assignment_with_superseded_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


