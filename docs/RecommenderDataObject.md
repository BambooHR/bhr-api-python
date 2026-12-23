# RecommenderDataObject

Information about the employee who recommends compensation changes

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **str** | ID of the recommending employee (can be null if final approver is set) | [optional] 
**is_org_chart_default** | **bool** | Whether this recommender is the default from the org chart | [optional] 
**is_deleted** | **bool** | Whether the recommender has been deleted from the system | [optional] 

## Example

```python
from bamboohr_sdk.models.recommender_data_object import RecommenderDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of RecommenderDataObject from a JSON string
recommender_data_object_instance = RecommenderDataObject.from_json(json)
# print the JSON string representation of the object
print(RecommenderDataObject.to_json())

# convert the object into a dict
recommender_data_object_dict = recommender_data_object_instance.to_dict()
# create an instance of RecommenderDataObject from a dict
recommender_data_object_from_dict = RecommenderDataObject.from_dict(recommender_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


