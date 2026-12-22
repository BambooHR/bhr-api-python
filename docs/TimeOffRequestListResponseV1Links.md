# TimeOffRequestListResponseV1Links


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prev** | [**BilledStandardContractorIdsResponseLinksSelf**](BilledStandardContractorIdsResponseLinksSelf.md) |  | [optional] 
**next** | [**BilledStandardContractorIdsResponseLinksSelf**](BilledStandardContractorIdsResponseLinksSelf.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_request_list_response_v1_links import TimeOffRequestListResponseV1Links

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffRequestListResponseV1Links from a JSON string
time_off_request_list_response_v1_links_instance = TimeOffRequestListResponseV1Links.from_json(json)
# print the JSON string representation of the object
print(TimeOffRequestListResponseV1Links.to_json())

# convert the object into a dict
time_off_request_list_response_v1_links_dict = time_off_request_list_response_v1_links_instance.to_dict()
# create an instance of TimeOffRequestListResponseV1Links from a dict
time_off_request_list_response_v1_links_from_dict = TimeOffRequestListResponseV1Links.from_dict(time_off_request_list_response_v1_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


