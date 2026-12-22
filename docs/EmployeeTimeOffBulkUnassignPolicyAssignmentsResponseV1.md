# EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1

Result of a synchronous bulk unassign of time off policy assignments.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** | Overall outcome. | 
**operation** | **str** | The bulk operation. Always &#x60;delete&#x60;. | 
**total_requested** | **int** | Number of records in the request. | 
**total_processed** | **int** | Number of records that succeeded. | 
**failed** | **int** | Number of records that failed. | 
**errors** | [**List[EmployeeTimeOffBulkUnassignPolicyAssignmentErrorV1]**](EmployeeTimeOffBulkUnassignPolicyAssignmentErrorV1.md) | One entry per failed record. | 
**records** | [**List[EmployeeTimeOffBulkUnassignPolicyAssignmentRecordV1]**](EmployeeTimeOffBulkUnassignPolicyAssignmentRecordV1.md) | One entry per record that succeeded, in request order. Empty when nothing was unassigned. | 

## Example

```python
from bamboohr_sdk.models.employee_time_off_bulk_unassign_policy_assignments_response_v1 import EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1 from a JSON string
employee_time_off_bulk_unassign_policy_assignments_response_v1_instance = EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1.from_json(json)
# print the JSON string representation of the object
print(EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1.to_json())

# convert the object into a dict
employee_time_off_bulk_unassign_policy_assignments_response_v1_dict = employee_time_off_bulk_unassign_policy_assignments_response_v1_instance.to_dict()
# create an instance of EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1 from a dict
employee_time_off_bulk_unassign_policy_assignments_response_v1_from_dict = EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1.from_dict(employee_time_off_bulk_unassign_policy_assignments_response_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


