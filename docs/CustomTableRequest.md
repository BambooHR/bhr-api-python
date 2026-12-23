# CustomTableRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The id of the Custom Table. Ignored on write: the table id always comes from the path (edit) or is assigned by the server (create). | [optional] 
**name** | **str** | The name of the Custom Table to be edited / created | [optional] 
**type** | **str** | The type of the Custom Table to be edited / created | [optional] 
**tab** | [**CustomTableRequestTab**](CustomTableRequestTab.md) |  | [optional] 
**sort_order_direction** | **str** | The sort order direction of the Custom Table | [optional] 
**allow_edits** | **bool** | Whether the Custom Table allows edits or not | [optional] 
**columns** | [**List[CustomTableFieldRequest]**](CustomTableFieldRequest.md) | The columns of the Custom Table to be edited / created | [optional] 

## Example

```python
from bamboohr_sdk.models.custom_table_request import CustomTableRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTableRequest from a JSON string
custom_table_request_instance = CustomTableRequest.from_json(json)
# print the JSON string representation of the object
print(CustomTableRequest.to_json())

# convert the object into a dict
custom_table_request_dict = custom_table_request_instance.to_dict()
# create an instance of CustomTableRequest from a dict
custom_table_request_from_dict = CustomTableRequest.from_dict(custom_table_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


