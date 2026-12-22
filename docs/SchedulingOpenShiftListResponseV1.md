# SchedulingOpenShiftListResponseV1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[SchedulingSchedulingOpenShiftV1]**](SchedulingSchedulingOpenShiftV1.md) | Collection of open shifts | [optional] 
**meta** | [**SchedulingOpenShiftListResponseV1Meta**](SchedulingOpenShiftListResponseV1Meta.md) |  | [optional] 
**links** | [**SchedulingOpenShiftListResponseV1Links**](SchedulingOpenShiftListResponseV1Links.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.scheduling_open_shift_list_response_v1 import SchedulingOpenShiftListResponseV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingOpenShiftListResponseV1 from a JSON string
scheduling_open_shift_list_response_v1_instance = SchedulingOpenShiftListResponseV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingOpenShiftListResponseV1.to_json())

# convert the object into a dict
scheduling_open_shift_list_response_v1_dict = scheduling_open_shift_list_response_v1_instance.to_dict()
# create an instance of SchedulingOpenShiftListResponseV1 from a dict
scheduling_open_shift_list_response_v1_from_dict = SchedulingOpenShiftListResponseV1.from_dict(scheduling_open_shift_list_response_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


