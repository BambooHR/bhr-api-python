# GetEmployeesEmployeeBaseResponse

Base employee fields that are always included in the response.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **str** | The internal employee ID — the canonical, immutable identifier for this employee across all employee endpoints. Equivalent to &#x60;id&#x60; on &#x60;get-employee&#x60; and &#x60;eeid&#x60; on the &#x60;employee&#x60; dataset. Use this value (not &#x60;employeeNumber&#x60;) for employee ID inputs such as &#x60;{id}&#x60; path parameters or &#x60;filter[ids]&#x60;. | 
**first_name** | **str** | Employee&#39;s first name | [optional] 
**last_name** | **str** | Employee&#39;s last name | [optional] 
**preferred_name** | **str** | Employee&#39;s preferred name | [optional] 
**photo_url** | **str** | URL to employee&#39;s profile photo | [optional] 
**job_title_name** | **str** | Employee&#39;s current job title | [optional] 
**status** | **str** | Employee&#39;s current status (Active or Inactive). | [optional] 
**restricted_fields** | **List[str]** | Array of field names that are restricted due to permission checks | 

## Example

```python
from bamboohr_sdk.models.get_employees_employee_base_response import GetEmployeesEmployeeBaseResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetEmployeesEmployeeBaseResponse from a JSON string
get_employees_employee_base_response_instance = GetEmployeesEmployeeBaseResponse.from_json(json)
# print the JSON string representation of the object
print(GetEmployeesEmployeeBaseResponse.to_json())

# convert the object into a dict
get_employees_employee_base_response_dict = get_employees_employee_base_response_instance.to_dict()
# create an instance of GetEmployeesEmployeeBaseResponse from a dict
get_employees_employee_base_response_from_dict = GetEmployeesEmployeeBaseResponse.from_dict(get_employees_employee_base_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


