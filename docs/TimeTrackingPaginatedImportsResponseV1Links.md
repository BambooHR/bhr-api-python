# TimeTrackingPaginatedImportsResponseV1Links


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prev** | [**TimeTrackingPaginatedImportsResponseV1LinksPrev**](TimeTrackingPaginatedImportsResponseV1LinksPrev.md) |  | [optional] 
**next** | [**TimeTrackingPaginatedImportsResponseV1LinksNext**](TimeTrackingPaginatedImportsResponseV1LinksNext.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.time_tracking_paginated_imports_response_v1_links import TimeTrackingPaginatedImportsResponseV1Links

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingPaginatedImportsResponseV1Links from a JSON string
time_tracking_paginated_imports_response_v1_links_instance = TimeTrackingPaginatedImportsResponseV1Links.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingPaginatedImportsResponseV1Links.to_json())

# convert the object into a dict
time_tracking_paginated_imports_response_v1_links_dict = time_tracking_paginated_imports_response_v1_links_instance.to_dict()
# create an instance of TimeTrackingPaginatedImportsResponseV1Links from a dict
time_tracking_paginated_imports_response_v1_links_from_dict = TimeTrackingPaginatedImportsResponseV1Links.from_dict(time_tracking_paginated_imports_response_v1_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


