# GoalErrorResponseV11ErrorCode

String code for a mapped failure (for example `SHARED_WITH_INVALID_TYPE_ERROR`, `UPDATE_PERMS_ERROR`, `INVALID_ID_ERROR`, `UPDATE_GOAL_WITH_MILESTONE_PROGRESS_ERROR`, or `CASCADING_GOAL_UNSUPPORTED_ERROR`), or the integer HTTP status `400` or `500` for other failures.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from bamboohr_sdk.models.goal_error_response_v11_error_code import GoalErrorResponseV11ErrorCode

# TODO update the JSON string below
json = "{}"
# create an instance of GoalErrorResponseV11ErrorCode from a JSON string
goal_error_response_v11_error_code_instance = GoalErrorResponseV11ErrorCode.from_json(json)
# print the JSON string representation of the object
print(GoalErrorResponseV11ErrorCode.to_json())

# convert the object into a dict
goal_error_response_v11_error_code_dict = goal_error_response_v11_error_code_instance.to_dict()
# create an instance of GoalErrorResponseV11ErrorCode from a dict
goal_error_response_v11_error_code_from_dict = GoalErrorResponseV11ErrorCode.from_dict(goal_error_response_v11_error_code_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


