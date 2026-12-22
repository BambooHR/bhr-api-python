# SchedulingSchedulingEvaluationPeriodV1

A half-open period: start included, end excluded, with start strictly before end.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **datetime** | UTC timestamp of the start of the period, inclusive. | 
**end** | **datetime** | UTC timestamp of the end of the period, exclusive. | 
**timezone** | **str** | IANA timezone that explains calendar boundaries such as a workweek. It never changes the UTC instants. Omitted when the period has no calendar meaning. | [optional] 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_evaluation_period_v1 import SchedulingSchedulingEvaluationPeriodV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingEvaluationPeriodV1 from a JSON string
scheduling_scheduling_evaluation_period_v1_instance = SchedulingSchedulingEvaluationPeriodV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingEvaluationPeriodV1.to_json())

# convert the object into a dict
scheduling_scheduling_evaluation_period_v1_dict = scheduling_scheduling_evaluation_period_v1_instance.to_dict()
# create an instance of SchedulingSchedulingEvaluationPeriodV1 from a dict
scheduling_scheduling_evaluation_period_v1_from_dict = SchedulingSchedulingEvaluationPeriodV1.from_dict(scheduling_scheduling_evaluation_period_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


