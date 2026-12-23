# CycleDetailsSummaryDataObject

Details about the compensation planning cycle, including window dates, employee count, and currency.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_date** | **str** | The start date of the cycle window. | [optional] 
**end_date** | **str** | The end date of the cycle window. | [optional] 
**employee_count** | **int** | The number of employees in the cycle. | [optional] 
**cycle_currency** | **str** | The currency code for the cycle. | [optional] 

## Example

```python
from bamboohr_sdk.models.cycle_details_summary_data_object import CycleDetailsSummaryDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of CycleDetailsSummaryDataObject from a JSON string
cycle_details_summary_data_object_instance = CycleDetailsSummaryDataObject.from_json(json)
# print the JSON string representation of the object
print(CycleDetailsSummaryDataObject.to_json())

# convert the object into a dict
cycle_details_summary_data_object_dict = cycle_details_summary_data_object_instance.to_dict()
# create an instance of CycleDetailsSummaryDataObject from a dict
cycle_details_summary_data_object_from_dict = CycleDetailsSummaryDataObject.from_dict(cycle_details_summary_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


