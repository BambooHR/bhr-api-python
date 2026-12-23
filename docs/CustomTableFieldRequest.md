# CustomTableFieldRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The id of the Custom Table Field to be edited. Provide the existing column&#39;s id to update it in place; omit to add a new column. | [optional] 
**table_id** | **int** | The id of the Custom Table where the Custom Table Field will be added | [optional] 
**name** | **str** | The name of the Custom Table Field to be edited / created | [optional] 
**type** | **str** | The type of the Custom Table Field to be edited / created | [optional] 
**sort_field** | **bool** | Whether the Custom Table Field is a sort field or not | [optional] 
**display** | **bool** | Whether the Custom Table Field is displayed or not | [optional] 
**summarize** | **str** | The summarize of the Custom Table Field to be edited / created | [optional] 
**values** | **List[str]** | The values of the Custom Table Field to be edited / created | [optional] 

## Example

```python
from bamboohr_sdk.models.custom_table_field_request import CustomTableFieldRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTableFieldRequest from a JSON string
custom_table_field_request_instance = CustomTableFieldRequest.from_json(json)
# print the JSON string representation of the object
print(CustomTableFieldRequest.to_json())

# convert the object into a dict
custom_table_field_request_dict = custom_table_field_request_instance.to_dict()
# create an instance of CustomTableFieldRequest from a dict
custom_table_field_request_from_dict = CustomTableFieldRequest.from_dict(custom_table_field_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


