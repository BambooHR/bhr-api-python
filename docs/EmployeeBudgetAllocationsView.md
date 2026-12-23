# EmployeeBudgetAllocationsView

The budget breakdown for an employee in a compensation planning cycle

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Budget allocation ID | [optional] 
**employee_id** | **str** | Employee ID | [optional] 
**preferred_name** | **str** | Employee preferred name | [optional] 
**budget_allocations** | [**BudgetAllocationView**](BudgetAllocationView.md) | Budget allocations breakdown | [optional] 
**recommendations** | **int** | Number of recommendations | [optional] 
**approvals** | **int** | Number of approvals | [optional] 
**department_id** | **str** | Department ID | [optional] 
**department_name** | **str** | Department name | [optional] 
**eligible_pay** | **float** | Annualized eligible pay in cycle currency | [optional] 
**is_department_owner** | **bool** | Whether the employee is their department&#39;s owner: the most senior recommender or approver for other employees in that department | [optional] 
**is_slush_eligible** | **bool** | Whether the employee is a department owner with an approver or final approver role, making them eligible for slush | [optional] 
**is_terminated** | **bool** | Whether the employee is terminated or inactive | [optional] 

## Example

```python
from bamboohr_sdk.models.employee_budget_allocations_view import EmployeeBudgetAllocationsView

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeBudgetAllocationsView from a JSON string
employee_budget_allocations_view_instance = EmployeeBudgetAllocationsView.from_json(json)
# print the JSON string representation of the object
print(EmployeeBudgetAllocationsView.to_json())

# convert the object into a dict
employee_budget_allocations_view_dict = employee_budget_allocations_view_instance.to_dict()
# create an instance of EmployeeBudgetAllocationsView from a dict
employee_budget_allocations_view_from_dict = EmployeeBudgetAllocationsView.from_dict(employee_budget_allocations_view_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


