# TimeOffConflictingCategoryV1

The time off category already holding a requested name. Only the fields needed to resolve the conflict are exposed, because the category may be one the caller cannot otherwise read.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The unique identifier of the category holding the name. | [optional] 
**name** | **str** | The name that is already in use. | [optional] 
**enabled** | **bool** | Whether the conflicting category is currently enabled. | [optional] 
**deleted** | **bool** | Whether the conflicting category has been deleted. Deleted categories keep their name, so they can still cause a conflict. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_conflicting_category_v1 import TimeOffConflictingCategoryV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffConflictingCategoryV1 from a JSON string
time_off_conflicting_category_v1_instance = TimeOffConflictingCategoryV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffConflictingCategoryV1.to_json())

# convert the object into a dict
time_off_conflicting_category_v1_dict = time_off_conflicting_category_v1_instance.to_dict()
# create an instance of TimeOffConflictingCategoryV1 from a dict
time_off_conflicting_category_v1_from_dict = TimeOffConflictingCategoryV1.from_dict(time_off_conflicting_category_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


