# CompensationPlanningCycleCreateResponseGuidelines


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**use_guidelines** | **bool** |  | [optional] 
**soft_min** | **float** |  | [optional] 
**soft_max** | **float** |  | [optional] 
**require_comments** | **bool** |  | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_cycle_create_response_guidelines import CompensationPlanningCycleCreateResponseGuidelines

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningCycleCreateResponseGuidelines from a JSON string
compensation_planning_cycle_create_response_guidelines_instance = CompensationPlanningCycleCreateResponseGuidelines.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningCycleCreateResponseGuidelines.to_json())

# convert the object into a dict
compensation_planning_cycle_create_response_guidelines_dict = compensation_planning_cycle_create_response_guidelines_instance.to_dict()
# create an instance of CompensationPlanningCycleCreateResponseGuidelines from a dict
compensation_planning_cycle_create_response_guidelines_from_dict = CompensationPlanningCycleCreateResponseGuidelines.from_dict(compensation_planning_cycle_create_response_guidelines_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


