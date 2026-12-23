# SchedulingEvaluateShiftClaimsV1

The shift claims to evaluate. Every problem that can be found from the request alone fails the whole request with no results: a malformed body, no items or too many, a duplicate or missing `ref`, an item with both forms or neither, a proposal missing `employeeId` or `shiftId`, an item missing `actions`, or an action the item's form does not support.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[SchedulingEvaluateShiftClaimsItemV1]**](SchedulingEvaluateShiftClaimsItemV1.md) | The items to evaluate. At most 100, the same cap as the page size of the open-shifts and shift-claims lists. | 

## Example

```python
from bamboohr_sdk.models.scheduling_evaluate_shift_claims_v1 import SchedulingEvaluateShiftClaimsV1

# TODO update the JSON string below
json = "{}"
# create an instance of SchedulingEvaluateShiftClaimsV1 from a JSON string
scheduling_evaluate_shift_claims_v1_instance = SchedulingEvaluateShiftClaimsV1.from_json(json)
# print the JSON string representation of the object
print(SchedulingEvaluateShiftClaimsV1.to_json())

# convert the object into a dict
scheduling_evaluate_shift_claims_v1_dict = scheduling_evaluate_shift_claims_v1_instance.to_dict()
# create an instance of SchedulingEvaluateShiftClaimsV1 from a dict
scheduling_evaluate_shift_claims_v1_from_dict = SchedulingEvaluateShiftClaimsV1.from_dict(scheduling_evaluate_shift_claims_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


