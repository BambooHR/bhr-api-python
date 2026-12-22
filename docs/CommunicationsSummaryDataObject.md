# CommunicationsSummaryDataObject

Readiness and errors for the communications feature tab.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ready** | **bool** | Whether this feature is ready for use. | [optional] 
**tab_key** | **str** | Tab key for the feature (used for navigation). | [optional] 
**errors** | **List[str]** | Errors preventing readiness. Each string describes a missing or invalid requirement. | [optional] 

## Example

```python
from bamboohr_sdk.models.communications_summary_data_object import CommunicationsSummaryDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of CommunicationsSummaryDataObject from a JSON string
communications_summary_data_object_instance = CommunicationsSummaryDataObject.from_json(json)
# print the JSON string representation of the object
print(CommunicationsSummaryDataObject.to_json())

# convert the object into a dict
communications_summary_data_object_dict = communications_summary_data_object_instance.to_dict()
# create an instance of CommunicationsSummaryDataObject from a dict
communications_summary_data_object_from_dict = CommunicationsSummaryDataObject.from_dict(communications_summary_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


