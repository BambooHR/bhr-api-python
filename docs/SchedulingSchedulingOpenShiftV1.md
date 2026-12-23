# SchedulingSchedulingOpenShiftV1

A published shift with an open spot that the current employee could claim.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the shift. | 
**schedule_id** | **str** | The ID of the schedule the shift belongs to. | 
**name** | **str** | The name of the shift. | 
**color** | **str** | 6 character color hex code. | 
**start** | **datetime** | UTC timestamp of the start of the shift. | 
**end** | **datetime** | UTC timestamp of the end of the shift. | 
**timezone** | **str** | The timezone for the shift. | 
**claims_require_approval** | **bool** | Whether a claim needs manager approval. When false, a claim assigns the employee immediately. | 

## Example

```python
from bamboohr_sdk.models.scheduling_scheduling_open_shift_v1 import SchedulingSchedulingOpenShiftV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingSchedulingOpenShiftV1 from a JSON string
scheduling_scheduling_open_shift_v1_instance = SchedulingSchedulingOpenShiftV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingSchedulingOpenShiftV1.to_json())

# convert the object into a dict
scheduling_scheduling_open_shift_v1_dict = scheduling_scheduling_open_shift_v1_instance.to_dict()
# create an instance of SchedulingSchedulingOpenShiftV1 from a dict
scheduling_scheduling_open_shift_v1_from_dict = SchedulingSchedulingOpenShiftV1.from_dict(scheduling_scheduling_open_shift_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


