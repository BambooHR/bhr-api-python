# SchedulingSchedulingEvaluationSubjectV1

A participant in an evaluation or finding. Subject arrays are sets, not ordered roles.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The kind of subject. An open-ended string; treat an unknown value as an unrecognized subject. Known values: &#x60;EMPLOYEE&#x60;, &#x60;SHIFT&#x60;. | 
**id** | **str** | The subject&#39;s ID, always a string. For &#x60;EMPLOYEE&#x60; it is the decimal string of the employee ID, which other Scheduling resources return as an integer. A &#x60;SHIFT&#x60; ID may identify a projected occurrence. | 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_evaluation_subject_v1 import SchedulingSchedulingEvaluationSubjectV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingEvaluationSubjectV1 from a JSON string
scheduling_scheduling_evaluation_subject_v1_instance = SchedulingSchedulingEvaluationSubjectV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingEvaluationSubjectV1.to_json())

# convert the object into a dict
scheduling_scheduling_evaluation_subject_v1_dict = scheduling_scheduling_evaluation_subject_v1_instance.to_dict()
# create an instance of SchedulingSchedulingEvaluationSubjectV1 from a dict
scheduling_scheduling_evaluation_subject_v1_from_dict = SchedulingSchedulingEvaluationSubjectV1.from_dict(scheduling_scheduling_evaluation_subject_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


