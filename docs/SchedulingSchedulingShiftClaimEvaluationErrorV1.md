# SchedulingSchedulingShiftClaimEvaluationErrorV1

Why one item could not be evaluated. A record that does not exist and one the caller may not see share a code, so an error never confirms that a hidden record exists. A claim that is no longer pending, or that approval would refuse, is a `409` or `422`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ref** | **str** | The &#x60;ref&#x60; of the request item that failed. | 
**status** | **int** | The HTTP status the failure would have had as a request of its own. | 
**code** | **str** | Machine-readable reason. Known values: &#x60;invalid_employee_id&#x60;, &#x60;invalid_shift_id&#x60;, &#x60;invalid_shift_claim_id&#x60;, &#x60;shift_claim_not_pending&#x60;, &#x60;employee_already_assigned&#x60;, &#x60;shift_full&#x60;, &#x60;employee_not_eligible_for_shift&#x60;. | 
**title** | **str** | Short summary of the problem. | 
**detail** | **str** | Explanation of the problem. | 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_shift_claim_evaluation_error_v1 import SchedulingSchedulingShiftClaimEvaluationErrorV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingShiftClaimEvaluationErrorV1 from a JSON string
scheduling_scheduling_shift_claim_evaluation_error_v1_instance = SchedulingSchedulingShiftClaimEvaluationErrorV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingShiftClaimEvaluationErrorV1.to_json())

# convert the object into a dict
scheduling_scheduling_shift_claim_evaluation_error_v1_dict = scheduling_scheduling_shift_claim_evaluation_error_v1_instance.to_dict()
# create an instance of SchedulingSchedulingShiftClaimEvaluationErrorV1 from a dict
scheduling_scheduling_shift_claim_evaluation_error_v1_from_dict = SchedulingSchedulingShiftClaimEvaluationErrorV1.from_dict(scheduling_scheduling_shift_claim_evaluation_error_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


