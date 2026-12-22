# TimeOffCreatePolicyV1

Data contract for creating a time off policy. Accruing policies include an inlined initial version with milestones; unlimited and manual policies have no version.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the time off policy. Must be unique among the category&#39;s active policies. | 
**category_id** | **int** | The id of the time off category this policy belongs to. | 
**type** | **str** | The type of the time off policy. | 
**version** | [**TimeOffCreatePolicyVersionV1**](TimeOffCreatePolicyVersionV1.md) | The initial version of the policy, with its milestones inlined. Required for ACCRUING policies; must be omitted for UNLIMITED and MANUAL. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_create_policy_v1 import TimeOffCreatePolicyV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffCreatePolicyV1 from a JSON string
time_off_create_policy_v1_instance = TimeOffCreatePolicyV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffCreatePolicyV1.to_json())

# convert the object into a dict
time_off_create_policy_v1_dict = time_off_create_policy_v1_instance.to_dict()
# create an instance of TimeOffCreatePolicyV1 from a dict
time_off_create_policy_v1_from_dict = TimeOffCreatePolicyV1.from_dict(time_off_create_policy_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


