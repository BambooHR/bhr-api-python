# TimeTrackingTimeTrackingImportV1

A time tracking import: an uploaded CSV of hours, its column mapping, and its row counts.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Identifier for the import. | [optional] 
**status** | **str** | Where the import is in its lifecycle. &#x60;DRAFT&#x60; imports have not been executed yet. | [optional] 
**file_size** | **int** | Size of the stored file in bytes. | [optional] 
**row_count** | **int** | Total number of data rows parsed out of the file. | [optional] 
**error_row_count** | **int** | Number of rows currently failing validation. | [optional] 
**column_mapping** | **Dict[str, int]** | BambooHR field name to zero-indexed CSV column position. Unmapped optional fields are omitted. | [optional] 
**created_at** | **datetime** | When the import was created. | [optional] 
**updated_at** | **datetime** | When the import was last modified. Null if it has not been modified since creation. | [optional] 
**completed_at** | **datetime** | When the import was executed. Null while &#x60;DRAFT&#x60;, and for imports completed before completion times were recorded. | [optional] 
**deleted_at** | **datetime** | When the import was soft-deleted. Null for active imports. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_tracking_time_tracking_import_v1 import TimeTrackingTimeTrackingImportV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingTimeTrackingImportV1 from a JSON string
time_tracking_time_tracking_import_v1_instance = TimeTrackingTimeTrackingImportV1.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingTimeTrackingImportV1.to_json())

# convert the object into a dict
time_tracking_time_tracking_import_v1_dict = time_tracking_time_tracking_import_v1_instance.to_dict()
# create an instance of TimeTrackingTimeTrackingImportV1 from a dict
time_tracking_time_tracking_import_v1_from_dict = TimeTrackingTimeTrackingImportV1.from_dict(time_tracking_time_tracking_import_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


