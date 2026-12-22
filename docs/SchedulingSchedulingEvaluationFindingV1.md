# SchedulingSchedulingEvaluationFindingV1

One result of an evaluation. `type` and `code` together identify the schema of `details`; dispatch on that pair and tolerate unfamiliar pairs. Do not infer treatment from type or code.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ref** | **str** | Opaque reference to this finding within the evaluation. It is not a durable ID and does not match equivalent findings across evaluations. | 
**coverage_ref** | **str** | The &#x60;ref&#x60; of the coverage entry that produced this finding. | 
**type** | **str** | The payload family. An open-ended string. Known values: &#x60;VIOLATION&#x60;. | 
**code** | **str** | The specific payload within the type. An open-ended string. Known values: &#x60;ASSIGNMENT_OVERLAP&#x60;, &#x60;EMPLOYEE_NOT_ACTIVE&#x60;. | 
**subjects** | [**List[SchedulingSchedulingEvaluationSubjectV1]**](SchedulingSchedulingEvaluationSubjectV1.md) | The subjects this finding concerns. | 
**period** | [**SchedulingSchedulingEvaluationPeriodV1**](SchedulingSchedulingEvaluationPeriodV1.md) | The interval the finding reports. Present for time-based findings, including every &#x60;ASSIGNMENT_OVERLAP&#x60;. | [optional] 
**treatment** | **str** | How the decision&#39;s action policy treats this finding. Without an action policy it is &#x60;INFORMATIONAL&#x60;. An open-ended string. Known values: &#x60;BLOCKING&#x60;. | 
**details** | **object** | The payload, with a schema identified by &#x60;type&#x60; and &#x60;code&#x60;. &#x60;VIOLATION&#x60;/&#x60;ASSIGNMENT_OVERLAP&#x60; uses &#x60;Scheduling-AssignmentOverlapFindingDetails-V1&#x60;, and &#x60;VIOLATION&#x60;/&#x60;EMPLOYEE_NOT_ACTIVE&#x60; uses &#x60;Scheduling-EmployeeNotActiveFindingDetails-V1&#x60;. | 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_evaluation_finding_v1 import SchedulingSchedulingEvaluationFindingV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingEvaluationFindingV1 from a JSON string
scheduling_scheduling_evaluation_finding_v1_instance = SchedulingSchedulingEvaluationFindingV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingEvaluationFindingV1.to_json())

# convert the object into a dict
scheduling_scheduling_evaluation_finding_v1_dict = scheduling_scheduling_evaluation_finding_v1_instance.to_dict()
# create an instance of SchedulingSchedulingEvaluationFindingV1 from a dict
scheduling_scheduling_evaluation_finding_v1_from_dict = SchedulingSchedulingEvaluationFindingV1.from_dict(scheduling_scheduling_evaluation_finding_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


