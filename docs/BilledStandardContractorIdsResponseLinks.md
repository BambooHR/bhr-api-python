# BilledStandardContractorIdsResponseLinks

Navigation links for API pagination

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_self** | [**BilledStandardContractorIdsResponseLinksSelf**](BilledStandardContractorIdsResponseLinksSelf.md) |  | [optional] 
**next** | [**BilledStandardContractorIdsResponseLinksSelf**](BilledStandardContractorIdsResponseLinksSelf.md) |  | [optional] 
**prev** | [**BilledStandardContractorIdsResponseLinksSelf**](BilledStandardContractorIdsResponseLinksSelf.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.billed_standard_contractor_ids_response_links import BilledStandardContractorIdsResponseLinks

# TODO update the JSON string below
json = "{}"
# create an instance of BilledStandardContractorIdsResponseLinks from a JSON string
billed_standard_contractor_ids_response_links_instance = BilledStandardContractorIdsResponseLinks.from_json(json)
# print the JSON string representation of the object
print(BilledStandardContractorIdsResponseLinks.to_json())

# convert the object into a dict
billed_standard_contractor_ids_response_links_dict = billed_standard_contractor_ids_response_links_instance.to_dict()
# create an instance of BilledStandardContractorIdsResponseLinks from a dict
billed_standard_contractor_ids_response_links_from_dict = BilledStandardContractorIdsResponseLinks.from_dict(billed_standard_contractor_ids_response_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


