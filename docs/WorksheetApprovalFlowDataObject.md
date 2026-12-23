# WorksheetApprovalFlowDataObject

Approval flow information for a compensation planning worksheet

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**template_id** | **int** | The template ID for the approval flow | [optional] 
**status** | [**ApprovalFlowStatusDataObject**](ApprovalFlowStatusDataObject.md) | The status of the approval flow | [optional] 
**recommender** | [**ApprovalParticipantDataObject**](ApprovalParticipantDataObject.md) | The recommender for the approval flow | [optional] 
**approvers** | [**List[ApprovalParticipantDataObject]**](ApprovalParticipantDataObject.md) | The list of approvers in the approval flow | [optional] 
**final_approver** | [**ApprovalParticipantDataObject**](ApprovalParticipantDataObject.md) | The final approver for the approval flow | [optional] 
**budget_details** | [**BudgetAllocationView**](BudgetAllocationView.md) | Budget details for the approval flow | [optional] 
**worksheet_employees** | [**List[WorksheetEmployeeDataObject]**](WorksheetEmployeeDataObject.md) | List of employees in this approval flow | [optional] 

## Example

```python
from bamboohr_sdk.models.worksheet_approval_flow_data_object import WorksheetApprovalFlowDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of WorksheetApprovalFlowDataObject from a JSON string
worksheet_approval_flow_data_object_instance = WorksheetApprovalFlowDataObject.from_json(json)
# print the JSON string representation of the object
print(WorksheetApprovalFlowDataObject.to_json())

# convert the object into a dict
worksheet_approval_flow_data_object_dict = worksheet_approval_flow_data_object_instance.to_dict()
# create an instance of WorksheetApprovalFlowDataObject from a dict
worksheet_approval_flow_data_object_from_dict = WorksheetApprovalFlowDataObject.from_dict(worksheet_approval_flow_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


