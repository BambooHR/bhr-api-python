# TimeOffCreateRequestCommentV1

Data contract for adding a comment to a time off request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comment** | **str** | The comment text. Must not be empty or whitespace only. | 

## Example

```python
from bamboohr_sdk.models.time_off_create_request_comment_v1 import TimeOffCreateRequestCommentV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffCreateRequestCommentV1 from a JSON string
time_off_create_request_comment_v1_instance = TimeOffCreateRequestCommentV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffCreateRequestCommentV1.to_json())

# convert the object into a dict
time_off_create_request_comment_v1_dict = time_off_create_request_comment_v1_instance.to_dict()
# create an instance of TimeOffCreateRequestCommentV1 from a dict
time_off_create_request_comment_v1_from_dict = TimeOffCreateRequestCommentV1.from_dict(time_off_create_request_comment_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


