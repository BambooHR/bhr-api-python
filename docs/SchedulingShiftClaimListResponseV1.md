# SchedulingShiftClaimListResponseV1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[SchedulingSchedulingShiftClaimV1]**](SchedulingSchedulingShiftClaimV1.md) | Collection of shift claims | [optional] 
**meta** | [**SchedulingShiftClaimListResponseV1Meta**](SchedulingShiftClaimListResponseV1Meta.md) |  | [optional] 
**links** | [**SchedulingOpenShiftListResponseV1Links**](SchedulingOpenShiftListResponseV1Links.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.scheduling_shift_claim_list_response_v1 import SchedulingShiftClaimListResponseV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingShiftClaimListResponseV1 from a JSON string
scheduling_shift_claim_list_response_v1_instance = SchedulingShiftClaimListResponseV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingShiftClaimListResponseV1.to_json())

# convert the object into a dict
scheduling_shift_claim_list_response_v1_dict = scheduling_shift_claim_list_response_v1_instance.to_dict()
# create an instance of SchedulingShiftClaimListResponseV1 from a dict
scheduling_shift_claim_list_response_v1_from_dict = SchedulingShiftClaimListResponseV1.from_dict(scheduling_shift_claim_list_response_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


