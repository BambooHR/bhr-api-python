# SchedulingSchedulingEvaluationContextV1

The business question evaluated and the scheduling basis it was evaluated on.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**question** | **str** | The business question the server evaluated. An open-ended string. Known values: &#x60;EMPLOYEE_ASSIGNMENT&#x60;. | 
**subjects** | [**List[SchedulingSchedulingEvaluationSubjectV1]**](SchedulingSchedulingEvaluationSubjectV1.md) | The subjects the question is about. &#x60;EMPLOYEE_ASSIGNMENT&#x60; has one employee and the target shift. | 
**state** | **str** | The state assessed. &#x60;PROPOSED&#x60; assesses a hypothetical assignment. An open-ended string. Known values: &#x60;PROPOSED&#x60;. | 
**schedule_view** | **str** | The schedule data the evaluation reads. &#x60;PUBLISHED&#x60; uses published times and assignments and ignores draft and staged edits. An open-ended string. Known values: &#x60;PUBLISHED&#x60;. | 
**window** | [**SchedulingSchedulingEvaluationPeriodV1**](SchedulingSchedulingEvaluationPeriodV1.md) | The reporting window. It does not bound all supporting data the evaluation read. | 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_evaluation_context_v1 import SchedulingSchedulingEvaluationContextV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingEvaluationContextV1 from a JSON string
scheduling_scheduling_evaluation_context_v1_instance = SchedulingSchedulingEvaluationContextV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingEvaluationContextV1.to_json())

# convert the object into a dict
scheduling_scheduling_evaluation_context_v1_dict = scheduling_scheduling_evaluation_context_v1_instance.to_dict()
# create an instance of SchedulingSchedulingEvaluationContextV1 from a dict
scheduling_scheduling_evaluation_context_v1_from_dict = SchedulingSchedulingEvaluationContextV1.from_dict(scheduling_scheduling_evaluation_context_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


