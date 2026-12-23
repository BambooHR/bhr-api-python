# CustomTableFieldViewObject

Represents a single field in a custom table

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The id of the Custom Field | [optional] 
**name** | **str** | The name of the Custom Field | [optional] 
**type** | **str** | The type of the Custom Field | [optional] 
**is_encrypted** | **bool** | Whether the Custom Field is encrypted or not | [optional] 
**is_calculated** | **bool** | Whether the Custom Field is calculated or not | [optional] 
**is_required** | **bool** | Whether the Custom Field is required or not | [optional] 
**order** | **int** | The order of the Custom Field | [optional] 
**summarize** | **str** | The aggregation applied when computing totals for this field. Only meaningful for custom table columns; always \&quot;none\&quot; for standalone custom fields and for the custom table object itself. | [optional] 
**values** | **List[str]** | The values of the Custom Field | [optional] 
**sort_field** | **bool** | Whether this field is used for sorting the table | [optional] 

## Example

```python
from bamboohr_sdk.models.custom_table_field_view_object import CustomTableFieldViewObject

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTableFieldViewObject from a JSON string
custom_table_field_view_object_instance = CustomTableFieldViewObject.from_json(json)
# print the JSON string representation of the object
print(CustomTableFieldViewObject.to_json())

# convert the object into a dict
custom_table_field_view_object_dict = custom_table_field_view_object_instance.to_dict()
# create an instance of CustomTableFieldViewObject from a dict
custom_table_field_view_object_from_dict = CustomTableFieldViewObject.from_dict(custom_table_field_view_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


