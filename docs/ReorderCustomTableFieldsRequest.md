# ReorderCustomTableFieldsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Custom table ID. Ignored on write: the table id always comes from the path. | [optional] 
**columns** | **List[int]** | Array of custom field IDs in the new order. Must include the ID of every field currently in the table. | 

## Example

```python
from bamboohr_sdk.models.reorder_custom_table_fields_request import ReorderCustomTableFieldsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ReorderCustomTableFieldsRequest from a JSON string
reorder_custom_table_fields_request_instance = ReorderCustomTableFieldsRequest.from_json(json)
# print the JSON string representation of the object
print(ReorderCustomTableFieldsRequest.to_json())

# convert the object into a dict
reorder_custom_table_fields_request_dict = reorder_custom_table_fields_request_instance.to_dict()
# create an instance of ReorderCustomTableFieldsRequest from a dict
reorder_custom_table_fields_request_from_dict = ReorderCustomTableFieldsRequest.from_dict(reorder_custom_table_fields_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


