# UpdateEmployeeGoalV11MilestonesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Id of an existing milestone on this goal. Include it to rename that milestone. Omit it to add a new milestone. | [optional] 
**title** | **str** | Milestone title. Empty titles are rejected. | 

## Example

```python
from bamboohr_sdk.models.update_employee_goal_v11_milestones_inner import UpdateEmployeeGoalV11MilestonesInner

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateEmployeeGoalV11MilestonesInner from a JSON string
update_employee_goal_v11_milestones_inner_instance = UpdateEmployeeGoalV11MilestonesInner.from_json(json)
# print the JSON string representation of the object
print(UpdateEmployeeGoalV11MilestonesInner.to_json())

# convert the object into a dict
update_employee_goal_v11_milestones_inner_dict = update_employee_goal_v11_milestones_inner_instance.to_dict()
# create an instance of UpdateEmployeeGoalV11MilestonesInner from a dict
update_employee_goal_v11_milestones_inner_from_dict = UpdateEmployeeGoalV11MilestonesInner.from_dict(update_employee_goal_v11_milestones_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


