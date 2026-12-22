# GoalErrorResponseV11Error


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | [**GoalErrorResponseV11ErrorCode**](GoalErrorResponseV11ErrorCode.md) |  | 
**message** | **str** | Human-readable explanation of the failure. | 

## Example

```python
from bamboohr_sdk.models.goal_error_response_v11_error import GoalErrorResponseV11Error

# TODO update the JSON string below
json = "{}"
# create an instance of GoalErrorResponseV11Error from a JSON string
goal_error_response_v11_error_instance = GoalErrorResponseV11Error.from_json(json)
# print the JSON string representation of the object
print(GoalErrorResponseV11Error.to_json())

# convert the object into a dict
goal_error_response_v11_error_dict = goal_error_response_v11_error_instance.to_dict()
# create an instance of GoalErrorResponseV11Error from a dict
goal_error_response_v11_error_from_dict = GoalErrorResponseV11Error.from_dict(goal_error_response_v11_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


