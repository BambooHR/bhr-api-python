# PerformanceScoresData

Employee performance scores data

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**performance_assessment_id** | **str** | Performance assessment ID | [optional] 
**engagement_score** | **float** | Engagement score | [optional] 
**value_score** | **float** | Value score | [optional] 
**assessment_date** | **datetime** | Assessment date | [optional] 

## Example

```python
from bamboohr_sdk.models.performance_scores_data import PerformanceScoresData

# TODO update the JSON string below
json = "{}"
# create an instance of PerformanceScoresData from a JSON string
performance_scores_data_instance = PerformanceScoresData.from_json(json)
# print the JSON string representation of the object
print(PerformanceScoresData.to_json())

# convert the object into a dict
performance_scores_data_dict = performance_scores_data_instance.to_dict()
# create an instance of PerformanceScoresData from a dict
performance_scores_data_from_dict = PerformanceScoresData.from_dict(performance_scores_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


