# CustomTableViewObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The id of the Custom Table | [optional] 
**name** | **str** | The name of the Custom Table | [optional] 
**type** | **str** | The type of the Custom Table | [optional] 
**is_encrypted** | **bool** | Whether the Custom Table is encrypted or not | [optional] 
**is_calculated** | **bool** | Whether the Custom Table is calculated or not | [optional] 
**is_required** | **bool** | Whether the Custom Table is required or not | [optional] 
**order** | **int** | The order of the Custom Table | [optional] 
**summarize** | **str** | The aggregation applied when computing totals for this field. Only meaningful for custom table columns; always \&quot;none\&quot; for standalone custom fields and for the custom table object itself. | [optional] 
**values** | **List[str]** | The values of the Custom Field | [optional] 
**fields** | [**List[CustomTableFieldViewObject]**](CustomTableFieldViewObject.md) | The fields of the Custom Table | [optional] 
**sort_order_direction** | **str** | The sort order direction of the Custom Table | [optional] 

## Example

```python
from bamboohr_sdk.models.custom_table_view_object import CustomTableViewObject

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTableViewObject from a JSON string
custom_table_view_object_instance = CustomTableViewObject.from_json(json)
# print the JSON string representation of the object
print(CustomTableViewObject.to_json())

# convert the object into a dict
custom_table_view_object_dict = custom_table_view_object_instance.to_dict()
# create an instance of CustomTableViewObject from a dict
custom_table_view_object_from_dict = CustomTableViewObject.from_dict(custom_table_view_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


