# TimeOffUpdateCategoryV1

Data contract for partially updating a time off category. All fields are optional, but at least one must be supplied; only fields present in the request body are updated.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the time off category. Must be unique among all of the company&#39;s categories, including disabled and deleted ones; a collision returns a 409 identifying the category that holds the name. | [optional] 
**unit** | **str** | The unit of measurement for the time off category. Changing this converts every existing balance, request, and history amount for the category, and requires &#x60;hoursPerDay&#x60;. | [optional] 
**color** | **str** | The color for the category, as a six character hex code without a leading \&quot;#\&quot;. Must be one of the supported category colors. Send null to use the company color. | [optional] 
**icon** | **str** | The icon for the category. | [optional] 
**paid** | **bool** | Whether time off in this category is paid. | [optional] 
**include_in_payroll** | **bool** | Whether this category should be included in payroll. Only takes effect when the company has payroll with timecard auto sync enabled. | [optional] 
**enabled** | **bool** | Whether the category is available for new time off requests. Setting this to false disables the category and also removes it from payroll. Disabling an already disabled category is a no-op. | [optional] 
**hours_per_day** | **float** | The number of hours in a work day, used to convert existing amounts when &#x60;unit&#x60; changes. Required when &#x60;unit&#x60; differs from the category&#39;s current unit, and ignored otherwise. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_update_category_v1 import TimeOffUpdateCategoryV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffUpdateCategoryV1 from a JSON string
time_off_update_category_v1_instance = TimeOffUpdateCategoryV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffUpdateCategoryV1.to_json())

# convert the object into a dict
time_off_update_category_v1_dict = time_off_update_category_v1_instance.to_dict()
# create an instance of TimeOffUpdateCategoryV1 from a dict
time_off_update_category_v1_from_dict = TimeOffUpdateCategoryV1.from_dict(time_off_update_category_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


