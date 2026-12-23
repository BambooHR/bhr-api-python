# SchedulingSchedulingShiftClaimV1

An employee's claim on an open shift: who claimed, which shift, and where it stands. It carries the minimum display summary of its shift for callers who cannot read the shift itself; SchedulingShift remains the source for everything else, including the policy that governs how a claim is handled.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The unique ID of this claim. | [readonly] 
**shift_id** | **str** | The ID of the shift being claimed. | [readonly] 
**employee_id** | **int** | The ID of the employee who claimed the shift. | 
**status** | **str** | Where the claim stands. Only a pending claim can be withdrawn. A first-come-first-served claim is never pending because it is approved when it is created. | 
**resolution_reason** | **str** | Why the claim was declined. Kept separate from status so that being denied and the shift filling are distinguishable. | [readonly] 
**created_at** | **datetime** | UTC timestamp when the claim was received. This is the single source of truth for queue order. | [readonly] 
**updated_at** | **datetime** | UTC timestamp when the claim was last updated. | [readonly] 
**shift** | [**SchedulingSchedulingShiftClaimShiftV1**](SchedulingSchedulingShiftClaimShiftV1.md) | A read-only summary of the claimed shift, present on every claim including one whose shift has filled or been deleted. | 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_shift_claim_v1 import SchedulingSchedulingShiftClaimV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingShiftClaimV1 from a JSON string
scheduling_scheduling_shift_claim_v1_instance = SchedulingSchedulingShiftClaimV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingShiftClaimV1.to_json())

# convert the object into a dict
scheduling_scheduling_shift_claim_v1_dict = scheduling_scheduling_shift_claim_v1_instance.to_dict()
# create an instance of SchedulingSchedulingShiftClaimV1 from a dict
scheduling_scheduling_shift_claim_v1_from_dict = SchedulingSchedulingShiftClaimV1.from_dict(scheduling_scheduling_shift_claim_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


