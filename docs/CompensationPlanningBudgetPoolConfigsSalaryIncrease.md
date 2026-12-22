# CompensationPlanningBudgetPoolConfigsSalaryIncrease

Pool config for salary increases. Null when the cycle does not include salary (read) or when omitted from a save request (write — the stored value is left unchanged).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Display name for this budget pool | [optional] 
**total** | **float** | Total budget pool amount, or null when not yet set | [optional] 
**method** | **str** | Allocation method for this pool | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_budget_pool_configs_salary_increase import CompensationPlanningBudgetPoolConfigsSalaryIncrease

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningBudgetPoolConfigsSalaryIncrease from a JSON string
compensation_planning_budget_pool_configs_salary_increase_instance = CompensationPlanningBudgetPoolConfigsSalaryIncrease.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningBudgetPoolConfigsSalaryIncrease.to_json())

# convert the object into a dict
compensation_planning_budget_pool_configs_salary_increase_dict = compensation_planning_budget_pool_configs_salary_increase_instance.to_dict()
# create an instance of CompensationPlanningBudgetPoolConfigsSalaryIncrease from a dict
compensation_planning_budget_pool_configs_salary_increase_from_dict = CompensationPlanningBudgetPoolConfigsSalaryIncrease.from_dict(compensation_planning_budget_pool_configs_salary_increase_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


