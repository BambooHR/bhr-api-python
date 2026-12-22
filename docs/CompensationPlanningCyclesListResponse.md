# CompensationPlanningCyclesListResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**compensation_planning_cycles** | [**List[CompensationPlanningCyclesListResponseCompensationPlanningCyclesInner]**](CompensationPlanningCyclesListResponseCompensationPlanningCyclesInner.md) | Cycle summaries for the company. | [optional] 
**can_delete_or_edit** | **bool** | Whether the caller may edit or delete cycles. | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_cycles_list_response import CompensationPlanningCyclesListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningCyclesListResponse from a JSON string
compensation_planning_cycles_list_response_instance = CompensationPlanningCyclesListResponse.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningCyclesListResponse.to_json())

# convert the object into a dict
compensation_planning_cycles_list_response_dict = compensation_planning_cycles_list_response_instance.to_dict()
# create an instance of CompensationPlanningCyclesListResponse from a dict
compensation_planning_cycles_list_response_from_dict = CompensationPlanningCyclesListResponse.from_dict(compensation_planning_cycles_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


