# EmployeeRecommendationDataObject

Employee compensation recommendation data

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**is_current** | **bool** | Whether this is the current recommendation | [optional] 
**rec_salary_increase** | [**RecommendationIncreaseDataObject**](RecommendationIncreaseDataObject.md) | Salary increase recommendation | [optional] 
**rec_bonus_increase** | [**RecommendationIncreaseDataObject**](RecommendationIncreaseDataObject.md) | Bonus increase recommendation | [optional] 
**rec_equity_increase** | [**RecommendationIncreaseDataObject**](RecommendationIncreaseDataObject.md) | Equity increase recommendation | [optional] 
**approval_flow_template_id** | **str** | ID of the approval flow template | [optional] 
**approval_stage** | **int** | Current approval stage | [optional] 
**next_approver_employee_id** | **str** | ID of the next approver employee | [optional] 
**submitted_date_time** | **datetime** | Date and time when the recommendation was submitted | [optional] 
**recommending_employee_first_name_last_name** | **str** | Name of the employee who made the recommendation (for Preview As tracking) | [optional] 
**recommending_employee_photo_url** | **str** | Photo URL of the employee who made the recommendation (for Preview As tracking) | [optional] 
**submitting_employee_first_name_last_name** | **str** | Name of the employee who submitted the recommendation (for Preview As tracking) | [optional] 
**submitting_employee_photo_url** | **str** | Photo URL of the employee who submitted the recommendation (for Preview As tracking) | [optional] 
**custom_column_values** | **Dict[str, Optional[str]]** | Worksheet-sourced custom column values entered at this approval stage, keyed by columnKey | [optional] 

## Example

```python
from bamboohr_sdk.models.employee_recommendation_data_object import EmployeeRecommendationDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of EmployeeRecommendationDataObject from a JSON string
employee_recommendation_data_object_instance = EmployeeRecommendationDataObject.from_json(json)
# print the JSON string representation of the object
print(EmployeeRecommendationDataObject.to_json())

# convert the object into a dict
employee_recommendation_data_object_dict = employee_recommendation_data_object_instance.to_dict()
# create an instance of EmployeeRecommendationDataObject from a dict
employee_recommendation_data_object_from_dict = EmployeeRecommendationDataObject.from_dict(employee_recommendation_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


