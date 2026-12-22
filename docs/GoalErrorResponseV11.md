# GoalErrorResponseV11

Error body from the v1.1 goal update endpoint. Named failures set `error.code` to a string. Other validation failures set it to the integer 400, and unexpected failures set it to the integer 500.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | [**GoalErrorResponseV11Error**](GoalErrorResponseV11Error.md) |  | 

## Example

```python
from bamboohr_sdk.models.goal_error_response_v11 import GoalErrorResponseV11

# TODO update the JSON string below
json = "{}"
# create an instance of GoalErrorResponseV11 from a JSON string
goal_error_response_v11_instance = GoalErrorResponseV11.from_json(json)
# print the JSON string representation of the object
print(GoalErrorResponseV11.to_json())

# convert the object into a dict
goal_error_response_v11_dict = goal_error_response_v11_instance.to_dict()
# create an instance of GoalErrorResponseV11 from a dict
goal_error_response_v11_from_dict = GoalErrorResponseV11.from_dict(goal_error_response_v11_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


