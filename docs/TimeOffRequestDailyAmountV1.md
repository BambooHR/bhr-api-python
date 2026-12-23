# TimeOffRequestDailyAmountV1

The amount of time off requested on a single day.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **date** | The date, in ISO 8601 format (YYYY-MM-DD). | [optional] 
**amount** | **float** | The amount of time off requested on this day, measured in the request unit. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_request_daily_amount_v1 import TimeOffRequestDailyAmountV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffRequestDailyAmountV1 from a JSON string
time_off_request_daily_amount_v1_instance = TimeOffRequestDailyAmountV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffRequestDailyAmountV1.to_json())

# convert the object into a dict
time_off_request_daily_amount_v1_dict = time_off_request_daily_amount_v1_instance.to_dict()
# create an instance of TimeOffRequestDailyAmountV1 from a dict
time_off_request_daily_amount_v1_from_dict = TimeOffRequestDailyAmountV1.from_dict(time_off_request_daily_amount_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


