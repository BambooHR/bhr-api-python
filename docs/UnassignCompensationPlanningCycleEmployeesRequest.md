# UnassignCompensationPlanningCycleEmployeesRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_ids** | **List[str]** | Array of internal employee IDs to remove from the cycle | 

## Example

```python
from bamboohr_sdk.models.unassign_compensation_planning_cycle_employees_request import UnassignCompensationPlanningCycleEmployeesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UnassignCompensationPlanningCycleEmployeesRequest from a JSON string
unassign_compensation_planning_cycle_employees_request_instance = UnassignCompensationPlanningCycleEmployeesRequest.from_json(json)
# print the JSON string representation of the object
print(UnassignCompensationPlanningCycleEmployeesRequest.to_json())

# convert the object into a dict
unassign_compensation_planning_cycle_employees_request_dict = unassign_compensation_planning_cycle_employees_request_instance.to_dict()
# create an instance of UnassignCompensationPlanningCycleEmployeesRequest from a dict
unassign_compensation_planning_cycle_employees_request_from_dict = UnassignCompensationPlanningCycleEmployeesRequest.from_dict(unassign_compensation_planning_cycle_employees_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


