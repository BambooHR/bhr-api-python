# TimeTrackingUpdateClockEntryV1ClockInLocation

Updated geolocation captured at clock-in. Send null to clear.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**latitude** | **float** |  | 
**longitude** | **float** |  | 
**accuracy** | **float** | GPS accuracy radius in meters. Maximum 10000. | [optional] 
**address** | **str** |  | [optional] 

## Example

```python
from bamboohr_sdk.models.time_tracking_update_clock_entry_v1_clock_in_location import TimeTrackingUpdateClockEntryV1ClockInLocation

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingUpdateClockEntryV1ClockInLocation from a JSON string
time_tracking_update_clock_entry_v1_clock_in_location_instance = TimeTrackingUpdateClockEntryV1ClockInLocation.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingUpdateClockEntryV1ClockInLocation.to_json())

# convert the object into a dict
time_tracking_update_clock_entry_v1_clock_in_location_dict = time_tracking_update_clock_entry_v1_clock_in_location_instance.to_dict()
# create an instance of TimeTrackingUpdateClockEntryV1ClockInLocation from a dict
time_tracking_update_clock_entry_v1_clock_in_location_from_dict = TimeTrackingUpdateClockEntryV1ClockInLocation.from_dict(time_tracking_update_clock_entry_v1_clock_in_location_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


