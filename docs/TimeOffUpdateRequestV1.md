# TimeOffUpdateRequestV1

Data contract for partially updating a time off request. All fields are optional; only fields present in the request body are updated. Supplying `employeeNote` as null clears it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**category_id** | **int** | The id of the time off category for the request. | [optional] 
**start_date** | **date** | The date the time off starts, in ISO 8601 format (YYYY-MM-DD). | [optional] 
**end_date** | **date** | The date the time off ends (inclusive), in ISO 8601 format (YYYY-MM-DD). | [optional] 
**employee_note** | **str** | A note from the requester. Pass null to clear it. Maximum 1024 characters. | [optional] 
**daily_amounts** | [**List[TimeOffRequestDailyAmountV1]**](TimeOffRequestDailyAmountV1.md) | The per-day amounts of time off requested, each within the request date range. Replaces the existing breakdown entirely, and restates the total amount with it. Required whenever &#x60;startDate&#x60; or &#x60;endDate&#x60; changes. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_update_request_v1 import TimeOffUpdateRequestV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffUpdateRequestV1 from a JSON string
time_off_update_request_v1_instance = TimeOffUpdateRequestV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffUpdateRequestV1.to_json())

# convert the object into a dict
time_off_update_request_v1_dict = time_off_update_request_v1_instance.to_dict()
# create an instance of TimeOffUpdateRequestV1 from a dict
time_off_update_request_v1_from_dict = TimeOffUpdateRequestV1.from_dict(time_off_update_request_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


