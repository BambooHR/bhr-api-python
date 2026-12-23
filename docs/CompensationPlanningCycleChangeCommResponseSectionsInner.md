# CompensationPlanningCycleChangeCommResponseSectionsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**section_key** | **str** | Which section of the letter this is | [optional] 
**body** | **str** | The section&#39;s HTML. Empty when the section has no content. | [optional] 
**sort_order** | **int** | Position in the assembled letter | [optional] 
**audience** | **str** | all for sections every recipient reads, eligible for sections only recipients who received that compensation type read | [optional] 
**is_active** | **bool** | False when the section describes a compensation type this cycle does not run, so no recipient will see it | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_cycle_change_comm_response_sections_inner import CompensationPlanningCycleChangeCommResponseSectionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningCycleChangeCommResponseSectionsInner from a JSON string
compensation_planning_cycle_change_comm_response_sections_inner_instance = CompensationPlanningCycleChangeCommResponseSectionsInner.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningCycleChangeCommResponseSectionsInner.to_json())

# convert the object into a dict
compensation_planning_cycle_change_comm_response_sections_inner_dict = compensation_planning_cycle_change_comm_response_sections_inner_instance.to_dict()
# create an instance of CompensationPlanningCycleChangeCommResponseSectionsInner from a dict
compensation_planning_cycle_change_comm_response_sections_inner_from_dict = CompensationPlanningCycleChangeCommResponseSectionsInner.from_dict(compensation_planning_cycle_change_comm_response_sections_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


