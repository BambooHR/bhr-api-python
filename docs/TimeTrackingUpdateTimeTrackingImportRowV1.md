# TimeTrackingUpdateTimeTrackingImportRowV1

JSON Merge Patch body for updating one row of a time tracking import. Only the fields present are applied; `id`, `importId`, `rowNumber`, and `timeTrackingId` are read-only, and any other property is rejected. Once the parent import is `COMPLETE`, `hoursWorked` is the only property that may be sent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_number** | **str** | Employee number the hours belong to. | [optional] 
**date_worked** | **str** | Date the hours were worked, as &#x60;YYYY-MM-DD&#x60;. | [optional] 
**hours_worked** | **str** | Hours worked, to at most four decimal places. | [optional] 
**rate_type** | **str** | How the hours are paid. | [optional] 
**pay_rate** | **str** | Hourly rate the hours are paid at. | [optional] 
**pay_code** | **str** | Pay code applied to the hours. | [optional] 
**project_name** | **str** | Project the hours are tracked against. | [optional] 
**task_name** | **str** | Task the hours are tracked against. | [optional] 
**shift_differential_name** | **str** | Shift differential applied to the hours. | [optional] 
**holiday_name** | **str** | Company holiday the hours are attributed to. | [optional] 
**qualified_overtime_hours** | **str** | Hours that qualify for overtime. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_tracking_update_time_tracking_import_row_v1 import TimeTrackingUpdateTimeTrackingImportRowV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingUpdateTimeTrackingImportRowV1 from a JSON string
time_tracking_update_time_tracking_import_row_v1_instance = TimeTrackingUpdateTimeTrackingImportRowV1.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingUpdateTimeTrackingImportRowV1.to_json())

# convert the object into a dict
time_tracking_update_time_tracking_import_row_v1_dict = time_tracking_update_time_tracking_import_row_v1_instance.to_dict()
# create an instance of TimeTrackingUpdateTimeTrackingImportRowV1 from a dict
time_tracking_update_time_tracking_import_row_v1_from_dict = TimeTrackingUpdateTimeTrackingImportRowV1.from_dict(time_tracking_update_time_tracking_import_row_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


