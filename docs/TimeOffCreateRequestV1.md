# TimeOffCreateRequestV1

Data contract for creating a time off request on behalf of an employee. Exactly one of 'amount' or 'dailyAmounts' must be supplied.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **int** | The id of the employee the time off is requested for. | 
**category_id** | **int** | The id of the time off category for the request. | 
**start_date** | **date** | The date the time off starts, in ISO 8601 format (YYYY-MM-DD). | 
**end_date** | **date** | The date the time off ends (inclusive), in ISO 8601 format (YYYY-MM-DD). | 
**employee_note** | **str** | An optional note from the requester. Maximum 1024 characters. | [optional] 
**amount** | **float** | The total amount of time off requested for the whole range, in the category&#39;s unit, with at most 2 decimal places. It is split evenly across the days from startDate to endDate (inclusive) that have default hours for the employee, the same days the request form prefills. Holidays and days with no default hours (usually weekends) get no amount; if no day in the range has default hours, the request is rejected. When the amount does not divide evenly, the remainder is added 0.01 at a time to the last days, so the per-day amounts sum to amount (for example, 10 over 3 days is 3.33, 3.33, 3.34). Supply dailyAmounts instead to set each day&#39;s amount. Supply exactly one of &#39;amount&#39; or &#39;dailyAmounts&#39;. | [optional] 
**daily_amounts** | [**List[TimeOffRequestDailyAmountV1]**](TimeOffRequestDailyAmountV1.md) | The per-day amounts of time off requested, each within the request date range. Supply exactly one of &#39;amount&#39; or &#39;dailyAmounts&#39;. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_create_request_v1 import TimeOffCreateRequestV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffCreateRequestV1 from a JSON string
time_off_create_request_v1_instance = TimeOffCreateRequestV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffCreateRequestV1.to_json())

# convert the object into a dict
time_off_create_request_v1_dict = time_off_create_request_v1_instance.to_dict()
# create an instance of TimeOffCreateRequestV1 from a dict
time_off_create_request_v1_from_dict = TimeOffCreateRequestV1.from_dict(time_off_create_request_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


