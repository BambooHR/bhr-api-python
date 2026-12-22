# PayBandValuesData

Pay band values with min, mid, and max amounts

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**min** | **float** | Minimum pay band value | [optional] 
**mid** | **float** | Midpoint pay band value | [optional] 
**max** | **float** | Maximum pay band value | [optional] 
**currency_code** | **str** | Currency code | [optional] 

## Example

```python
from bamboohr_sdk.models.pay_band_values_data import PayBandValuesData

# TODO update the JSON string below
json = "{}"
# create an instance of PayBandValuesData from a JSON string
pay_band_values_data_instance = PayBandValuesData.from_json(json)
# print the JSON string representation of the object
print(PayBandValuesData.to_json())

# convert the object into a dict
pay_band_values_data_dict = pay_band_values_data_instance.to_dict()
# create an instance of PayBandValuesData from a dict
pay_band_values_data_from_dict = PayBandValuesData.from_dict(pay_band_values_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


