# AssignTimeOffPoliciesV11RequestInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**time_off_policy_id** | **int** | The ID of the time off policy to assign. | 
**accrual_start_date** | **date** | The date accruals should start in YYYY-MM-DD format. To remove an existing assignment, use DELETE /api/v1/employees/{employeeId}/time-off/policies/{assignmentId}. | 

## Example

```python
from bamboohr_sdk.models.assign_time_off_policies_v11_request_inner import AssignTimeOffPoliciesV11RequestInner

# TODO update the JSON string below
json = "{}"
# create an instance of AssignTimeOffPoliciesV11RequestInner from a JSON string
assign_time_off_policies_v11_request_inner_instance = AssignTimeOffPoliciesV11RequestInner.from_json(json)
# print the JSON string representation of the object
print(AssignTimeOffPoliciesV11RequestInner.to_json())

# convert the object into a dict
assign_time_off_policies_v11_request_inner_dict = assign_time_off_policies_v11_request_inner_instance.to_dict()
# create an instance of AssignTimeOffPoliciesV11RequestInner from a dict
assign_time_off_policies_v11_request_inner_from_dict = AssignTimeOffPoliciesV11RequestInner.from_dict(assign_time_off_policies_v11_request_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


