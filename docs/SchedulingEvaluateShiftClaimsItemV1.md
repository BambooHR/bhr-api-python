# SchedulingEvaluateShiftClaimsItemV1

One claim to evaluate, in one of two forms. A reference gives a `shiftClaimId` and asks whether that pending claim could be approved. A proposal gives an `employeeId` and a `shiftId` and asks what the rules say if the employee took the shift. An item never has both forms. An item is an independent alternative and never sees the other items.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ref** | **str** | Your identifier for this item, unique within the request. The response echoes it on the item&#39;s result or error. | 
**shift_claim_id** | **str** | Reference form: the existing claim to evaluate for approval, at its claimant and shift as they are now. Exclusive with &#x60;employeeId&#x60; and &#x60;shiftId&#x60;. A claim that does not exist and one the caller may not see both fail the item with &#x60;invalid_shift_claim_id&#x60;, a claim that is no longer pending fails it with &#x60;shift_claim_not_pending&#x60;, and a claim that approval would refuse fails it with that refusal code: &#x60;employee_already_assigned&#x60;, &#x60;shift_full&#x60; or &#x60;employee_not_eligible_for_shift&#x60;. | [optional] 
**employee_id** | **int** | Proposal form: the employee who would claim the shift. Required with &#x60;shiftId&#x60;, and exclusive with &#x60;shiftClaimId&#x60;. | [optional] 
**shift_id** | **str** | Proposal form: the shift they would claim. Required with &#x60;employeeId&#x60;, and exclusive with &#x60;shiftClaimId&#x60;. A recurring occurrence has a composite ID, &lt;definitionUuid&gt;_&lt;Ymd\\THis&gt;, which resolves to the occurrence once it has a row. A projected occurrence that has no row yet is never open, so it fails the item with &#x60;invalid_shift_id&#x60;. | [optional] 
**actions** | **List[str]** | The actions to decide. Each action gets its own evaluation in the result. A reference item takes exactly &#x60;APPROVE_SHIFT_CLAIM&#x60;, and a proposal item takes exactly &#x60;CLAIM_SHIFT&#x60;. | 

## Example

```python
from bamboohr_sdk.models.scheduling_evaluate_shift_claims_item_v1 import SchedulingEvaluateShiftClaimsItemV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingEvaluateShiftClaimsItemV1 from a JSON string
scheduling_evaluate_shift_claims_item_v1_instance = SchedulingEvaluateShiftClaimsItemV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingEvaluateShiftClaimsItemV1.to_json())

# convert the object into a dict
scheduling_evaluate_shift_claims_item_v1_dict = scheduling_evaluate_shift_claims_item_v1_instance.to_dict()
# create an instance of SchedulingEvaluateShiftClaimsItemV1 from a dict
scheduling_evaluate_shift_claims_item_v1_from_dict = SchedulingEvaluateShiftClaimsItemV1.from_dict(scheduling_evaluate_shift_claims_item_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


