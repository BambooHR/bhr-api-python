# CompensationPlanningBudgetPoolConfig

Pool configuration for a single compensation type on a cycle

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Display name for this budget pool | [optional] 
**total** | **float** | Total budget pool amount, or null when not yet set | [optional] 
**method** | **str** | Allocation method for this pool | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_budget_pool_config import CompensationPlanningBudgetPoolConfig

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningBudgetPoolConfig from a JSON string
compensation_planning_budget_pool_config_instance = CompensationPlanningBudgetPoolConfig.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningBudgetPoolConfig.to_json())

# convert the object into a dict
compensation_planning_budget_pool_config_dict = compensation_planning_budget_pool_config_instance.to_dict()
# create an instance of CompensationPlanningBudgetPoolConfig from a dict
compensation_planning_budget_pool_config_from_dict = CompensationPlanningBudgetPoolConfig.from_dict(compensation_planning_budget_pool_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


