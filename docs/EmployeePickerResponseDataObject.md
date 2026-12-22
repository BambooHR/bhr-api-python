# EmployeePickerResponseDataObject

Data object for employee picker response in compensation planning

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**all_employees** | [**List[EmployeeDetailsDataObject]**](EmployeeDetailsDataObject.md) | All employees in the company | [optional] 
**cycle_employee_ids** | **List[str]** | Employee IDs in the current cycle | [optional] 
**is_full_admin** | **bool** | Whether the current user is a full comp planning admin (not just a cycle admin) | [optional] 

## Example

```python
from bamboohr_sdk.models.employee_picker_response_data_object import EmployeePickerResponseDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeePickerResponseDataObject from a JSON string
employee_picker_response_data_object_instance = EmployeePickerResponseDataObject.from_json(json)
# print the JSON string representation of the object
print(EmployeePickerResponseDataObject.to_json())

# convert the object into a dict
employee_picker_response_data_object_dict = employee_picker_response_data_object_instance.to_dict()
# create an instance of EmployeePickerResponseDataObject from a dict
employee_picker_response_data_object_from_dict = EmployeePickerResponseDataObject.from_dict(employee_picker_response_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


