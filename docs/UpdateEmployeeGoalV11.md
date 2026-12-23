# UpdateEmployeeGoalV11


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | Goal title. Empty and whitespace-only titles are rejected. | 
**description** | **str** | Goal description. Omit the field to keep the stored description. Null clears it. | [optional] 
**due_date** | **date** | Due date in YYYY-MM-DD format. | 
**percent_complete** | **int** | Completion percentage from 0 to 100. Ignored when milestonesEnabled is true, because progress is derived from milestones. When milestonesEnabled is false, defaults to 0 if omitted. When milestonesEnabled is omitted, existing progress is left unchanged unless this value is supplied. | [optional] 
**completion_date** | **date** | Completion date in YYYY-MM-DD format. Applied when percent complete is updated to 100. Ignored when milestones are enabled. | [optional] 
**shared_with_employee_ids** | **List[int]** | Internal employee IDs the goal is shared with. Must include the goal owner&#39;s internal employee ID and must not be empty. Employee # (&#x60;employeeNumber&#x60;) may target a different employee. | 
**aligns_with_option_id** | **int** | Id of the goal this goal aligns with. Omit the field to keep the stored alignment. Null or 0 clears it. When the authenticated user is the goal owner, alignment is left unchanged even if this field is sent. Discover ids with Get Alignable Goal Options (&#x60;get-alignable-goal-options&#x60;). | [optional] 
**milestones_enabled** | **bool** | Whether milestones are enabled. true derives progress from milestones. false deletes every existing milestone and makes progress manual via percentComplete. Omit the field to leave milestones and progress unchanged. milestones and deletedMilestoneIds are applied only when this is true. | [optional] 
**deleted_milestone_ids** | **List[int]** | Milestone ids to delete. Applied only when milestonesEnabled is true. Each id must belong to this goal. | [optional] 
**milestones** | [**List[UpdateEmployeeGoalV11MilestonesInner]**](UpdateEmployeeGoalV11MilestonesInner.md) | Milestones to add or rename. Applied only when milestonesEnabled is true. Include id to rename that milestone. Omit id to add a new milestone. The goal cannot end up with more than 10 milestones. | [optional] 

## Example

```python
from bamboohr_sdk.models.update_employee_goal_v11 import UpdateEmployeeGoalV11

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateEmployeeGoalV11 from a JSON string
update_employee_goal_v11_instance = UpdateEmployeeGoalV11.from_json(json)
# print the JSON string representation of the object
print(UpdateEmployeeGoalV11.to_json())

# convert the object into a dict
update_employee_goal_v11_dict = update_employee_goal_v11_instance.to_dict()
# create an instance of UpdateEmployeeGoalV11 from a dict
update_employee_goal_v11_from_dict = UpdateEmployeeGoalV11.from_dict(update_employee_goal_v11_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


