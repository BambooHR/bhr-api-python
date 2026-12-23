# ProjectPaginatedTasksResponseV1Links


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prev** | [**ProjectPaginatedTasksResponseV1LinksPrev**](ProjectPaginatedTasksResponseV1LinksPrev.md) |  | [optional] 
**next** | [**ProjectPaginatedTasksResponseV1LinksPrev**](ProjectPaginatedTasksResponseV1LinksPrev.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.project_paginated_tasks_response_v1_links import ProjectPaginatedTasksResponseV1Links

# TODO update the JSON string below
json = "{}"
# create an instance of ProjectPaginatedTasksResponseV1Links from a JSON string
project_paginated_tasks_response_v1_links_instance = ProjectPaginatedTasksResponseV1Links.from_json(json)
# print the JSON string representation of the object
print(ProjectPaginatedTasksResponseV1Links.to_json())

# convert the object into a dict
project_paginated_tasks_response_v1_links_dict = project_paginated_tasks_response_v1_links_instance.to_dict()
# create an instance of ProjectPaginatedTasksResponseV1Links from a dict
project_paginated_tasks_response_v1_links_from_dict = ProjectPaginatedTasksResponseV1Links.from_dict(project_paginated_tasks_response_v1_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


