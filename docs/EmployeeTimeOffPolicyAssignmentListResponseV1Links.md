# EmployeeTimeOffPolicyAssignmentListResponseV1Links

Pagination links. `prev` is absent on the first page and `next` is absent on the last; neither is ever null.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prev** | [**BilledStandardContractorIdsResponseLinksSelf**](BilledStandardContractorIdsResponseLinksSelf.md) |  | [optional] 
**next** | [**BilledStandardContractorIdsResponseLinksSelf**](BilledStandardContractorIdsResponseLinksSelf.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.employee_time_off_policy_assignment_list_response_v1_links import EmployeeTimeOffPolicyAssignmentListResponseV1Links

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeTimeOffPolicyAssignmentListResponseV1Links from a JSON string
employee_time_off_policy_assignment_list_response_v1_links_instance = EmployeeTimeOffPolicyAssignmentListResponseV1Links.from_json(json)
# print the JSON string representation of the object
print(EmployeeTimeOffPolicyAssignmentListResponseV1Links.to_json())

# convert the object into a dict
employee_time_off_policy_assignment_list_response_v1_links_dict = employee_time_off_policy_assignment_list_response_v1_links_instance.to_dict()
# create an instance of EmployeeTimeOffPolicyAssignmentListResponseV1Links from a dict
employee_time_off_policy_assignment_list_response_v1_links_from_dict = EmployeeTimeOffPolicyAssignmentListResponseV1Links.from_dict(employee_time_off_policy_assignment_list_response_v1_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


