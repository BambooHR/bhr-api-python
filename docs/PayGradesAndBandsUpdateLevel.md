# PayGradesAndBandsUpdateLevel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**level_id** | **int** | Draft level identifier to update. Omit or send null to create a new level. A published level id is mapped to its draft counterpart. A blank or null &#x60;levelName&#x60; combined with this id deletes the level. | [optional] 
**level_name** | **str** | Level name. A blank or null name with a &#x60;levelId&#x60; deletes the level; a blank or null name without a &#x60;levelId&#x60; is ignored. | [optional] 
**compensation_type** | **str** | Not applied by this endpoint. A newly created level derives its compensation type from the group&#39;s existing compensation type (or &#x60;Salary&#x60; when the group has none); existing levels keep their compensation type unchanged. | [optional] 
**min** | **float** | Pay band minimum. Accepted for round-tripping but not saved by this endpoint (see the endpoint description). | [optional] 
**mid** | **float** | Pay band midpoint. Accepted but not saved by this endpoint. | [optional] 
**max** | **float** | Pay band maximum. Accepted but not saved by this endpoint. | [optional] 
**percentage_range** | **float** | Pay band percentage range. Accepted but not saved by this endpoint. | [optional] 
**currency_code** | **str** | ISO 4217 currency code. Accepted but not saved by this endpoint. | [optional] 

## Example

```python
from bamboohr_sdk.models.pay_grades_and_bands_update_level import PayGradesAndBandsUpdateLevel

# TODO update the JSON string below
json = "{}"
# create an instance of PayGradesAndBandsUpdateLevel from a JSON string
pay_grades_and_bands_update_level_instance = PayGradesAndBandsUpdateLevel.from_json(json)
# print the JSON string representation of the object
print(PayGradesAndBandsUpdateLevel.to_json())

# convert the object into a dict
pay_grades_and_bands_update_level_dict = pay_grades_and_bands_update_level_instance.to_dict()
# create an instance of PayGradesAndBandsUpdateLevel from a dict
pay_grades_and_bands_update_level_from_dict = PayGradesAndBandsUpdateLevel.from_dict(pay_grades_and_bands_update_level_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


