# DataRequestGroupByInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | **str** | Field name. | 
**bucket** | [**DataRequestGroupByInnerOneOfBucket**](DataRequestGroupByInnerOneOfBucket.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.data_request_group_by_inner import DataRequestGroupByInner

# TODO update the JSON string below
json = "{}"
# create an instance of DataRequestGroupByInner from a JSON string
data_request_group_by_inner_instance = DataRequestGroupByInner.from_json(json)
# print the JSON string representation of the object
print(DataRequestGroupByInner.to_json())

# convert the object into a dict
data_request_group_by_inner_dict = data_request_group_by_inner_instance.to_dict()
# create an instance of DataRequestGroupByInner from a dict
data_request_group_by_inner_from_dict = DataRequestGroupByInner.from_dict(data_request_group_by_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


