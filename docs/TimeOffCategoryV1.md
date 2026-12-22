# TimeOffCategoryV1

A category of time off that can be used when requesting time off, such as vacation or sick leave

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The unique identifier for the time off category. | [optional] [readonly] 
**name** | **str** | The name of the time off category. | [optional] 
**unit** | **str** | The unit of measurement for the time off category, in either days or hours. | [optional] 
**color** | **str** | The color associated with the time off category. | [optional] 
**icon** | **str** | The icon representing the time off category. | [optional] 
**paid** | **bool** | Indicates if the time off category is paid. | [optional] 
**include_in_payroll** | **bool** | Indicates if the time off category should be included in payroll. | [optional] 
**enabled** | **bool** | Indicates if the time off category is currently in use. A disabled category is retained for historical records but cannot be selected on new time off requests. | [optional] 
**created_at** | **datetime** | UTC timestamp when the time off category was created. | [optional] [readonly] 
**updated_at** | **datetime** | UTC timestamp when the time off category was last updated. | [optional] [readonly] 
**deleted_at** | **datetime** | UTC timestamp when the time off category was deleted. | [optional] [readonly] 

## Example

```python
from bamboohr_sdk.models.time_off_category_v1 import TimeOffCategoryV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffCategoryV1 from a JSON string
time_off_category_v1_instance = TimeOffCategoryV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffCategoryV1.to_json())

# convert the object into a dict
time_off_category_v1_dict = time_off_category_v1_instance.to_dict()
# create an instance of TimeOffCategoryV1 from a dict
time_off_category_v1_from_dict = TimeOffCategoryV1.from_dict(time_off_category_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


