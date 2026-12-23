# AssignCompensationPlanningCycleEmployeesRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_ids** | **List[str]** | Array of internal employee IDs to add to the cycle | 

## Example

```python
from bamboohr_sdk.models.assign_compensation_planning_cycle_employees_request import AssignCompensationPlanningCycleEmployeesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AssignCompensationPlanningCycleEmployeesRequest from a JSON string
assign_compensation_planning_cycle_employees_request_instance = AssignCompensationPlanningCycleEmployeesRequest.from_json(json)
# print the JSON string representation of the object
print(AssignCompensationPlanningCycleEmployeesRequest.to_json())

# convert the object into a dict
assign_compensation_planning_cycle_employees_request_dict = assign_compensation_planning_cycle_employees_request_instance.to_dict()
# create an instance of AssignCompensationPlanningCycleEmployeesRequest from a dict
assign_compensation_planning_cycle_employees_request_from_dict = AssignCompensationPlanningCycleEmployeesRequest.from_dict(assign_compensation_planning_cycle_employees_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


