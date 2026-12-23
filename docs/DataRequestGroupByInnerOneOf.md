# DataRequestGroupByInnerOneOf

Field with a bucket.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | **str** | Field name. | 
**bucket** | [**DataRequestGroupByInnerOneOfBucket**](DataRequestGroupByInnerOneOfBucket.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.data_request_group_by_inner_one_of import DataRequestGroupByInnerOneOf

# TODO update the JSON string below
json = "{}"
# create an instance of DataRequestGroupByInnerOneOf from a JSON string
data_request_group_by_inner_one_of_instance = DataRequestGroupByInnerOneOf.from_json(json)
# print the JSON string representation of the object
print(DataRequestGroupByInnerOneOf.to_json())

# convert the object into a dict
data_request_group_by_inner_one_of_dict = data_request_group_by_inner_one_of_instance.to_dict()
# create an instance of DataRequestGroupByInnerOneOf from a dict
data_request_group_by_inner_one_of_from_dict = DataRequestGroupByInnerOneOf.from_dict(data_request_group_by_inner_one_of_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


