# DataRequestHavingInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | **str** | Field name of the aggregation. | 
**aggregation_type** | **str** | Aggregation type requested for the field. | 
**operator** | **str** | Comparison operator. | 
**value** | **float** | Number to compare the group&#39;s aggregated value with. | 

## Example

```python
from bamboohr_sdk.models.data_request_having_inner import DataRequestHavingInner

# TODO update the JSON string below
json = "{}"
# create an instance of DataRequestHavingInner from a JSON string
data_request_having_inner_instance = DataRequestHavingInner.from_json(json)
# print the JSON string representation of the object
print(DataRequestHavingInner.to_json())

# convert the object into a dict
data_request_having_inner_dict = data_request_having_inner_instance.to_dict()
# create an instance of DataRequestHavingInner from a dict
data_request_having_inner_from_dict = DataRequestHavingInner.from_dict(data_request_having_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


