# TimeOffUpdatePolicyV1

Data contract for partially updating a time off policy. All fields are optional, but at least one must be supplied. The version replaces the complete accrual schedule.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The policy name. Must be unique among active policies in the category. | [optional] 
**version** | [**TimeOffCreatePolicyVersionV1**](TimeOffCreatePolicyVersionV1.md) | The complete replacement accrual schedule. Only valid for ACCRUING policies. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_update_policy_v1 import TimeOffUpdatePolicyV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffUpdatePolicyV1 from a JSON string
time_off_update_policy_v1_instance = TimeOffUpdatePolicyV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffUpdatePolicyV1.to_json())

# convert the object into a dict
time_off_update_policy_v1_dict = time_off_update_policy_v1_instance.to_dict()
# create an instance of TimeOffUpdatePolicyV1 from a dict
time_off_update_policy_v1_from_dict = TimeOffUpdatePolicyV1.from_dict(time_off_update_policy_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


