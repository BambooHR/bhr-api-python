# UpdateCompensationPlanningCycleBudgetGuidelinesRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**use_guidelines** | **bool** |  | [optional] 
**soft_min** | **float** |  | [optional] 
**soft_max** | **float** |  | [optional] 

## Example

```python
from bamboohr_sdk.models.update_compensation_planning_cycle_budget_guidelines_request import UpdateCompensationPlanningCycleBudgetGuidelinesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateCompensationPlanningCycleBudgetGuidelinesRequest from a JSON string
update_compensation_planning_cycle_budget_guidelines_request_instance = UpdateCompensationPlanningCycleBudgetGuidelinesRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateCompensationPlanningCycleBudgetGuidelinesRequest.to_json())

# convert the object into a dict
update_compensation_planning_cycle_budget_guidelines_request_dict = update_compensation_planning_cycle_budget_guidelines_request_instance.to_dict()
# create an instance of UpdateCompensationPlanningCycleBudgetGuidelinesRequest from a dict
update_compensation_planning_cycle_budget_guidelines_request_from_dict = UpdateCompensationPlanningCycleBudgetGuidelinesRequest.from_dict(update_compensation_planning_cycle_budget_guidelines_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


