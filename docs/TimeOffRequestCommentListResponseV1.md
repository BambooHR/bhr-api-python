# TimeOffRequestCommentListResponseV1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[TimeOffRequestCommentV1]**](TimeOffRequestCommentV1.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_request_comment_list_response_v1 import TimeOffRequestCommentListResponseV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffRequestCommentListResponseV1 from a JSON string
time_off_request_comment_list_response_v1_instance = TimeOffRequestCommentListResponseV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffRequestCommentListResponseV1.to_json())

# convert the object into a dict
time_off_request_comment_list_response_v1_dict = time_off_request_comment_list_response_v1_instance.to_dict()
# create an instance of TimeOffRequestCommentListResponseV1 from a dict
time_off_request_comment_list_response_v1_from_dict = TimeOffRequestCommentListResponseV1.from_dict(time_off_request_comment_list_response_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


