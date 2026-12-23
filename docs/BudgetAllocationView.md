# BudgetAllocationView

The budget allocations for a single employee in a compensation planning cycle

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**salary_increase** | **float** | Salary increase budget allocation | [optional] 
**bonuses** | **float** | Bonus budget allocation | [optional] 
**equity** | **float** | Equity budget allocation | [optional] 
**salary_holdback** | **float** | Salary discretionary slush hold-back | [optional] 
**bonus_holdback** | **float** | Bonus discretionary slush hold-back | [optional] 
**equity_holdback** | **float** | Equity discretionary slush hold-back | [optional] 

## Example

```python
from bamboohr_sdk.models.budget_allocation_view import BudgetAllocationView

# TODO update the JSON string below
json = "{}"
# create an instance of BudgetAllocationView from a JSON string
budget_allocation_view_instance = BudgetAllocationView.from_json(json)
# print the JSON string representation of the object
print(BudgetAllocationView.to_json())

# convert the object into a dict
budget_allocation_view_dict = budget_allocation_view_instance.to_dict()
# create an instance of BudgetAllocationView from a dict
budget_allocation_view_from_dict = BudgetAllocationView.from_dict(budget_allocation_view_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


