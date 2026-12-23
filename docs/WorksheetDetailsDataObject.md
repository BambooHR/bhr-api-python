# WorksheetDetailsDataObject

Enhanced worksheet details for compensation planning API. Pre-condition: User has permission to access compensation planning. Post-condition: Returns complete worksheet data with approval flows.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**has_recommendations** | **bool** | Whether the cycle has any recommendations | [optional] 
**has_approvals** | **bool** | Whether the cycle has any approval flows | [optional] 
**is_admin** | **bool** | Whether the current user is an admin | [optional] 
**completed_v1_needs_migration** | **bool** | Whether the cycle is from V1 | [optional] 
**has_change_comms** | **bool** | Whether the cycle has change comms | [optional] 
**dismiss_view_all_banner** | **bool** | Whether the view all banner has been dismissed | [optional] 
**current_worksheet** | [**CurrentWorksheetDataObject**](CurrentWorksheetDataObject.md) | The current worksheet details | [optional] 

## Example

```python
from bamboohr_sdk.models.worksheet_details_data_object import WorksheetDetailsDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of WorksheetDetailsDataObject from a JSON string
worksheet_details_data_object_instance = WorksheetDetailsDataObject.from_json(json)
# print the JSON string representation of the object
print(WorksheetDetailsDataObject.to_json())

# convert the object into a dict
worksheet_details_data_object_dict = worksheet_details_data_object_instance.to_dict()
# create an instance of WorksheetDetailsDataObject from a dict
worksheet_details_data_object_from_dict = WorksheetDetailsDataObject.from_dict(worksheet_details_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


