# SchedulingScheduleV1

A shift schedule for a specific location, which organizes shifts for employees

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The UUID of the schedule | [optional] [readonly] 
**name** | **str** | The name of the schedule | [optional] 
**location_id** | **int** | The ID of the location the schedule belongs to | [optional] 
**timezone** | **str** | The timezone of the schedule, provide if location is missing timezone | [optional] 
**start_of_week** | **str** | The starting day of the week for the schedule | [optional] 
**early_clock_in_threshold** | **int** | The threshold (in minutes) that an employee is allowed to clock in early to a shift on this schedule | [optional] 
**late_clock_in_threshold** | **int** | The threshold (in minutes) after a shift starts before an employee is considered late clocking in | [optional] 
**early_clock_out_threshold** | **int** | The threshold (in minutes) before a shift ends within which an employee is considered to have clocked out early | [optional] 
**late_clock_out_threshold** | **int** | The threshold (in minutes) after a shift ends before an employee is considered to have clocked out late | [optional] 
**claims_require_approval_default** | **bool** | Whether a claim on a shift created under this schedule requires manager approval by default. Only applies at shift creation time; changing this value never affects existing shifts. | [optional] 
**manager_user_ids** | **List[int]** | What users manage this schedule | [optional] 
**employee_ids** | **List[int]** | What employees are assigned to this schedule | [optional] 
**created_at** | **datetime** | UTC timestamp when the schedule was created | [optional] [readonly] 
**updated_at** | **datetime** | UTC timestamp when the schedule was last updated | [optional] [readonly] 
**deleted_at** | **datetime** | UTC timestamp when the schedule was deleted | [optional] [readonly] 
**auto_publish_lead_time_unit** | **str** | The unit of the auto-publish lead time. Null when auto-publish is not enabled for this schedule. | [optional] 
**auto_publish_lead_time_quantity** | **int** | The quantity of the auto-publish lead time. Null when auto-publish is not enabled for this schedule. | [optional] 
**next_auto_publish_at** | **datetime** | UTC timestamp of the next scheduled auto-publish run. Null when auto-publish is not enabled for this schedule. | [optional] [readonly] 
**last_auto_publish_at** | **datetime** | UTC timestamp of the most recent successful auto-publish run. May be set even when auto-publish is not currently enabled. | [optional] [readonly] 

## Example

```python
from bamboohr_sdk.models.scheduling_schedule_v1 import SchedulingScheduleV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingScheduleV1 from a JSON string
scheduling_schedule_v1_instance = SchedulingScheduleV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingScheduleV1.to_json())

# convert the object into a dict
scheduling_schedule_v1_dict = scheduling_schedule_v1_instance.to_dict()
# create an instance of SchedulingScheduleV1 from a dict
scheduling_schedule_v1_from_dict = SchedulingScheduleV1.from_dict(scheduling_schedule_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


