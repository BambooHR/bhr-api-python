# SchedulingUpdateSchedulingShiftRequestV1

Fields for updating a scheduling shift. All fields are optional, and only provided fields will be updated. recurrenceEditOption is required when the shift already has recurrence settings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the shift | [optional] 
**color** | **str** | 6 character color hex code. | [optional] 
**capacity** | **int** | The expected headcount for the shift. If null, has no restrictions. | [optional] 
**claimable** | **bool** | Whether employees can claim this shift. A claimable shift must have a capacity: a request that would leave the shift claimable with a null capacity is rejected with a 422. Not gated by any release toggle. | [optional] 
**claims_require_approval** | **bool** | Whether a claim on this shift requires manager approval. | [optional] 
**start** | **datetime** | UTC timestamp of the start of the shift. | [optional] 
**end** | **datetime** | UTC timestamp of the end of the shift. | [optional] 
**timezone** | **str** | The timezone for the shift. | [optional] 
**recurrence_rule** | **str** | The recurrence rule. Follows the iCalendar RFC 5545 RRULE syntax. | [optional] 
**recurrence_edit_option** | **str** | How should recurrence edits be effective? Edits will not affect any realized shifts regardless of option. | [optional] 
**recurrence_dtstart** | **datetime** | The UTC start time for a recurring shift and the anchor point for the recurrence rule. | [optional] 
**recurrence_dtend** | **datetime** | The UTC end time for a recurring shift. | [optional] 
**recurrence_until** | **datetime** | The UTC datetime when the recurrence series stops generating new occurrences (UNTIL in RRULE). | [optional] 
**employee_ids** | **List[int]** | What employees are assigned to this shift? | [optional] 
**unpublished_changes** | **object** | The pending changes that have not been published. Only accepts null to clear unpublished changes. | [optional] 
**updated_at** | **datetime** | The &#x60;updatedAt&#x60; value last read for this shift. When provided, the update is rejected with a 409 if the shift has since changed. Omit to skip this check. | [optional] 

## Example

```python
from bamboohr_sdk.models.scheduling_update_scheduling_shift_request_v1 import SchedulingUpdateSchedulingShiftRequestV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingUpdateSchedulingShiftRequestV1 from a JSON string
scheduling_update_scheduling_shift_request_v1_instance = SchedulingUpdateSchedulingShiftRequestV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingUpdateSchedulingShiftRequestV1.to_json())

# convert the object into a dict
scheduling_update_scheduling_shift_request_v1_dict = scheduling_update_scheduling_shift_request_v1_instance.to_dict()
# create an instance of SchedulingUpdateSchedulingShiftRequestV1 from a dict
scheduling_update_scheduling_shift_request_v1_from_dict = SchedulingUpdateSchedulingShiftRequestV1.from_dict(scheduling_update_scheduling_shift_request_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


