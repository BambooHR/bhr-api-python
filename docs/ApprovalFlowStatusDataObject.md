# ApprovalFlowStatusDataObject

Status information for an approval flow

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**button_message** | **str** | The message to display on the approval button | [optional] 
**current_level** | **int** | The current approval level | [optional] 
**final_level** | **int** | The final approval level | [optional] 
**status** | **str** | The status of the approval flow (In Progress, Ready, Ready for Approval, or Approved) | [optional] 
**status_message** | **str** | Additional context about the status, such as who it is assigned to and when | [optional] 

## Example

```python
from bamboohr_sdk.models.approval_flow_status_data_object import ApprovalFlowStatusDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of ApprovalFlowStatusDataObject from a JSON string
approval_flow_status_data_object_instance = ApprovalFlowStatusDataObject.from_json(json)
# print the JSON string representation of the object
print(ApprovalFlowStatusDataObject.to_json())

# convert the object into a dict
approval_flow_status_data_object_dict = approval_flow_status_data_object_instance.to_dict()
# create an instance of ApprovalFlowStatusDataObject from a dict
approval_flow_status_data_object_from_dict = ApprovalFlowStatusDataObject.from_dict(approval_flow_status_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


