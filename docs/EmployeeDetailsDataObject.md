# EmployeeDetailsDataObject

Data object for employee details in compensation planning

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **str** | Employee ID | [optional] 
**employee_name** | **str** | Employee full name | [optional] 
**first_name** | **str** | Employee first name | [optional] 
**photo_url** | **str** | URL for employee photo | [optional] 
**job_title** | **str** | Job title | [optional] 
**job_title_id** | **str** | Job title ID | [optional] 
**hire_date** | **str** | Hire date | [optional] 
**pay_rate** | **str** | Pay rate | [optional] 
**paid_per** | **str** | Paid per (e.g., hour, year) | [optional] 
**job_location_id** | **str** | Job location ID | [optional] 
**job_location** | **str** | Job location | [optional] 
**job_division_id** | **str** | Job division ID | [optional] 
**job_division** | **str** | Job division | [optional] 
**job_department_id** | **str** | Job department ID | [optional] 
**job_department** | **str** | Job department | [optional] 
**compensation_effective_date** | **str** | Compensation effective date | [optional] 
**employment_status** | **str** | Employment status | [optional] 
**employment_status_id** | **str** | Employment status ID | [optional] 
**team** | **str** | Team | [optional] 
**team_id** | **str** | Team ID | [optional] 
**pay_type** | **str** | Pay type | [optional] 
**pay_schedule** | **str** | Pay schedule frequency (e.g., Weekly, Biweekly) for payperiod employees | [optional] 
**is_employee_of_record** | **bool** | Employee of Record status | [optional] 
**is_deleted** | **bool** | True when there is no live employees row (e.g. deleted); worksheet clients should not link to profile or hovercards | [optional] 

## Example

```python
from bamboohr_sdk.models.employee_details_data_object import EmployeeDetailsDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeDetailsDataObject from a JSON string
employee_details_data_object_instance = EmployeeDetailsDataObject.from_json(json)
# print the JSON string representation of the object
print(EmployeeDetailsDataObject.to_json())

# convert the object into a dict
employee_details_data_object_dict = employee_details_data_object_instance.to_dict()
# create an instance of EmployeeDetailsDataObject from a dict
employee_details_data_object_from_dict = EmployeeDetailsDataObject.from_dict(employee_details_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


