# SchedulingSchedulingEvaluationCoverageV1

One check the evaluation recorded, the subjects and period it covered, and whether it completed. A check absent from coverage makes no claim.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ref** | **str** | Opaque reference to this entry within the evaluation, referenced by findings and decision reasons. | 
**capability** | **str** | The check this entry records. An open-ended string. Known values: &#x60;ASSIGNMENT_OVERLAP&#x60;, &#x60;EMPLOYMENT_STATUS&#x60;. | 
**subjects** | [**List[SchedulingSchedulingEvaluationSubjectV1]**](SchedulingSchedulingEvaluationSubjectV1.md) | The subjects the check assessed. | 
**period** | [**SchedulingSchedulingEvaluationPeriodV1**](SchedulingSchedulingEvaluationPeriodV1.md) | The scope of the check. Equal to &#x60;context.window&#x60; unless the check covers a different period. | 
**status** | **str** | Whether the check completed. Treat an unknown value as incomplete. An open-ended string. Known values: &#x60;COMPLETED&#x60;. | 
**reason** | [**SchedulingSchedulingEvaluationCoverageReasonV1**](SchedulingSchedulingEvaluationCoverageReasonV1.md) | Why the check did not complete. Omitted when it completed. | [optional] 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_evaluation_coverage_v1 import SchedulingSchedulingEvaluationCoverageV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingEvaluationCoverageV1 from a JSON string
scheduling_scheduling_evaluation_coverage_v1_instance = SchedulingSchedulingEvaluationCoverageV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingEvaluationCoverageV1.to_json())

# convert the object into a dict
scheduling_scheduling_evaluation_coverage_v1_dict = scheduling_scheduling_evaluation_coverage_v1_instance.to_dict()
# create an instance of SchedulingSchedulingEvaluationCoverageV1 from a dict
scheduling_scheduling_evaluation_coverage_v1_from_dict = SchedulingSchedulingEvaluationCoverageV1.from_dict(scheduling_scheduling_evaluation_coverage_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


