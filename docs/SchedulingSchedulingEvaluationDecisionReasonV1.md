# SchedulingSchedulingEvaluationDecisionReasonV1

One machine-readable explanation of a decision outcome. Reasons carry no display text and their order has no meaning.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | Why the decision has its outcome. Show generic text for an unknown value, and still honor the outcome. A reason the caller may not see is &#x60;RESTRICTED_REASON&#x60;, which references nothing. An open-ended string. Known values: &#x60;ASSIGNMENT_OVERLAP&#x60;, &#x60;EMPLOYEE_NOT_ACTIVE&#x60;, &#x60;RESTRICTED_REASON&#x60;. | 
**finding_refs** | **List[str]** | The &#x60;ref&#x60;s of the findings behind this reason. Omitted when the reason references no finding. | [optional] 
**coverage_refs** | **List[str]** | The &#x60;ref&#x60;s of the coverage entries behind this reason. Omitted when the reason references no coverage entry. | [optional] 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_evaluation_decision_reason_v1 import SchedulingSchedulingEvaluationDecisionReasonV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingEvaluationDecisionReasonV1 from a JSON string
scheduling_scheduling_evaluation_decision_reason_v1_instance = SchedulingSchedulingEvaluationDecisionReasonV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingEvaluationDecisionReasonV1.to_json())

# convert the object into a dict
scheduling_scheduling_evaluation_decision_reason_v1_dict = scheduling_scheduling_evaluation_decision_reason_v1_instance.to_dict()
# create an instance of SchedulingSchedulingEvaluationDecisionReasonV1 from a dict
scheduling_scheduling_evaluation_decision_reason_v1_from_dict = SchedulingSchedulingEvaluationDecisionReasonV1.from_dict(scheduling_scheduling_evaluation_decision_reason_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


