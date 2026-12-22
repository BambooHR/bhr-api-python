# UpdateCompensationPlanningCycleApprovalFlowRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**assignees** | **List[str]** | Array of internal employee IDs for assignees | 
**flow_data** | [**ApprovalFlowDataObject**](ApprovalFlowDataObject.md) | Flow data for the approval | 

## Example

```python
from bamboohr_sdk.models.update_compensation_planning_cycle_approval_flow_request import UpdateCompensationPlanningCycleApprovalFlowRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateCompensationPlanningCycleApprovalFlowRequest from a JSON string
update_compensation_planning_cycle_approval_flow_request_instance = UpdateCompensationPlanningCycleApprovalFlowRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateCompensationPlanningCycleApprovalFlowRequest.to_json())

# convert the object into a dict
update_compensation_planning_cycle_approval_flow_request_dict = update_compensation_planning_cycle_approval_flow_request_instance.to_dict()
# create an instance of UpdateCompensationPlanningCycleApprovalFlowRequest from a dict
update_compensation_planning_cycle_approval_flow_request_from_dict = UpdateCompensationPlanningCycleApprovalFlowRequest.from_dict(update_compensation_planning_cycle_approval_flow_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


