# CompensationPlanningBudgetPoolConfigs

Pool configuration for each compensation type. Disabled types are null.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**salary_increase** | [**CompensationPlanningBudgetPoolConfigsSalaryIncrease**](CompensationPlanningBudgetPoolConfigsSalaryIncrease.md) |  | [optional] 
**bonuses** | [**CompensationPlanningBudgetPoolConfigsBonuses**](CompensationPlanningBudgetPoolConfigsBonuses.md) |  | [optional] 
**equity** | [**CompensationPlanningBudgetPoolConfigsEquity**](CompensationPlanningBudgetPoolConfigsEquity.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_budget_pool_configs import CompensationPlanningBudgetPoolConfigs

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningBudgetPoolConfigs from a JSON string
compensation_planning_budget_pool_configs_instance = CompensationPlanningBudgetPoolConfigs.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningBudgetPoolConfigs.to_json())

# convert the object into a dict
compensation_planning_budget_pool_configs_dict = compensation_planning_budget_pool_configs_instance.to_dict()
# create an instance of CompensationPlanningBudgetPoolConfigs from a dict
compensation_planning_budget_pool_configs_from_dict = CompensationPlanningBudgetPoolConfigs.from_dict(compensation_planning_budget_pool_configs_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


