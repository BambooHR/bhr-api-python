# SchedulingSchedulingShiftV1

A shift for scheduling

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the shift. This can be the UUIDv7 of the shift instance, or a composite ID (&lt;recurringShiftDefinitionId&gt;_&lt;recurrenceId&gt;) for uninstantiated recurring shifts. | [readonly] 
**schedule_id** | **str** | The ID of the schedule the shift belongs to. | 
**name** | **str** | The name of the shift. | [optional] 
**status** | **str** | The status of the shift. | 
**color** | **str** | 6 character color hex code. | 
**capacity** | **int** | The expected headcount for the shift. Null when capacity is not tracked for this shift. | [optional] 
**claimable** | **bool** | Whether employees can claim this shift. | 
**claims_require_approval** | **bool** | Whether a claim on this shift requires manager approval before it takes effect. | 
**start** | **datetime** | UTC timestamp of the start of the shift. | 
**end** | **datetime** | UTC timestamp of the end of the shift. | 
**timezone** | **str** | The timezone for the shift. | 
**recurrence_rule** | **str** | The recurrence rule. Follows the iCalendar RFC 5545 RRULE syntax. | [optional] 
**recurrence_id** | **str** | The stable identifier for a recurrence, which is the original start of shift according to recurrence rules. Null for non-recurring shifts. | [optional] 
**recurrence_dtstart** | **str** | The UTC start time for a recurring shift and the anchor point for the recurrence rule. Null for non-recurring shifts. | [optional] 
**recurrence_dtend** | **str** | The UTC end time for a recurring shift. Null for non-recurring shifts. | [optional] 
**recurrence_until** | **str** | The UTC datetime when the recurrence series stops generating new occurrences (UNTIL in RRULE). Null for non-recurring shifts. | [optional] 
**employee_ids** | **List[int]** | The list of employee IDs currently assigned. | [optional] 
**unpublished_changes** | **object** | The pending changes that have not been published. Restrictable: null, and listed in &#x60;_restrictedFields&#x60;, when the caller cannot manage the shift&#39;s schedule. | [optional] 
**created_at** | **datetime** | UTC timestamp when the shift was created | [optional] [readonly] 
**updated_at** | **datetime** | UTC timestamp when the shift was last updated | [optional] [readonly] 
**deleted_at** | **datetime** | UTC timestamp when the shift was deleted | [optional] [readonly] 
**restricted_fields** | **List[str]** | Fields withheld from the caller, each set to null. Present only when a field is restricted. | [optional] 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_shift_v1 import SchedulingSchedulingShiftV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingShiftV1 from a JSON string
scheduling_scheduling_shift_v1_instance = SchedulingSchedulingShiftV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingShiftV1.to_json())

# convert the object into a dict
scheduling_scheduling_shift_v1_dict = scheduling_scheduling_shift_v1_instance.to_dict()
# create an instance of SchedulingSchedulingShiftV1 from a dict
scheduling_scheduling_shift_v1_from_dict = SchedulingSchedulingShiftV1.from_dict(scheduling_scheduling_shift_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


