# TimeTrackingExecuteImportUnprocessableResponseV1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Problem type identifying the error category. | 
**title** | **str** | Short summary of the problem. | 
**status** | **int** | HTTP status code for the error. | [optional] 
**detail** | **str** | Explanation specific to this occurrence. | [optional] 
**details** | **str** | Explanation specific to this occurrence, on responses that do not carry &#x60;detail&#x60;. | [optional] 
**instance** | **str** | URI of the request the problem occurred on. | [optional] 
**code** | **str** | Application-specific error code. | [optional] 
**error_row_count** | **int** | Number of rows failing validation. | [optional] 
**error_row_ids** | **List[int]** | IDs of the rows failing validation, ascending. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_tracking_execute_import_unprocessable_response_v1 import TimeTrackingExecuteImportUnprocessableResponseV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingExecuteImportUnprocessableResponseV1 from a JSON string
time_tracking_execute_import_unprocessable_response_v1_instance = TimeTrackingExecuteImportUnprocessableResponseV1.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingExecuteImportUnprocessableResponseV1.to_json())

# convert the object into a dict
time_tracking_execute_import_unprocessable_response_v1_dict = time_tracking_execute_import_unprocessable_response_v1_instance.to_dict()
# create an instance of TimeTrackingExecuteImportUnprocessableResponseV1 from a dict
time_tracking_execute_import_unprocessable_response_v1_from_dict = TimeTrackingExecuteImportUnprocessableResponseV1.from_dict(time_tracking_execute_import_unprocessable_response_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


