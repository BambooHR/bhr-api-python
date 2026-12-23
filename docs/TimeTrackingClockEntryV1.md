# TimeTrackingClockEntryV1

A clock in/out record with start/end timestamps, timezone, and optional geolocation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Identifier for the clock entry. | [optional] 
**employee_id** | **int** | The employee who owns the entry. | [optional] 
**timesheet_id** | **int** | The timesheet (pay period) this entry rolls up to. | [optional] 
**var_date** | **date** | Calendar date the entry is attributed to (in the entry&#39;s timezone). | [optional] 
**start** | **datetime** | Clock-in timestamp, ISO 8601 with the offset of the entry&#39;s timezone. | [optional] 
**end** | **datetime** | Clock-out timestamp. Null while the employee is actively clocked in. | [optional] 
**timezone** | **str** | IANA timezone name under which start / end were recorded. | [optional] 
**hours** | **float** | Computed elapsed hours between start and end. Zero while the entry is open. | [optional] 
**note** | **str** | Free-text note attached to the entry. | [optional] 
**project_id** | **int** | Project the time was logged against. | [optional] 
**task_id** | **int** | Task within the project. | [optional] 
**clock_in_location** | [**TimeTrackingClockEntryLocationV1**](TimeTrackingClockEntryLocationV1.md) | Geolocation captured at clock-in. Null when geolocation is disabled or none was captured. | [optional] 
**clock_out_location** | [**TimeTrackingClockEntryLocationV1**](TimeTrackingClockEntryLocationV1.md) | Geolocation captured at clock-out. Null while the entry is open or when geolocation is disabled. | [optional] 
**scheduling_shift_id** | **str** | The scheduled shift this entry was worked against. | [optional] 
**start_source** | **str** | How start was set: USER or SYSTEM. Read-only; server-set. | [optional] 
**end_source** | **str** | How end was set: USER or SYSTEM. Read-only; server-set. | [optional] 
**clocked_in_by** | **int** | The employee id of the actor who recorded clock-in. Differs from employeeId on proxy clock-in. Null when the actor is not an employee. | [optional] 
**clocked_out_by** | **int** | The employee id of the actor who recorded clock-out. Null when the actor is not an employee. | [optional] 
**created_at** | **datetime** | When the entry was created. | [optional] 
**updated_at** | **datetime** | When the entry was last modified. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_tracking_clock_entry_v1 import TimeTrackingClockEntryV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingClockEntryV1 from a JSON string
time_tracking_clock_entry_v1_instance = TimeTrackingClockEntryV1.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingClockEntryV1.to_json())

# convert the object into a dict
time_tracking_clock_entry_v1_dict = time_tracking_clock_entry_v1_instance.to_dict()
# create an instance of TimeTrackingClockEntryV1 from a dict
time_tracking_clock_entry_v1_from_dict = TimeTrackingClockEntryV1.from_dict(time_tracking_clock_entry_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


