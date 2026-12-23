# TimeTrackingUpdateClockEntryV1ClockOutLocation

Updated geolocation captured at clock-out. Send null to clear.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**latitude** | **float** |  | 
**longitude** | **float** |  | 
**accuracy** | **float** | GPS accuracy radius in meters. Maximum 10000. | [optional] 
**address** | **str** |  | [optional] 

## Example

```python
from bamboohr_sdk.models.time_tracking_update_clock_entry_v1_clock_out_location import TimeTrackingUpdateClockEntryV1ClockOutLocation

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingUpdateClockEntryV1ClockOutLocation from a JSON string
time_tracking_update_clock_entry_v1_clock_out_location_instance = TimeTrackingUpdateClockEntryV1ClockOutLocation.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingUpdateClockEntryV1ClockOutLocation.to_json())

# convert the object into a dict
time_tracking_update_clock_entry_v1_clock_out_location_dict = time_tracking_update_clock_entry_v1_clock_out_location_instance.to_dict()
# create an instance of TimeTrackingUpdateClockEntryV1ClockOutLocation from a dict
time_tracking_update_clock_entry_v1_clock_out_location_from_dict = TimeTrackingUpdateClockEntryV1ClockOutLocation.from_dict(time_tracking_update_clock_entry_v1_clock_out_location_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


