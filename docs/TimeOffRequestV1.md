# TimeOffRequestV1

A request of time off to be taken by an employee.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The unique identifier for the time off request. | [optional] [readonly] 
**employee_id** | **int** | The id of the employee requesting time off. | [optional] 
**category_id** | **int** | The id of the time off category for the request. | [optional] 
**start_date** | **date** | The date the time off starts, in ISO 8601 format (YYYY-MM-DD). | [optional] 
**end_date** | **date** | The date the time off ends, in ISO 8601 format (YYYY-MM-DD). | [optional] 
**amount** | **float** | The amount of time off requested, measured in the unit defined by the time off category (e.g. 3.5 days if the unit is days, or 3.5 hours if the unit is hours). | [optional] 
**unit** | **str** | The unit of measurement for the time off request. | [optional] 
**status** | **str** | The status of the time off request. | [optional] 
**requested_at** | **datetime** | UTC timestamp when the time off request was requested. | [optional] [readonly] 
**daily_amounts** | [**List[TimeOffRequestDailyAmountV1]**](TimeOffRequestDailyAmountV1.md) | The amount of time off requested per day. | [optional] 
**employee_note** | **str** | The free-form note left by the employee who requested the time off. Null when never set. | [optional] 
**manager_note** | **str** | The manager&#39;s note left when the request was approved or denied. Null when never set. | [optional] 
**status_updated_at** | **datetime** | UTC timestamp when the status was last updated. Null when the status has never changed. | [optional] [readonly] 
**status_updated_by** | **int** | The id of the user who last updated the status. Null when the status has never changed. | [optional] [readonly] 
**links** | [**Dict[str, AvailableAction]**](AvailableAction.md) | The state transitions available to the caller for this request. Only present when the request was made with &#x60;returnActions&#x3D;true&#x60;. &#x60;self&#x60; is always present when the block is returned, and the absence of a transition is authoritative: calling it anyway returns 403 or 409. | [optional] [readonly] 

## Example

```python
from bamboohr_sdk.models.time_off_request_v1 import TimeOffRequestV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffRequestV1 from a JSON string
time_off_request_v1_instance = TimeOffRequestV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffRequestV1.to_json())

# convert the object into a dict
time_off_request_v1_dict = time_off_request_v1_instance.to_dict()
# create an instance of TimeOffRequestV1 from a dict
time_off_request_v1_from_dict = TimeOffRequestV1.from_dict(time_off_request_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


