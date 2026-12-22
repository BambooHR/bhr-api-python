# SchedulingShiftClaimEvaluationRefusalV1

The scheduling rules refused the action. It is plain `application/json` rather than problem details, and carries the `evaluation` behind the refusal.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Problem type URI identifying the error category | [optional] 
**title** | **str** | Short, human-readable summary of the problem type | [optional] 
**status** | **int** | HTTP status code for the error | [optional] 
**detail** | **str** | Detailed, human-readable explanation specific to this occurrence of the problem | [optional] 
**instance** | **str** | URI reference that identifies the specific occurrence of the problem | [optional] 
**code** | **str** | The refusal category: &#x60;assignment_evaluation_blocked&#x60;, or &#x60;assignment_evaluation_undetermined&#x60; when the evaluation could not be completed. | 
**fields** | **Dict[str, str]** |  | [optional] 
**evaluation** | [**SchedulingSchedulingEvaluationV1**](SchedulingSchedulingEvaluationV1.md) |  | 

## Example

```python
from bamboohr_sdk.models.scheduling_shift_claim_evaluation_refusal_v1 import SchedulingShiftClaimEvaluationRefusalV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingShiftClaimEvaluationRefusalV1 from a JSON string
scheduling_shift_claim_evaluation_refusal_v1_instance = SchedulingShiftClaimEvaluationRefusalV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingShiftClaimEvaluationRefusalV1.to_json())

# convert the object into a dict
scheduling_shift_claim_evaluation_refusal_v1_dict = scheduling_shift_claim_evaluation_refusal_v1_instance.to_dict()
# create an instance of SchedulingShiftClaimEvaluationRefusalV1 from a dict
scheduling_shift_claim_evaluation_refusal_v1_from_dict = SchedulingShiftClaimEvaluationRefusalV1.from_dict(scheduling_shift_claim_evaluation_refusal_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


