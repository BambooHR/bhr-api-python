# CompensationPlanningBudgetsView

Compensation planning budgets page data

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency_code** | **str** | Currency code | [optional] 
**guidelines** | [**BudgetGuidelinesView**](BudgetGuidelinesView.md) | Budget guidelines | [optional] 
**employees** | [**List[EmployeeBudgetAllocationsView]**](EmployeeBudgetAllocationsView.md) | Employee budget allocations | [optional] 
**included_compensation_types** | [**CompensationPlanningCycleCompensationTypes**](CompensationPlanningCycleCompensationTypes.md) | Included compensation types | [optional] 
**budgets_allocated** | **int** | Number of budgets allocated | [optional] 
**cycle_status** | **str** | Status of the compensation planning cycle | [optional] 
**needs_v1_migration** | **bool** | Whether the cycle needs migration from V1 | [optional] 
**pool_configs** | [**CompensationPlanningBudgetsViewPoolConfigs**](CompensationPlanningBudgetsViewPoolConfigs.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_budgets_view import CompensationPlanningBudgetsView

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningBudgetsView from a JSON string
compensation_planning_budgets_view_instance = CompensationPlanningBudgetsView.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningBudgetsView.to_json())

# convert the object into a dict
compensation_planning_budgets_view_dict = compensation_planning_budgets_view_instance.to_dict()
# create an instance of CompensationPlanningBudgetsView from a dict
compensation_planning_budgets_view_from_dict = CompensationPlanningBudgetsView.from_dict(compensation_planning_budgets_view_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


