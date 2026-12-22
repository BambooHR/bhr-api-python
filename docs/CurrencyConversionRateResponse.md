# CurrencyConversionRateResponse

A currency conversion rate as returned by compensation planning responses. rate is null when the rate could not be fetched.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The full name of the target currency. | [optional] 
**currency_code** | **str** | The code of the target currency (e.g. USD, EUR, JPY). | [optional] 
**rate** | **float** | The numeric conversion rate. Null when the rate could not be fetched. | [optional] 
**rate_failed** | **bool** | True when fetching the rate from the exchange-rate API failed. | [optional] 

## Example

```python
from bamboohr_sdk.models.currency_conversion_rate_response import CurrencyConversionRateResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CurrencyConversionRateResponse from a JSON string
currency_conversion_rate_response_instance = CurrencyConversionRateResponse.from_json(json)
# print the JSON string representation of the object
print(CurrencyConversionRateResponse.to_json())

# convert the object into a dict
currency_conversion_rate_response_dict = currency_conversion_rate_response_instance.to_dict()
# create an instance of CurrencyConversionRateResponse from a dict
currency_conversion_rate_response_from_dict = CurrencyConversionRateResponse.from_dict(currency_conversion_rate_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


