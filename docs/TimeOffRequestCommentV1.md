# TimeOffRequestCommentV1

A comment left on a time off request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The unique identifier for the comment. | [optional] [readonly] 
**employee_id** | **int** | The id of the employee who authored the comment. Null when the author cannot be resolved to an employee, for example a system account. | [optional] [readonly] 
**comment** | **str** | The comment text. | [optional] 
**created_at** | **datetime** | UTC timestamp when the comment was created. | [optional] [readonly] 

## Example

```python
from bamboohr_sdk.models.time_off_request_comment_v1 import TimeOffRequestCommentV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffRequestCommentV1 from a JSON string
time_off_request_comment_v1_instance = TimeOffRequestCommentV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffRequestCommentV1.to_json())

# convert the object into a dict
time_off_request_comment_v1_dict = time_off_request_comment_v1_instance.to_dict()
# create an instance of TimeOffRequestCommentV1 from a dict
time_off_request_comment_v1_from_dict = TimeOffRequestCommentV1.from_dict(time_off_request_comment_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


