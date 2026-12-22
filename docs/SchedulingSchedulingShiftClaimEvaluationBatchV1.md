# SchedulingSchedulingShiftClaimEvaluationBatchV1

The answers to an evaluation request. Every request item appears in exactly one of `results` and `errors`, echoed by `ref`. Array position carries no meaning.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**results** | [**List[SchedulingSchedulingShiftClaimEvaluationResultV1]**](SchedulingSchedulingShiftClaimEvaluationResultV1.md) | The items that were evaluated. | 
**errors** | [**List[SchedulingSchedulingShiftClaimEvaluationErrorV1]**](SchedulingSchedulingShiftClaimEvaluationErrorV1.md) | The items that could not be evaluated. | 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_shift_claim_evaluation_batch_v1 import SchedulingSchedulingShiftClaimEvaluationBatchV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingShiftClaimEvaluationBatchV1 from a JSON string
scheduling_scheduling_shift_claim_evaluation_batch_v1_instance = SchedulingSchedulingShiftClaimEvaluationBatchV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingShiftClaimEvaluationBatchV1.to_json())

# convert the object into a dict
scheduling_scheduling_shift_claim_evaluation_batch_v1_dict = scheduling_scheduling_shift_claim_evaluation_batch_v1_instance.to_dict()
# create an instance of SchedulingSchedulingShiftClaimEvaluationBatchV1 from a dict
scheduling_scheduling_shift_claim_evaluation_batch_v1_from_dict = SchedulingSchedulingShiftClaimEvaluationBatchV1.from_dict(scheduling_scheduling_shift_claim_evaluation_batch_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


