# AssignCompensationPlanningCycleAdminsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_ids** | **List[str]** | Array of internal employee IDs to add as cycle admins | 
**notify_admins** | **bool** | Whether to send email notifications to new admins | [optional] 

## Example

```python
from bamboohr_sdk.models.assign_compensation_planning_cycle_admins_request import AssignCompensationPlanningCycleAdminsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AssignCompensationPlanningCycleAdminsRequest from a JSON string
assign_compensation_planning_cycle_admins_request_instance = AssignCompensationPlanningCycleAdminsRequest.from_json(json)
# print the JSON string representation of the object
print(AssignCompensationPlanningCycleAdminsRequest.to_json())

# convert the object into a dict
assign_compensation_planning_cycle_admins_request_dict = assign_compensation_planning_cycle_admins_request_instance.to_dict()
# create an instance of AssignCompensationPlanningCycleAdminsRequest from a dict
assign_compensation_planning_cycle_admins_request_from_dict = AssignCompensationPlanningCycleAdminsRequest.from_dict(assign_compensation_planning_cycle_admins_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


