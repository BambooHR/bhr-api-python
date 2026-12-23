# PayGradesAndBandsLevelsGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group_id** | **int** | Compensation level group identifier. Null for a not-yet-persisted group. | [optional] 
**group_name** | **str** | Group name. | [optional] 
**levels** | [**List[PayGradesAndBandsLevel]**](PayGradesAndBandsLevel.md) | Compensation levels in this group. | [optional] 
**errors** | **List[str]** | Validation errors for this group. | [optional] 
**warnings** | **List[str]** | Validation warnings for this group. | [optional] 

## Example

```python
from bamboohr_sdk.models.pay_grades_and_bands_levels_group import PayGradesAndBandsLevelsGroup

# TODO update the JSON string below
json = "{}"
# create an instance of PayGradesAndBandsLevelsGroup from a JSON string
pay_grades_and_bands_levels_group_instance = PayGradesAndBandsLevelsGroup.from_json(json)
# print the JSON string representation of the object
print(PayGradesAndBandsLevelsGroup.to_json())

# convert the object into a dict
pay_grades_and_bands_levels_group_dict = pay_grades_and_bands_levels_group_instance.to_dict()
# create an instance of PayGradesAndBandsLevelsGroup from a dict
pay_grades_and_bands_levels_group_from_dict = PayGradesAndBandsLevelsGroup.from_dict(pay_grades_and_bands_levels_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


