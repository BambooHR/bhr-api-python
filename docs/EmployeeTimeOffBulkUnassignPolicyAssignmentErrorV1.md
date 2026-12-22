# EmployeeTimeOffBulkUnassignPolicyAssignmentErrorV1

A record of a bulk unassign that failed, with the problem the single unassign returns for the same record.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**record_index** | **int** | Zero-based index of the failed record in the request body. | 
**type** | **str** | Problem type URI. | 
**title** | **str** | Short summary of the problem. | 
**status** | **int** | The HTTP status the single unassign returns for the same record. | 
**detail** | **str** | Explanation of the failure. | 
**code** | **str** | Error code. &#x60;NOT_FOUND&#x60;, &#x60;FORBIDDEN&#x60; or &#x60;notice_policy&#x60;. | 

## Example

```python
from bamboohr_sdk.models.employee_time_off_bulk_unassign_policy_assignment_error_v1 import EmployeeTimeOffBulkUnassignPolicyAssignmentErrorV1

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeTimeOffBulkUnassignPolicyAssignmentErrorV1 from a JSON string
employee_time_off_bulk_unassign_policy_assignment_error_v1_instance = EmployeeTimeOffBulkUnassignPolicyAssignmentErrorV1.from_json(json)
# print the JSON string representation of the object
print(EmployeeTimeOffBulkUnassignPolicyAssignmentErrorV1.to_json())

# convert the object into a dict
employee_time_off_bulk_unassign_policy_assignment_error_v1_dict = employee_time_off_bulk_unassign_policy_assignment_error_v1_instance.to_dict()
# create an instance of EmployeeTimeOffBulkUnassignPolicyAssignmentErrorV1 from a dict
employee_time_off_bulk_unassign_policy_assignment_error_v1_from_dict = EmployeeTimeOffBulkUnassignPolicyAssignmentErrorV1.from_dict(employee_time_off_bulk_unassign_policy_assignment_error_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


