# ApprovalParticipantDataObject

Information about a participant in the compensation planning approval flow

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **str** | ID of the employee | [optional] 
**is_org_chart_default** | **bool** | Whether this participant is the default from the org chart | [optional] 
**level** | **int** | The approval level in the hierarchy (only applicable for approvers) | [optional] 
**is_deleted** | **bool** | Whether the participant has been deleted from the system | [optional] 
**was_skipped** | **bool** | Whether this approval step was skipped (e.g., approver was deleted during Live cycle) | [optional] 

## Example

```python
from bamboohr_sdk.models.approval_participant_data_object import ApprovalParticipantDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of ApprovalParticipantDataObject from a JSON string
approval_participant_data_object_instance = ApprovalParticipantDataObject.from_json(json)
# print the JSON string representation of the object
print(ApprovalParticipantDataObject.to_json())

# convert the object into a dict
approval_participant_data_object_dict = approval_participant_data_object_instance.to_dict()
# create an instance of ApprovalParticipantDataObject from a dict
approval_participant_data_object_from_dict = ApprovalParticipantDataObject.from_dict(approval_participant_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


