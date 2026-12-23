# TimeTrackingUpdateTimeTrackingBreakV1

Data contract for partially updating a break. All fields are optional; only fields present in the request body will be updated.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the break | [optional] 
**policy_id** | **str** | The unique identifier of the break policy this break belongs to | [optional] 
**paid** | **bool** | Whether the break is paid | [optional] 
**duration** | **int** | Duration of the break in minutes | [optional] 
**availability_type** | **str** | When the break is available to be taken | [optional] 
**availability_min_hours_worked** | **float** | Minimum hours that must be worked before the break can be taken | [optional] 
**availability_max_hours_worked** | **float** | Maximum hours that can be worked before the break must be taken | [optional] 
**availability_start_time** | **str** | Earliest time the break can be taken (HH:MM format) | [optional] 
**availability_end_time** | **str** | Latest time the break can be taken (HH:MM format) | [optional] 
**recording** | **str** | How this break&#39;s time is recorded. Any caller with break-edit permission can set it. Omitting it preserves the break&#39;s current recording. AUTOMATIC is accepted only when the resulting availabilityType is time_of_day or hours_worked. The resulting type is the availabilityType sent in the same request or, when the request omits it, the break&#39;s stored type, so sending AUTOMATIC for an existing anytime break without also changing its availabilityType is rejected with a validation error. NOT_RECORDED is rejected with a validation error while automatic breaks are enabled. While they are not enabled, a sent recording is ignored and the stored value is kept, except an anytime break stored as AUTOMATIC, which is stored as EMPLOYEE_CLOCKS. The automatic key is not read. | [optional] 
**type** | **str** | The kind of break for Meal &amp; Rest Break Attestation. Ignored on input when the TIME_MEAL_REST_ATTESTATION release toggle is off for the company. | [optional] 
**can_start_after** | **float** | Hours that must be worked before an hours_worked break may start (Can start after). Only on hours_worked breaks and not later than availabilityMinHoursWorked; null means no floor. Omitted keeps the stored value unless availabilityType changes, which describes the new type in full. Ignored on input when the TIME_MEAL_REST_ATTESTATION release toggle is off for the company. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_tracking_update_time_tracking_break_v1 import TimeTrackingUpdateTimeTrackingBreakV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingUpdateTimeTrackingBreakV1 from a JSON string
time_tracking_update_time_tracking_break_v1_instance = TimeTrackingUpdateTimeTrackingBreakV1.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingUpdateTimeTrackingBreakV1.to_json())

# convert the object into a dict
time_tracking_update_time_tracking_break_v1_dict = time_tracking_update_time_tracking_break_v1_instance.to_dict()
# create an instance of TimeTrackingUpdateTimeTrackingBreakV1 from a dict
time_tracking_update_time_tracking_break_v1_from_dict = TimeTrackingUpdateTimeTrackingBreakV1.from_dict(time_tracking_update_time_tracking_break_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


