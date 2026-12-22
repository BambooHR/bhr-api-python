# CompensationPlanningBudgetPoolConfigsEquity

Pool config for equity. Null when the cycle does not include equity (read) or when omitted from a save request (write — the stored value is left unchanged).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Display name for this budget pool | [optional] 
**total** | **float** | Total budget pool amount, or null when not yet set | [optional] 
**method** | **str** | Allocation method for this pool | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_budget_pool_configs_equity import CompensationPlanningBudgetPoolConfigsEquity

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningBudgetPoolConfigsEquity from a JSON string
compensation_planning_budget_pool_configs_equity_instance = CompensationPlanningBudgetPoolConfigsEquity.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningBudgetPoolConfigsEquity.to_json())

# convert the object into a dict
compensation_planning_budget_pool_configs_equity_dict = compensation_planning_budget_pool_configs_equity_instance.to_dict()
# create an instance of CompensationPlanningBudgetPoolConfigsEquity from a dict
compensation_planning_budget_pool_configs_equity_from_dict = CompensationPlanningBudgetPoolConfigsEquity.from_dict(compensation_planning_budget_pool_configs_equity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


