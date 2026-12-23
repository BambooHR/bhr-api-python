# ImportCompensationPlanningCycleBudgetBreakdownRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**budget_breakdown** | [**List[ImportCompensationPlanningCycleBudgetBreakdownRequestBudgetBreakdownInner]**](ImportCompensationPlanningCycleBudgetBreakdownRequestBudgetBreakdownInner.md) |  | 

## Example

```python
from bamboohr_sdk.models.import_compensation_planning_cycle_budget_breakdown_request import ImportCompensationPlanningCycleBudgetBreakdownRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ImportCompensationPlanningCycleBudgetBreakdownRequest from a JSON string
import_compensation_planning_cycle_budget_breakdown_request_instance = ImportCompensationPlanningCycleBudgetBreakdownRequest.from_json(json)
# print the JSON string representation of the object
print(ImportCompensationPlanningCycleBudgetBreakdownRequest.to_json())

# convert the object into a dict
import_compensation_planning_cycle_budget_breakdown_request_dict = import_compensation_planning_cycle_budget_breakdown_request_instance.to_dict()
# create an instance of ImportCompensationPlanningCycleBudgetBreakdownRequest from a dict
import_compensation_planning_cycle_budget_breakdown_request_from_dict = ImportCompensationPlanningCycleBudgetBreakdownRequest.from_dict(import_compensation_planning_cycle_budget_breakdown_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


