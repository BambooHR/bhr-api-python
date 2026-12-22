# CompensationPlanningBudgetPoolConfigsBonuses

Pool config for bonuses. Null when the cycle does not include bonuses (read) or when omitted from a save request (write — the stored value is left unchanged).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Display name for this budget pool | [optional] 
**total** | **float** | Total budget pool amount, or null when not yet set | [optional] 
**method** | **str** | Allocation method for this pool | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_budget_pool_configs_bonuses import CompensationPlanningBudgetPoolConfigsBonuses

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningBudgetPoolConfigsBonuses from a JSON string
compensation_planning_budget_pool_configs_bonuses_instance = CompensationPlanningBudgetPoolConfigsBonuses.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningBudgetPoolConfigsBonuses.to_json())

# convert the object into a dict
compensation_planning_budget_pool_configs_bonuses_dict = compensation_planning_budget_pool_configs_bonuses_instance.to_dict()
# create an instance of CompensationPlanningBudgetPoolConfigsBonuses from a dict
compensation_planning_budget_pool_configs_bonuses_from_dict = CompensationPlanningBudgetPoolConfigsBonuses.from_dict(compensation_planning_budget_pool_configs_bonuses_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


