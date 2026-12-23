# TimeOffCreateCategoryV1

Data contract for creating a time off category.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the time off category. Must be unique among the company&#39;s active categories. | 
**unit** | **str** | The unit of measurement for the time off category. | 
**color** | **str** | The color for the category, as a six character hex code without a leading \&quot;#\&quot;. Must be one of the supported category colors. Omit or send null to use the company color. | [optional] 
**icon** | **str** | The icon for the category. Omit to use the default icon. | [optional] 
**paid** | **bool** | Whether time off in this category is paid. | [optional] [default to True]
**include_in_payroll** | **bool** | Whether this category should be included in payroll. Only takes effect when the company has payroll with timecard auto sync enabled; otherwise the created category is not included in payroll. | [optional] [default to False]

## Example

```python
from bamboohr_sdk.models.time_off_create_category_v1 import TimeOffCreateCategoryV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffCreateCategoryV1 from a JSON string
time_off_create_category_v1_instance = TimeOffCreateCategoryV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffCreateCategoryV1.to_json())

# convert the object into a dict
time_off_create_category_v1_dict = time_off_create_category_v1_instance.to_dict()
# create an instance of TimeOffCreateCategoryV1 from a dict
time_off_create_category_v1_from_dict = TimeOffCreateCategoryV1.from_dict(time_off_create_category_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


