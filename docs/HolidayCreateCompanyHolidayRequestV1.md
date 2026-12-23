# HolidayCreateCompanyHolidayRequestV1

Payload to create a company holiday. May be fully-specified or reference a global catalog entry via globalHolidayUuid. name and startDate are required unless seeded by globalHolidayUuid.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**global_holiday_uuid** | **str** | UUID of a global catalog entry. When supplied, the server seeds name, startDate, endDate, and countryCodes from the catalog entry; partner-supplied values override the catalog defaults. | [optional] 
**name** | **str** | The name of the holiday. Required when globalHolidayUuid is not supplied. 1-255 characters. | [optional] 
**start_date** | **date** | The start date of the holiday. Required when globalHolidayUuid is not supplied. | [optional] 
**end_date** | **date** | The end date of the holiday. Null means a single-day holiday. Must be greater than or equal to startDate. | [optional] 
**is_public** | **bool** | Whether the holiday is visible to all employees on calendars, independent of audience. Defaults to true. | [optional] [default to True]
**country_codes** | **List[str]** | Country filter as ISO 3166-1 alpha-2 codes. An empty array means no country filter. When omitted on a catalog-referenced create, the catalog entry&#39;s country is used. | [optional] 
**audience** | [**HolidayCompanyHolidayAudienceV1**](HolidayCompanyHolidayAudienceV1.md) | Who the holiday applies to | 
**holiday_pay** | [**HolidayCompanyHolidayPayV1**](HolidayCompanyHolidayPayV1.md) | Pay treatment for the holiday. Null means no special pay handling. | [optional] 

## Example

```python
from bamboohr_sdk.models.holiday_create_company_holiday_request_v1 import HolidayCreateCompanyHolidayRequestV1

# TODO update the JSON string below
json = "{}"
# create an instance of HolidayCreateCompanyHolidayRequestV1 from a JSON string
holiday_create_company_holiday_request_v1_instance = HolidayCreateCompanyHolidayRequestV1.from_json(json)
# print the JSON string representation of the object
print(HolidayCreateCompanyHolidayRequestV1.to_json())

# convert the object into a dict
holiday_create_company_holiday_request_v1_dict = holiday_create_company_holiday_request_v1_instance.to_dict()
# create an instance of HolidayCreateCompanyHolidayRequestV1 from a dict
holiday_create_company_holiday_request_v1_from_dict = HolidayCreateCompanyHolidayRequestV1.from_dict(holiday_create_company_holiday_request_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


