# DetailsAndCurrencySummaryDataObject

Readiness and errors for the details and currency feature tab.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ready** | **bool** | Whether this feature is ready for use. | [optional] 
**tab_key** | **str** | Tab key for the feature (used for navigation). | [optional] 
**errors** | **List[str]** | Errors preventing readiness. Each string describes a missing or invalid requirement. | [optional] 

## Example

```python
from bamboohr_sdk.models.details_and_currency_summary_data_object import DetailsAndCurrencySummaryDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of DetailsAndCurrencySummaryDataObject from a JSON string
details_and_currency_summary_data_object_instance = DetailsAndCurrencySummaryDataObject.from_json(json)
# print the JSON string representation of the object
print(DetailsAndCurrencySummaryDataObject.to_json())

# convert the object into a dict
details_and_currency_summary_data_object_dict = details_and_currency_summary_data_object_instance.to_dict()
# create an instance of DetailsAndCurrencySummaryDataObject from a dict
details_and_currency_summary_data_object_from_dict = DetailsAndCurrencySummaryDataObject.from_dict(details_and_currency_summary_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


