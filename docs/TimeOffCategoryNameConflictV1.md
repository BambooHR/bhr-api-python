# TimeOffCategoryNameConflictV1

A problem response for a time off category name collision, extended with the category that holds the requested name.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Problem type URI identifying the error category | [optional] 
**title** | **str** | Short, human-readable summary of the problem type | [optional] 
**status** | **int** | HTTP status code for the error | [optional] 
**detail** | **str** | Detailed, human-readable explanation specific to this occurrence of the problem | [optional] 
**instance** | **str** | URI reference that identifies the specific occurrence of the problem | [optional] 
**code** | **str** | Application-specific error code | [optional] 
**fields** | **Dict[str, str]** |  | [optional] 
**conflicting_category** | [**TimeOffConflictingCategoryV1**](TimeOffConflictingCategoryV1.md) | The category already using the requested name, or null when the conflicting record could not be identified. Always present. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_category_name_conflict_v1 import TimeOffCategoryNameConflictV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffCategoryNameConflictV1 from a JSON string
time_off_category_name_conflict_v1_instance = TimeOffCategoryNameConflictV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffCategoryNameConflictV1.to_json())

# convert the object into a dict
time_off_category_name_conflict_v1_dict = time_off_category_name_conflict_v1_instance.to_dict()
# create an instance of TimeOffCategoryNameConflictV1 from a dict
time_off_category_name_conflict_v1_from_dict = TimeOffCategoryNameConflictV1.from_dict(time_off_category_name_conflict_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


