# CreateGoalRequestMilestonesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The title of the milestone. Limited to 100 characters; a longer title is rejected with a 400. | [optional] 

## Example

```python
from bamboohr_sdk.models.create_goal_request_milestones_inner import CreateGoalRequestMilestonesInner

# TODO update the JSON string below
json = "{}"
# create an instance of CreateGoalRequestMilestonesInner from a JSON string
create_goal_request_milestones_inner_instance = CreateGoalRequestMilestonesInner.from_json(json)
# print the JSON string representation of the object
print(CreateGoalRequestMilestonesInner.to_json())

# convert the object into a dict
create_goal_request_milestones_inner_dict = create_goal_request_milestones_inner_instance.to_dict()
# create an instance of CreateGoalRequestMilestonesInner from a dict
create_goal_request_milestones_inner_from_dict = CreateGoalRequestMilestonesInner.from_dict(create_goal_request_milestones_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


