# RecommendationIncreaseDataObject

Compensation recommendation increase data

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** | Amount of the increase | [optional] 
**type** | **str** | Type of the increase (currency or percentage) | [optional] 

## Example

```python
from bamboohr_sdk.models.recommendation_increase_data_object import RecommendationIncreaseDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of RecommendationIncreaseDataObject from a JSON string
recommendation_increase_data_object_instance = RecommendationIncreaseDataObject.from_json(json)
# print the JSON string representation of the object
print(RecommendationIncreaseDataObject.to_json())

# convert the object into a dict
recommendation_increase_data_object_dict = recommendation_increase_data_object_instance.to_dict()
# create an instance of RecommendationIncreaseDataObject from a dict
recommendation_increase_data_object_from_dict = RecommendationIncreaseDataObject.from_dict(recommendation_increase_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


