# CompensationPlanningBudgetsViewPoolConfigs

Pool configuration per compensation type. Disabled types are null.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**salary_increase** | [**CompensationPlanningBudgetPoolConfigsSalaryIncrease**](CompensationPlanningBudgetPoolConfigsSalaryIncrease.md) |  | [optional] 
**bonuses** | [**CompensationPlanningBudgetPoolConfigsBonuses**](CompensationPlanningBudgetPoolConfigsBonuses.md) |  | [optional] 
**equity** | [**CompensationPlanningBudgetPoolConfigsEquity**](CompensationPlanningBudgetPoolConfigsEquity.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_budgets_view_pool_configs import CompensationPlanningBudgetsViewPoolConfigs

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningBudgetsViewPoolConfigs from a JSON string
compensation_planning_budgets_view_pool_configs_instance = CompensationPlanningBudgetsViewPoolConfigs.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningBudgetsViewPoolConfigs.to_json())

# convert the object into a dict
compensation_planning_budgets_view_pool_configs_dict = compensation_planning_budgets_view_pool_configs_instance.to_dict()
# create an instance of CompensationPlanningBudgetsViewPoolConfigs from a dict
compensation_planning_budgets_view_pool_configs_from_dict = CompensationPlanningBudgetsViewPoolConfigs.from_dict(compensation_planning_budgets_view_pool_configs_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


