# HolidayCompanyHolidayPayV1

Pay treatment for a company holiday

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mode** | **str** | How holiday pay is calculated | [optional] 
**default_hours** | **str** | Catch-all hours applied to employment statuses without an override. Only populated in HOURS_BY_STATUS mode. | [optional] 
**hours_by_employment_status** | [**List[HolidayCompanyHolidayPayStatusHoursV1]**](HolidayCompanyHolidayPayStatusHoursV1.md) | Per-employment-status hour overrides. Only populated in HOURS_BY_STATUS mode. | [optional] 
**multiplier** | **str** | Pay rate multiplier. Only populated in MULTIPLIER mode. | [optional] 

## Example

```python
from bamboohr_sdk.models.holiday_company_holiday_pay_v1 import HolidayCompanyHolidayPayV1

# TODO update the JSON string below
json = "{}"
# create an instance of HolidayCompanyHolidayPayV1 from a JSON string
holiday_company_holiday_pay_v1_instance = HolidayCompanyHolidayPayV1.from_json(json)
# print the JSON string representation of the object
print(HolidayCompanyHolidayPayV1.to_json())

# convert the object into a dict
holiday_company_holiday_pay_v1_dict = holiday_company_holiday_pay_v1_instance.to_dict()
# create an instance of HolidayCompanyHolidayPayV1 from a dict
holiday_company_holiday_pay_v1_from_dict = HolidayCompanyHolidayPayV1.from_dict(holiday_company_holiday_pay_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


