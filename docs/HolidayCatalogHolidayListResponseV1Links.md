# HolidayCatalogHolidayListResponseV1Links

Pagination navigation links

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**next** | [**HolidayCatalogHolidayListResponseV1LinksNext**](HolidayCatalogHolidayListResponseV1LinksNext.md) |  | [optional] 
**prev** | [**HolidayCatalogHolidayListResponseV1LinksPrev**](HolidayCatalogHolidayListResponseV1LinksPrev.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.holiday_catalog_holiday_list_response_v1_links import HolidayCatalogHolidayListResponseV1Links

# TODO update the JSON string below
json = "{}"
# create an instance of HolidayCatalogHolidayListResponseV1Links from a JSON string
holiday_catalog_holiday_list_response_v1_links_instance = HolidayCatalogHolidayListResponseV1Links.from_json(json)
# print the JSON string representation of the object
print(HolidayCatalogHolidayListResponseV1Links.to_json())

# convert the object into a dict
holiday_catalog_holiday_list_response_v1_links_dict = holiday_catalog_holiday_list_response_v1_links_instance.to_dict()
# create an instance of HolidayCatalogHolidayListResponseV1Links from a dict
holiday_catalog_holiday_list_response_v1_links_from_dict = HolidayCatalogHolidayListResponseV1Links.from_dict(holiday_catalog_holiday_list_response_v1_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


