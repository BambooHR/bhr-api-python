# WorksheetEmployeeDataObject

Employee data for a compensation planning worksheet

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **str** | Employee ID | [optional] 
**employee_name** | **str** | Employee full name | [optional] 
**image** | **str** | Employee photo URL | [optional] 
**job_title** | **str** | Employee job title | [optional] 
**level_and_band** | [**LevelAndBandData**](LevelAndBandData.md) | Employee level and band information | [optional] 
**hire_date** | **str** | Employee hire date | [optional] 
**performance_scores** | [**PerformanceScoresData**](PerformanceScoresData.md) | Employee performance scores | [optional] 
**last_pay_change** | **str** | Date of last pay change | [optional] 
**current_pay** | [**MoneyData**](MoneyData.md) | Current pay information | [optional] 
**paid_per** | **str** | Paid per value | [optional] 
**pay_schedule** | **str** | Pay schedule frequency for PayPeriod employees (e.g., Weekly, Biweekly) | [optional] 
**converted_pay** | [**MoneyData**](MoneyData.md) | Converted pay information in the cycle currency | [optional] 
**compa_ratio** | **float** | Compa-ratio value | [optional] 
**range_penetration** | **float** | Range penetration value | [optional] 
**pay_serialized_as_unavailable** | **bool** | When true, currentPay and convertedPay serialize as __UNAVAILABLE__ for worksheet API consumers | [optional] 
**recommendations** | [**List[EmployeeRecommendationDataObject]**](EmployeeRecommendationDataObject.md) | List of compensation recommendations | [optional] 
**job_title_id** | **str** | Job title ID | [optional] 
**job_location** | **str** | Job location name | [optional] 
**job_location_id** | **str** | Job location ID | [optional] 
**job_division** | **str** | Job division name | [optional] 
**job_division_id** | **str** | Job division ID | [optional] 
**job_department** | **str** | Job department name | [optional] 
**job_department_id** | **str** | Job department ID | [optional] 
**is_deleted** | **bool** | True when the employee has no live HRIS row; omit profile links and hovercards | [optional] 
**custom_column_values** | **Dict[str, Optional[str]]** | Per-employee values for custom worksheet columns, keyed by column_key. Present only when compensation planning V2 is enabled — pre-V2 responses omit this field entirely so existing clients see no wire change. | [optional] 
**is_terminated** | **bool** | True when the employee&#39;s recommendations are read-only and not applied. On an open cycle this is the employee&#39;s current status; on a completed cycle it is true only when completion skipped the employee because they were terminated (see terminatedEmployeeSkippedAt), regardless of a later termination or rehire | [optional] 
**terminated_employee_skipped_at** | **datetime** | When cycle completion left out the employee&#39;s compensation changes because they were terminated (ISO 8601, UTC), for the audit log. This is not the termination date. Set only on a completed cycle; otherwise null. Those employees also report isTerminated as true. | [optional] 

## Example

```python
from bamboohr_sdk.models.worksheet_employee_data_object import WorksheetEmployeeDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of WorksheetEmployeeDataObject from a JSON string
worksheet_employee_data_object_instance = WorksheetEmployeeDataObject.from_json(json)
# print the JSON string representation of the object
print(WorksheetEmployeeDataObject.to_json())

# convert the object into a dict
worksheet_employee_data_object_dict = worksheet_employee_data_object_instance.to_dict()
# create an instance of WorksheetEmployeeDataObject from a dict
worksheet_employee_data_object_from_dict = WorksheetEmployeeDataObject.from_dict(worksheet_employee_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


