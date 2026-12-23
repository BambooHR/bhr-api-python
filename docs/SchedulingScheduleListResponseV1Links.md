# SchedulingScheduleListResponseV1Links


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prev** | [**SchedulingScheduleListResponseV1LinksPrev**](SchedulingScheduleListResponseV1LinksPrev.md) |  | [optional] 
**next** | [**SchedulingScheduleListResponseV1LinksNext**](SchedulingScheduleListResponseV1LinksNext.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.scheduling_schedule_list_response_v1_links import SchedulingScheduleListResponseV1Links

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingScheduleListResponseV1Links from a JSON string
scheduling_schedule_list_response_v1_links_instance = SchedulingScheduleListResponseV1Links.from_json(json)
# print the JSON string representation of the object
print(SchedulingScheduleListResponseV1Links.to_json())

# convert the object into a dict
scheduling_schedule_list_response_v1_links_dict = scheduling_schedule_list_response_v1_links_instance.to_dict()
# create an instance of SchedulingScheduleListResponseV1Links from a dict
scheduling_schedule_list_response_v1_links_from_dict = SchedulingScheduleListResponseV1Links.from_dict(scheduling_schedule_list_response_v1_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


