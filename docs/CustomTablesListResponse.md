# CustomTablesListResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[CustomFieldDefinitionResponseObject]**](CustomFieldDefinitionResponseObject.md) |  | [optional] 
**meta** | [**PaginationMetaData**](PaginationMetaData.md) | The pagination metadata for the response. | [optional] 
**links** | [**Dict[str, AvailableAction]**](AvailableAction.md) | Hypermedia links for collection navigation (next, prev) and available collection actions (e.g., create). Actions are permission-based and may vary. | [optional] 

## Example

```python
from bamboohr_sdk.models.custom_tables_list_response import CustomTablesListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTablesListResponse from a JSON string
custom_tables_list_response_instance = CustomTablesListResponse.from_json(json)
# print the JSON string representation of the object
print(CustomTablesListResponse.to_json())

# convert the object into a dict
custom_tables_list_response_dict = custom_tables_list_response_instance.to_dict()
# create an instance of CustomTablesListResponse from a dict
custom_tables_list_response_from_dict = CustomTablesListResponse.from_dict(custom_tables_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


