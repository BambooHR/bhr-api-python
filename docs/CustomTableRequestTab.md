# CustomTableRequestTab

The id of the tab where the Custom Table will be added or moved. Accepts either the integer or numeric-string form of a page id, such as the `pageId` returned by List Custom Fields.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from bamboohr_sdk.models.custom_table_request_tab import CustomTableRequestTab

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTableRequestTab from a JSON string
custom_table_request_tab_instance = CustomTableRequestTab.from_json(json)
# print the JSON string representation of the object
print(CustomTableRequestTab.to_json())

# convert the object into a dict
custom_table_request_tab_dict = custom_table_request_tab_instance.to_dict()
# create an instance of CustomTableRequestTab from a dict
custom_table_request_tab_from_dict = CustomTableRequestTab.from_dict(custom_table_request_tab_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


