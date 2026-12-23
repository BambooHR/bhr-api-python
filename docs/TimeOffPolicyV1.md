# TimeOffPolicyV1

A time off policy that determines how employees accrue or are granted a category of time off. Accruing policies expose their currently effective version, including milestones; unlimited and manual policies have no version.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The unique identifier for the time off policy. | [optional] [readonly] 
**name** | **str** | The name of the time off policy. | [optional] 
**category_id** | **int** | The id of the time off category this policy belongs to. | [optional] 
**type** | **str** | The type of the time off policy. | [optional] 
**current_version** | [**TimeOffPolicyVersionV1**](TimeOffPolicyVersionV1.md) | The currently effective version of the policy, with its milestones inlined. Null for UNLIMITED and MANUAL policies, and for accruing policies that have no active version currently in effect. | [optional] 
**assigned_employee_count** | **int** | The number of active employees currently assigned to this policy. | [optional] [readonly] 
**created_at** | **datetime** | UTC timestamp when the policy was created. | [optional] [readonly] 
**updated_at** | **datetime** | UTC timestamp when the policy was last updated. Null when the policy has never been updated. | [optional] [readonly] 
**deleted_at** | **datetime** | UTC timestamp when the policy was deleted. Always null because deleted policies are excluded from the API. | [optional] [readonly] 

## Example

```python
from bamboohr_sdk.models.time_off_policy_v1 import TimeOffPolicyV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffPolicyV1 from a JSON string
time_off_policy_v1_instance = TimeOffPolicyV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffPolicyV1.to_json())

# convert the object into a dict
time_off_policy_v1_dict = time_off_policy_v1_instance.to_dict()
# create an instance of TimeOffPolicyV1 from a dict
time_off_policy_v1_from_dict = TimeOffPolicyV1.from_dict(time_off_policy_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


