# SchedulingTimezoneListResponseV1Links


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prev** | [**SchedulingTimezoneListResponseV1LinksPrev**](SchedulingTimezoneListResponseV1LinksPrev.md) |  | [optional] 
**next** | [**SchedulingTimezoneListResponseV1LinksNext**](SchedulingTimezoneListResponseV1LinksNext.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.scheduling_timezone_list_response_v1_links import SchedulingTimezoneListResponseV1Links

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingTimezoneListResponseV1Links from a JSON string
scheduling_timezone_list_response_v1_links_instance = SchedulingTimezoneListResponseV1Links.from_json(json)
# print the JSON string representation of the object
print(SchedulingTimezoneListResponseV1Links.to_json())

# convert the object into a dict
scheduling_timezone_list_response_v1_links_dict = scheduling_timezone_list_response_v1_links_instance.to_dict()
# create an instance of SchedulingTimezoneListResponseV1Links from a dict
scheduling_timezone_list_response_v1_links_from_dict = SchedulingTimezoneListResponseV1Links.from_dict(scheduling_timezone_list_response_v1_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


