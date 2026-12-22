# TimeTrackingUpdateClockEntryV1

Request body for a partial update of a clock entry. All fields optional; at least one required.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **datetime** | Updated clock-in timestamp (ISO 8601). | [optional] 
**end** | **datetime** | Updated clock-out timestamp (ISO 8601). Null while the entry is open. Combined with the stored or updated start and timezone, it must fall on the same calendar day as start; an end of exactly 00:00 the next day is rejected. | [optional] 
**timezone** | **str** | Updated IANA timezone identifier. | [optional] 
**note** | **str** | Updated free-text note. | [optional] 
**project_id** | **int** | Updated project association. Null to clear. | [optional] 
**task_id** | **int** | Updated task association. Null to clear. | [optional] 
**clock_in_location** | [**TimeTrackingUpdateClockEntryV1ClockInLocation**](TimeTrackingUpdateClockEntryV1ClockInLocation.md) |  | [optional] 
**clock_out_location** | [**TimeTrackingUpdateClockEntryV1ClockOutLocation**](TimeTrackingUpdateClockEntryV1ClockOutLocation.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.time_tracking_update_clock_entry_v1 import TimeTrackingUpdateClockEntryV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingUpdateClockEntryV1 from a JSON string
time_tracking_update_clock_entry_v1_instance = TimeTrackingUpdateClockEntryV1.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingUpdateClockEntryV1.to_json())

# convert the object into a dict
time_tracking_update_clock_entry_v1_dict = time_tracking_update_clock_entry_v1_instance.to_dict()
# create an instance of TimeTrackingUpdateClockEntryV1 from a dict
time_tracking_update_clock_entry_v1_from_dict = TimeTrackingUpdateClockEntryV1.from_dict(time_tracking_update_clock_entry_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


