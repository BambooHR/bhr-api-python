# SchedulingCreateSchedulingShiftClaimV1

Request object for claiming a shift. The claimant is always the authenticated employee.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**shift_id** | **str** | The ID of the shift to claim. A recurring occurrence has a composite ID, &lt;definitionUuid&gt;_&lt;Ymd\\THis&gt;, which resolves to the occurrence once it has a row. A projected occurrence that has no row yet is not claimable. | 

## Example

```python
from bamboohr_sdk.models.scheduling_create_scheduling_shift_claim_v1 import SchedulingCreateSchedulingShiftClaimV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingCreateSchedulingShiftClaimV1 from a JSON string
scheduling_create_scheduling_shift_claim_v1_instance = SchedulingCreateSchedulingShiftClaimV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingCreateSchedulingShiftClaimV1.to_json())

# convert the object into a dict
scheduling_create_scheduling_shift_claim_v1_dict = scheduling_create_scheduling_shift_claim_v1_instance.to_dict()
# create an instance of SchedulingCreateSchedulingShiftClaimV1 from a dict
scheduling_create_scheduling_shift_claim_v1_from_dict = SchedulingCreateSchedulingShiftClaimV1.from_dict(scheduling_create_scheduling_shift_claim_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


