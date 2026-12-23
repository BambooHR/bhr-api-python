# HolidayCompanyHolidayListResponseV1Links

Pagination links.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prev** | [**HolidayCompanyHolidayListResponseV1LinksPrev**](HolidayCompanyHolidayListResponseV1LinksPrev.md) |  | [optional] 
**next** | [**HolidayCompanyHolidayListResponseV1LinksNext**](HolidayCompanyHolidayListResponseV1LinksNext.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.holiday_company_holiday_list_response_v1_links import HolidayCompanyHolidayListResponseV1Links

# TODO update the JSON string below
json = "{}"
# create an instance of HolidayCompanyHolidayListResponseV1Links from a JSON string
holiday_company_holiday_list_response_v1_links_instance = HolidayCompanyHolidayListResponseV1Links.from_json(json)
# print the JSON string representation of the object
print(HolidayCompanyHolidayListResponseV1Links.to_json())

# convert the object into a dict
holiday_company_holiday_list_response_v1_links_dict = holiday_company_holiday_list_response_v1_links_instance.to_dict()
# create an instance of HolidayCompanyHolidayListResponseV1Links from a dict
holiday_company_holiday_list_response_v1_links_from_dict = HolidayCompanyHolidayListResponseV1Links.from_dict(holiday_company_holiday_list_response_v1_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


