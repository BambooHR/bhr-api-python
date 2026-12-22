# BilledStandardContractorIdsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_ids** | **List[int]** |  | [optional] 
**meta** | [**CursorPagedResponseMetadata**](CursorPagedResponseMetadata.md) |  | [optional] 
**links** | [**BilledStandardContractorIdsResponseLinks**](BilledStandardContractorIdsResponseLinks.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.billed_standard_contractor_ids_response import BilledStandardContractorIdsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of BilledStandardContractorIdsResponse from a JSON string
billed_standard_contractor_ids_response_instance = BilledStandardContractorIdsResponse.from_json(json)
# print the JSON string representation of the object
print(BilledStandardContractorIdsResponse.to_json())

# convert the object into a dict
billed_standard_contractor_ids_response_dict = billed_standard_contractor_ids_response_instance.to_dict()
# create an instance of BilledStandardContractorIdsResponse from a dict
billed_standard_contractor_ids_response_from_dict = BilledStandardContractorIdsResponse.from_dict(billed_standard_contractor_ids_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


