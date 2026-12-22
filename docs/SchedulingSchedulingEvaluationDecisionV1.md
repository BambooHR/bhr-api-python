# SchedulingSchedulingEvaluationDecisionV1

Whether the evaluation's requirements permit an action. It does not authorize the action: claim status, permissions, and other prerequisites are checked separately, and a write re-evaluates.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | **str** | The action decided. An open-ended string. Known values: &#x60;CLAIM_SHIFT&#x60;, &#x60;APPROVE_SHIFT_CLAIM&#x60;. | 
**outcome** | **str** | The outcome. Only &#x60;ALLOWED&#x60; permits the action; treat any other or unknown value as not permitting it. An open-ended string. Known values: &#x60;ALLOWED&#x60;, &#x60;BLOCKED&#x60;. | 
**reasons** | [**List[SchedulingSchedulingEvaluationDecisionReasonV1]**](SchedulingSchedulingEvaluationDecisionReasonV1.md) | The reasons for the outcome, one per reason code. | 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_evaluation_decision_v1 import SchedulingSchedulingEvaluationDecisionV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingEvaluationDecisionV1 from a JSON string
scheduling_scheduling_evaluation_decision_v1_instance = SchedulingSchedulingEvaluationDecisionV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingEvaluationDecisionV1.to_json())

# convert the object into a dict
scheduling_scheduling_evaluation_decision_v1_dict = scheduling_scheduling_evaluation_decision_v1_instance.to_dict()
# create an instance of SchedulingSchedulingEvaluationDecisionV1 from a dict
scheduling_scheduling_evaluation_decision_v1_from_dict = SchedulingSchedulingEvaluationDecisionV1.from_dict(scheduling_scheduling_evaluation_decision_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


