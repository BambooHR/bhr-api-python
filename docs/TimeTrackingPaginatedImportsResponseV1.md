# TimeTrackingPaginatedImportsResponseV1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[TimeTrackingTimeTrackingImportV1]**](TimeTrackingTimeTrackingImportV1.md) | Collection of time tracking imports. | 
**meta** | [**TimeTrackingPaginatedImportsResponseV1Meta**](TimeTrackingPaginatedImportsResponseV1Meta.md) |  | 
**links** | [**TimeTrackingPaginatedImportsResponseV1Links**](TimeTrackingPaginatedImportsResponseV1Links.md) |  | 

## Example

```python
from bamboohr_sdk.models.time_tracking_paginated_imports_response_v1 import TimeTrackingPaginatedImportsResponseV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingPaginatedImportsResponseV1 from a JSON string
time_tracking_paginated_imports_response_v1_instance = TimeTrackingPaginatedImportsResponseV1.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingPaginatedImportsResponseV1.to_json())

# convert the object into a dict
time_tracking_paginated_imports_response_v1_dict = time_tracking_paginated_imports_response_v1_instance.to_dict()
# create an instance of TimeTrackingPaginatedImportsResponseV1 from a dict
time_tracking_paginated_imports_response_v1_from_dict = TimeTrackingPaginatedImportsResponseV1.from_dict(time_tracking_paginated_imports_response_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


