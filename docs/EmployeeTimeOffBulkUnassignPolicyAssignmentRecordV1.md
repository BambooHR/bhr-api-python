# EmployeeTimeOffBulkUnassignPolicyAssignmentRecordV1

A record of a bulk unassign that succeeded: the assignment was unassigned, or there was nothing to unassign.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **int** | The internal employee ID from the record. | 
**assignment_id** | **int** | The policy assignment ID from the record. | 
**status** | **str** | Per-record outcome. Always &#x60;deleted&#x60;, including when there was nothing to unassign. | 
**http_status** | **int** | The status the single unassign returns for the same record. | 

## Example

```python
from bamboohr_sdk.models.employee_time_off_bulk_unassign_policy_assignment_record_v1 import EmployeeTimeOffBulkUnassignPolicyAssignmentRecordV1

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeTimeOffBulkUnassignPolicyAssignmentRecordV1 from a JSON string
employee_time_off_bulk_unassign_policy_assignment_record_v1_instance = EmployeeTimeOffBulkUnassignPolicyAssignmentRecordV1.from_json(json)
# print the JSON string representation of the object
print(EmployeeTimeOffBulkUnassignPolicyAssignmentRecordV1.to_json())

# convert the object into a dict
employee_time_off_bulk_unassign_policy_assignment_record_v1_dict = employee_time_off_bulk_unassign_policy_assignment_record_v1_instance.to_dict()
# create an instance of EmployeeTimeOffBulkUnassignPolicyAssignmentRecordV1 from a dict
employee_time_off_bulk_unassign_policy_assignment_record_v1_from_dict = EmployeeTimeOffBulkUnassignPolicyAssignmentRecordV1.from_dict(employee_time_off_bulk_unassign_policy_assignment_record_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


