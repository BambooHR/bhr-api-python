# DetailsAndCurrencyResponseDataObject

Response data for compensation planning cycle details and currency settings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | ID of the cycle | [optional] 
**cycle_name** | **str** | Name of the cycle | [optional] 
**cycle_currency** | **str** | Currency code for the cycle | [optional] 
**salary_included** | **bool** | Whether salary is included in this cycle | [optional] 
**bonus_included** | **bool** | Whether bonus is included in this cycle | [optional] 
**equity_included** | **bool** | Whether equity is included in this cycle | [optional] 
**cycle_window_start_ymd** | **str** | Start date of the cycle window | [optional] 
**cycle_window_end_ymd** | **str** | End date of the cycle window | [optional] 
**recommendations_due_ymd** | **str** | Date when recommendations are due | [optional] 
**approvals_due_ymd** | **str** | Date when approvals are due | [optional] 
**cycle_effective_date** | **str** | Effective date of the cycle | [optional] 
**cycle_currency_conversion_rates** | [**List[CurrencyConversionRateResponse]**](CurrencyConversionRateResponse.md) | Currency conversion rates. rate is null when the rate could not be fetched. | [optional] 
**cycle_status** | **str** | Status of the cycle | [optional] 
**needs_v1_migration** | **bool** | Whether the cycle needs migration from v1 | [optional] 
**paycheck_date_ymd** | **str** | Date of first paycheck with new compensation updates | [optional] 
**rates_locked** | **bool** | Whether the cycle currency conversion rates are locked against refreshing from the live exchange-rate API | [optional] 
**change_comms_sent** | **bool** | Whether any change communication has been emailed or saved to documents for this cycle. Always false when Compensation Planning V2 is off. | [optional] 
**date_warnings** | **List[str]** | Non-blocking date conflict warnings, such as effective date before cycle close. Empty when Compensation Planning V2 is off. | [optional] 

## Example

```python
from bamboohr_sdk.models.details_and_currency_response_data_object import DetailsAndCurrencyResponseDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of DetailsAndCurrencyResponseDataObject from a JSON string
details_and_currency_response_data_object_instance = DetailsAndCurrencyResponseDataObject.from_json(json)
# print the JSON string representation of the object
print(DetailsAndCurrencyResponseDataObject.to_json())

# convert the object into a dict
details_and_currency_response_data_object_dict = details_and_currency_response_data_object_instance.to_dict()
# create an instance of DetailsAndCurrencyResponseDataObject from a dict
details_and_currency_response_data_object_from_dict = DetailsAndCurrencyResponseDataObject.from_dict(details_and_currency_response_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


