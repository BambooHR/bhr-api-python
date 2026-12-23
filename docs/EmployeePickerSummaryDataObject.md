# EmployeePickerSummaryDataObject

Readiness and errors for the employee picker feature tab.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ready** | **bool** | Whether this feature is ready for use. | [optional] 
**tab_key** | **str** | Tab key for the feature (used for navigation). | [optional] 
**errors** | **List[str]** | Errors preventing readiness. Each string describes a missing or invalid requirement. | [optional] 

## Example

```python
from bamboohr_sdk.models.employee_picker_summary_data_object import EmployeePickerSummaryDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeePickerSummaryDataObject from a JSON string
employee_picker_summary_data_object_instance = EmployeePickerSummaryDataObject.from_json(json)
# print the JSON string representation of the object
print(EmployeePickerSummaryDataObject.to_json())

# convert the object into a dict
employee_picker_summary_data_object_dict = employee_picker_summary_data_object_instance.to_dict()
# create an instance of EmployeePickerSummaryDataObject from a dict
employee_picker_summary_data_object_from_dict = EmployeePickerSummaryDataObject.from_dict(employee_picker_summary_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


