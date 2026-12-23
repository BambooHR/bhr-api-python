# TimeOffPolicyVersionV1

A version of an accruing time off policy that is effective from a given date, including the milestones that define its accrual behavior. Only accruing policies have versions.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The unique identifier for the policy version. | [optional] [readonly] 
**policy_id** | **int** | The id of the time off policy this version belongs to. | [optional] [readonly] 
**effective_date** | **date** | The date this version becomes effective, in ISO 8601 format (YYYY-MM-DD). Null when the version applies from the beginning of the policy. | [optional] 
**status** | **str** | The status of the policy version. | [optional] 
**rate_transitions** | **str** | When a rate change between milestones takes effect. | [optional] 
**first_accrual** | **str** | How the first accrual is handled when an employee starts partway through an accrual period. | [optional] 
**carry_over_ymd** | **str** | The calendar date each year when unused time carries over, in MM-DD format. Null when the version has no annual carryover date, which also covers the anniversary-based carryover the settings UI can configure but this contract cannot express. | [optional] 
**negative_balance_reset_on_carry_over** | **bool** | Whether negative balances are reset to zero at the carryover date. Derived from the milestones: the setting is stored as a zero minimum carryover on every milestone rather than as its own field, so a version with no milestones reports false. | [optional] [readonly] 
**milestones** | [**List[TimeOffPolicyMilestoneV1]**](TimeOffPolicyMilestoneV1.md) | The milestones that make up this policy version, ordered chronologically. | [optional] 
**created_at** | **datetime** | UTC timestamp when the policy version was created. Null for legacy versions migrated from the pre-versioning schema without a usable creation timestamp. | [optional] [readonly] 
**updated_at** | **datetime** | UTC timestamp when the policy version was last updated. Null when the version has never been updated. | [optional] [readonly] 

## Example

```python
from bamboohr_sdk.models.time_off_policy_version_v1 import TimeOffPolicyVersionV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffPolicyVersionV1 from a JSON string
time_off_policy_version_v1_instance = TimeOffPolicyVersionV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffPolicyVersionV1.to_json())

# convert the object into a dict
time_off_policy_version_v1_dict = time_off_policy_version_v1_instance.to_dict()
# create an instance of TimeOffPolicyVersionV1 from a dict
time_off_policy_version_v1_from_dict = TimeOffPolicyVersionV1.from_dict(time_off_policy_version_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


