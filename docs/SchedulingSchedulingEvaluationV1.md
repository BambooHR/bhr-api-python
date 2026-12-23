# SchedulingSchedulingEvaluationV1

The answer to one evaluation question under at most one action: what was evaluated, what was found, which checks ran, and the decision.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**context** | [**SchedulingSchedulingEvaluationContextV1**](SchedulingSchedulingEvaluationContextV1.md) |  | 
**evaluated_at** | **datetime** | UTC timestamp of when the evaluation was computed. It is not a freshness guarantee or a snapshot token. | 
**findings** | [**List[SchedulingSchedulingEvaluationFindingV1]**](SchedulingSchedulingEvaluationFindingV1.md) | The findings the caller may see. Array order has no meaning. | 
**coverage** | [**List[SchedulingSchedulingEvaluationCoverageV1]**](SchedulingSchedulingEvaluationCoverageV1.md) | Every check the evaluation recorded. | 
**decision** | [**SchedulingSchedulingEvaluationDecisionV1**](SchedulingSchedulingEvaluationDecisionV1.md) | The action-policy outcome, or null when no action policy was applied. | 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_evaluation_v1 import SchedulingSchedulingEvaluationV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingEvaluationV1 from a JSON string
scheduling_scheduling_evaluation_v1_instance = SchedulingSchedulingEvaluationV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingEvaluationV1.to_json())

# convert the object into a dict
scheduling_scheduling_evaluation_v1_dict = scheduling_scheduling_evaluation_v1_instance.to_dict()
# create an instance of SchedulingSchedulingEvaluationV1 from a dict
scheduling_scheduling_evaluation_v1_from_dict = SchedulingSchedulingEvaluationV1.from_dict(scheduling_scheduling_evaluation_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


