# UpdateCompensationPlanningCycleBudgetBreakdownRequestInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**employee_id** | **str** | The internal employee ID of the employee whose budget allocation is being saved. | [optional] 
**budget_allocations** | [**UpdateCompensationPlanningCycleBudgetBreakdownRequestInnerBudgetAllocations**](UpdateCompensationPlanningCycleBudgetBreakdownRequestInnerBudgetAllocations.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.update_compensation_planning_cycle_budget_breakdown_request_inner import UpdateCompensationPlanningCycleBudgetBreakdownRequestInner

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateCompensationPlanningCycleBudgetBreakdownRequestInner from a JSON string
update_compensation_planning_cycle_budget_breakdown_request_inner_instance = UpdateCompensationPlanningCycleBudgetBreakdownRequestInner.from_json(json)
# print the JSON string representation of the object
print(UpdateCompensationPlanningCycleBudgetBreakdownRequestInner.to_json())

# convert the object into a dict
update_compensation_planning_cycle_budget_breakdown_request_inner_dict = update_compensation_planning_cycle_budget_breakdown_request_inner_instance.to_dict()
# create an instance of UpdateCompensationPlanningCycleBudgetBreakdownRequestInner from a dict
update_compensation_planning_cycle_budget_breakdown_request_inner_from_dict = UpdateCompensationPlanningCycleBudgetBreakdownRequestInner.from_dict(update_compensation_planning_cycle_budget_breakdown_request_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


