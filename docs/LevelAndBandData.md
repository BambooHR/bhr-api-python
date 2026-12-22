# LevelAndBandData

Employee level and band information

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**level** | **str** | Level name | [optional] 
**level_group** | **str** | Level group name | [optional] 
**current_pay_band_values** | [**PayBandValuesData**](PayBandValuesData.md) | Current pay band values | [optional] 
**converted_pay_band_values** | [**PayBandValuesData**](PayBandValuesData.md) | Converted pay band values | [optional] 

## Example

```python
from bamboohr_sdk.models.level_and_band_data import LevelAndBandData

# TODO update the JSON string below
json = "{}"
# create an instance of LevelAndBandData from a JSON string
level_and_band_data_instance = LevelAndBandData.from_json(json)
# print the JSON string representation of the object
print(LevelAndBandData.to_json())

# convert the object into a dict
level_and_band_data_dict = level_and_band_data_instance.to_dict()
# create an instance of LevelAndBandData from a dict
level_and_band_data_from_dict = LevelAndBandData.from_dict(level_and_band_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


