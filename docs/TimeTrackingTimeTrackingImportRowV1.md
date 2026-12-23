# TimeTrackingTimeTrackingImportRowV1

One row of a time tracking import: the values parsed out of the file, plus what failed validation and what was auto-corrected.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Identifier for the row. | [optional] 
**import_id** | **int** | Identifier of the import the row belongs to. | [optional] 
**row_number** | **int** | Position of the row in the uploaded file, counting the data rows from 1. | [optional] 
**employee_number** | **str** | Employee number the hours belong to. | [optional] 
**date_worked** | **str** | Date the hours were worked, as &#x60;YYYY-MM-DD&#x60;. A row failing date validation keeps the value the file supplied. | [optional] 
**hours_worked** | **str** | Hours worked, to at most four decimal places. | [optional] 
**rate_type** | **str** | How the hours are paid. Null when the file supplied a value that is not a recognized rate type. | [optional] 
**pay_rate** | **str** | Hourly rate the hours are paid at. | [optional] 
**pay_code** | **str** | Pay code applied to the hours. | [optional] 
**project_name** | **str** | Project the hours are tracked against. | [optional] 
**task_name** | **str** | Task the hours are tracked against. | [optional] 
**shift_differential_name** | **str** | Shift differential applied to the hours. | [optional] 
**holiday_name** | **str** | Company holiday the hours are attributed to. | [optional] 
**qualified_overtime_hours** | **str** | Hours that qualify for overtime, to at most four decimal places. | [optional] 
**errors** | **Dict[str, str]** | Validation failures keyed by the field that failed, or null when the row is valid. | [optional] 
**corrections** | [**Dict[str, TimeTrackingTimeTrackingImportRowV1CorrectionsValue]**](TimeTrackingTimeTrackingImportRowV1CorrectionsValue.md) | Values the import corrected on the caller&#39;s behalf, keyed by field, or null when nothing was corrected. Each entry carries the value the file supplied and the corrections applied to it. | [optional] 
**time_tracking_id** | **str** | Identifier of the time tracking record the row created. Null until the import is executed. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_tracking_time_tracking_import_row_v1 import TimeTrackingTimeTrackingImportRowV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingTimeTrackingImportRowV1 from a JSON string
time_tracking_time_tracking_import_row_v1_instance = TimeTrackingTimeTrackingImportRowV1.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingTimeTrackingImportRowV1.to_json())

# convert the object into a dict
time_tracking_time_tracking_import_row_v1_dict = time_tracking_time_tracking_import_row_v1_instance.to_dict()
# create an instance of TimeTrackingTimeTrackingImportRowV1 from a dict
time_tracking_time_tracking_import_row_v1_from_dict = TimeTrackingTimeTrackingImportRowV1.from_dict(time_tracking_time_tracking_import_row_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


