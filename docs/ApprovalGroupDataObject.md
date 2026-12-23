# ApprovalGroupDataObject

Data object representing a group of employees with their approval flow

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_ids** | **List[str]** | List of employee IDs in this approval group | [optional] 
**template_id** | **str** | ID of the approval template used for this group | [optional] 
**flow_data** | [**ApprovalFlowDataObject**](ApprovalFlowDataObject.md) | Approval flow configuration for this group | [optional] 
**group_id** | **str** | ID of the group | [optional] 

## Example

```python
from bamboohr_sdk.models.approval_group_data_object import ApprovalGroupDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of ApprovalGroupDataObject from a JSON string
approval_group_data_object_instance = ApprovalGroupDataObject.from_json(json)
# print the JSON string representation of the object
print(ApprovalGroupDataObject.to_json())

# convert the object into a dict
approval_group_data_object_dict = approval_group_data_object_instance.to_dict()
# create an instance of ApprovalGroupDataObject from a dict
approval_group_data_object_from_dict = ApprovalGroupDataObject.from_dict(approval_group_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


