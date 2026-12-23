# ImportCompensationPlanningCycleBudgetBreakdownRequestBudgetBreakdownInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_name** | **str** |  | [optional] 
**email_address** | **str** |  | [optional] 
**salary_budget** | **float** |  | [optional] 
**bonus_budget** | **float** |  | [optional] 
**equity_budget** | **float** |  | [optional] 

## Example

```python
from bamboohr_sdk.models.import_compensation_planning_cycle_budget_breakdown_request_budget_breakdown_inner import ImportCompensationPlanningCycleBudgetBreakdownRequestBudgetBreakdownInner

# TODO update the JSON string below
json = "{}"
# create an instance of ImportCompensationPlanningCycleBudgetBreakdownRequestBudgetBreakdownInner from a JSON string
import_compensation_planning_cycle_budget_breakdown_request_budget_breakdown_inner_instance = ImportCompensationPlanningCycleBudgetBreakdownRequestBudgetBreakdownInner.from_json(json)
# print the JSON string representation of the object
print(ImportCompensationPlanningCycleBudgetBreakdownRequestBudgetBreakdownInner.to_json())

# convert the object into a dict
import_compensation_planning_cycle_budget_breakdown_request_budget_breakdown_inner_dict = import_compensation_planning_cycle_budget_breakdown_request_budget_breakdown_inner_instance.to_dict()
# create an instance of ImportCompensationPlanningCycleBudgetBreakdownRequestBudgetBreakdownInner from a dict
import_compensation_planning_cycle_budget_breakdown_request_budget_breakdown_inner_from_dict = ImportCompensationPlanningCycleBudgetBreakdownRequestBudgetBreakdownInner.from_dict(import_compensation_planning_cycle_budget_breakdown_request_budget_breakdown_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


