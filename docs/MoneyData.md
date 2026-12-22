# MoneyData

Money amount with currency code

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** | Amount | [optional] 
**currency_code** | **str** | Currency code | [optional] 

## Example

```python
from bamboohr_sdk.models.money_data import MoneyData

# TODO update the JSON string below
json = "{}"
# create an instance of MoneyData from a JSON string
money_data_instance = MoneyData.from_json(json)
# print the JSON string representation of the object
print(MoneyData.to_json())

# convert the object into a dict
money_data_dict = money_data_instance.to_dict()
# create an instance of MoneyData from a dict
money_data_from_dict = MoneyData.from_dict(money_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


