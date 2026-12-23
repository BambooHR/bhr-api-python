# SchedulingUpdateScheduleRequestV1

Request object for updating a schedule

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the schedule | [optional] 
**location_id** | **int** | The ID of the location the schedule belongs to | [optional] 
**timezone** | **str** | The timezone of the schedule. Required if location does not have a timezone. Error if location already has a timezone. | [optional] 
**start_of_week** | **str** | The starting day of the week for the schedule | [optional] 
**early_clock_in_threshold** | **int** | The threshold (in minutes) that an employee is allowed to clock in early to a shift on this schedule | [optional] 
**late_clock_in_threshold** | **int** | The threshold (in minutes) after a shift starts before an employee is considered late clocking in | [optional] 
**early_clock_out_threshold** | **int** | The threshold (in minutes) before a shift ends within which an employee is considered to have clocked out early | [optional] 
**late_clock_out_threshold** | **int** | The threshold (in minutes) after a shift ends before an employee is considered to have clocked out late | [optional] 
**manager_user_ids** | **List[int]** | User IDs of managers for this schedule | [optional] 
**employee_ids** | **List[int]** | Employee IDs assigned to this schedule | [optional] 
**claims_require_approval_default** | **bool** | Whether a claim on a shift created under this schedule requires manager approval by default. Only applies at shift creation time; changing this value never affects existing shifts. | [optional] 
**auto_publish_lead_time_unit** | **str** | Auto-publish lead time unit. Optional — omit to leave the existing value unchanged. After merging with the schedule&#39;s existing values, the resolved unit and autoPublishLeadTimeQuantity must both be null or both be non-null; a request that would leave the resolved pair partially set is invalid. | [optional] 
**auto_publish_lead_time_quantity** | **int** | Auto-publish lead time quantity. Optional — omit to leave the existing value unchanged. After merging with the schedule&#39;s existing values, the resolved quantity and autoPublishLeadTimeUnit must both be null or both be non-null; a request that would leave the resolved pair partially set is invalid. Must not exceed 8 when the resolved autoPublishLeadTimeUnit is &#39;weeks&#39;, or 56 when it is &#39;days&#39;. | [optional] 

## Example

```python
from bamboohr_sdk.models.scheduling_update_schedule_request_v1 import SchedulingUpdateScheduleRequestV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingUpdateScheduleRequestV1 from a JSON string
scheduling_update_schedule_request_v1_instance = SchedulingUpdateScheduleRequestV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingUpdateScheduleRequestV1.to_json())

# convert the object into a dict
scheduling_update_schedule_request_v1_dict = scheduling_update_schedule_request_v1_instance.to_dict()
# create an instance of SchedulingUpdateScheduleRequestV1 from a dict
scheduling_update_schedule_request_v1_from_dict = SchedulingUpdateScheduleRequestV1.from_dict(scheduling_update_schedule_request_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


