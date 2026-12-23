# DataRequestGroupByInnerOneOfBucket

Bucket strategy. Only a date bucket is supported.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**interval** | **str** |  | [optional] 
**fill_empty** | **bool** | Return the buckets with no rows as empty groups. Defaults to false. | [optional] 

## Example

```python
from bamboohr_sdk.models.data_request_group_by_inner_one_of_bucket import DataRequestGroupByInnerOneOfBucket

# TODO update the JSON string below
json = "{}"
# create an instance of DataRequestGroupByInnerOneOfBucket from a JSON string
data_request_group_by_inner_one_of_bucket_instance = DataRequestGroupByInnerOneOfBucket.from_json(json)
# print the JSON string representation of the object
print(DataRequestGroupByInnerOneOfBucket.to_json())

# convert the object into a dict
data_request_group_by_inner_one_of_bucket_dict = data_request_group_by_inner_one_of_bucket_instance.to_dict()
# create an instance of DataRequestGroupByInnerOneOfBucket from a dict
data_request_group_by_inner_one_of_bucket_from_dict = DataRequestGroupByInnerOneOfBucket.from_dict(data_request_group_by_inner_one_of_bucket_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


