# TimeOffCreateApprovalV1

Data contract for approving a time off request. All fields are optional.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**manager_note** | **str** | An optional note recorded on the request by the approver. Maximum 1024 characters. | [optional] 
**bypass** | **bool** | When true, completes every remaining approval step instead of only the caller&#39;s. Requires authority to bypass the remaining approvers. | [optional] [default to False]

## Example

```python
from bamboohr_sdk.models.time_off_create_approval_v1 import TimeOffCreateApprovalV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffCreateApprovalV1 from a JSON string
time_off_create_approval_v1_instance = TimeOffCreateApprovalV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffCreateApprovalV1.to_json())

# convert the object into a dict
time_off_create_approval_v1_dict = time_off_create_approval_v1_instance.to_dict()
# create an instance of TimeOffCreateApprovalV1 from a dict
time_off_create_approval_v1_from_dict = TimeOffCreateApprovalV1.from_dict(time_off_create_approval_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


