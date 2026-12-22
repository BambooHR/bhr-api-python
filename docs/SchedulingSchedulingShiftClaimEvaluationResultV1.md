# SchedulingSchedulingShiftClaimEvaluationResultV1

The answer for one item that was evaluated.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ref** | **str** | The &#x60;ref&#x60; of the request item this result answers. | 
**evaluations** | [**List[SchedulingSchedulingEvaluationV1]**](SchedulingSchedulingEvaluationV1.md) | One evaluation for each action the item requested. Find an evaluation by its decision&#39;s &#x60;action&#x60;, never by position. | 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_shift_claim_evaluation_result_v1 import SchedulingSchedulingShiftClaimEvaluationResultV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingShiftClaimEvaluationResultV1 from a JSON string
scheduling_scheduling_shift_claim_evaluation_result_v1_instance = SchedulingSchedulingShiftClaimEvaluationResultV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingShiftClaimEvaluationResultV1.to_json())

# convert the object into a dict
scheduling_scheduling_shift_claim_evaluation_result_v1_dict = scheduling_scheduling_shift_claim_evaluation_result_v1_instance.to_dict()
# create an instance of SchedulingSchedulingShiftClaimEvaluationResultV1 from a dict
scheduling_scheduling_shift_claim_evaluation_result_v1_from_dict = SchedulingSchedulingShiftClaimEvaluationResultV1.from_dict(scheduling_scheduling_shift_claim_evaluation_result_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


