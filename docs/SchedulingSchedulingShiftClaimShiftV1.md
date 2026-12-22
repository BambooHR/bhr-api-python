# SchedulingSchedulingShiftClaimShiftV1

The minimum display summary of the shift a claim is on, for callers who cannot read the shift itself.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**schedule_id** | **str** | The ID of the schedule the shift belongs to. | 
**color** | **str** | 6 character color hex code. | 
**name** | **str** | The name of the shift. | 
**start** | **datetime** | UTC timestamp of the start of the shift. | 
**end** | **datetime** | UTC timestamp of the end of the shift. | 
**timezone** | **str** | The timezone for the shift. | 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_shift_claim_shift_v1 import SchedulingSchedulingShiftClaimShiftV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingShiftClaimShiftV1 from a JSON string
scheduling_scheduling_shift_claim_shift_v1_instance = SchedulingSchedulingShiftClaimShiftV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingShiftClaimShiftV1.to_json())

# convert the object into a dict
scheduling_scheduling_shift_claim_shift_v1_dict = scheduling_scheduling_shift_claim_shift_v1_instance.to_dict()
# create an instance of SchedulingSchedulingShiftClaimShiftV1 from a dict
scheduling_scheduling_shift_claim_shift_v1_from_dict = SchedulingSchedulingShiftClaimShiftV1.from_dict(scheduling_scheduling_shift_claim_shift_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


