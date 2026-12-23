# TimeTrackingPaginatedImportsResponseV1Meta


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_items** | **int** |  | 
**page** | **int** |  | 
**page_size** | **int** |  | 
**total_pages** | **int** |  | 

## Example

```python
from bamboohr_sdk.models.time_tracking_paginated_imports_response_v1_meta import TimeTrackingPaginatedImportsResponseV1Meta

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingPaginatedImportsResponseV1Meta from a JSON string
time_tracking_paginated_imports_response_v1_meta_instance = TimeTrackingPaginatedImportsResponseV1Meta.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingPaginatedImportsResponseV1Meta.to_json())

# convert the object into a dict
time_tracking_paginated_imports_response_v1_meta_dict = time_tracking_paginated_imports_response_v1_meta_instance.to_dict()
# create an instance of TimeTrackingPaginatedImportsResponseV1Meta from a dict
time_tracking_paginated_imports_response_v1_meta_from_dict = TimeTrackingPaginatedImportsResponseV1Meta.from_dict(time_tracking_paginated_imports_response_v1_meta_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


