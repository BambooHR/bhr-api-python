# CompensationPlanningCycleCompensationTypes

The compensation types enabled in a compensation planning cycle

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**salary** | **bool** | Whether salary is included | [optional] 
**bonus** | **bool** | Whether bonus is included | [optional] 
**equity** | **bool** | Whether equity is included | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_cycle_compensation_types import CompensationPlanningCycleCompensationTypes

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningCycleCompensationTypes from a JSON string
compensation_planning_cycle_compensation_types_instance = CompensationPlanningCycleCompensationTypes.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningCycleCompensationTypes.to_json())

# convert the object into a dict
compensation_planning_cycle_compensation_types_dict = compensation_planning_cycle_compensation_types_instance.to_dict()
# create an instance of CompensationPlanningCycleCompensationTypes from a dict
compensation_planning_cycle_compensation_types_from_dict = CompensationPlanningCycleCompensationTypes.from_dict(compensation_planning_cycle_compensation_types_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


