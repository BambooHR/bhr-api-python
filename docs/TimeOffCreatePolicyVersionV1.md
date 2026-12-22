# TimeOffCreatePolicyVersionV1

The initial version of an accruing time off policy, including the milestones that define its accrual schedule. Required when creating an ACCRUING policy; forbidden for UNLIMITED and MANUAL.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**effective_date** | **date** | The date this version becomes effective, in ISO 8601 format (YYYY-MM-DD). | 
**rate_transitions** | **str** | When a rate change between milestones takes effect. | [optional] [default to 'IMMEDIATELY']
**first_accrual** | **str** | How the first accrual is handled when an employee starts partway through an accrual period. | [optional] [default to 'PRORATE']
**carry_over_ymd** | **str** | The calendar date each year when unused time carries over, in MM-DD format. Omit to use January 1. | [optional] 
**negative_balance_reset_on_carry_over** | **bool** | When true, negative balances are reset to zero at the carryover date. | [optional] [default to False]
**milestones** | [**List[TimeOffCreatePolicyMilestoneV1]**](TimeOffCreatePolicyMilestoneV1.md) | The milestones that make up this policy version. At least one is required. | 

## Example

```python
from bamboohr_sdk.models.time_off_create_policy_version_v1 import TimeOffCreatePolicyVersionV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffCreatePolicyVersionV1 from a JSON string
time_off_create_policy_version_v1_instance = TimeOffCreatePolicyVersionV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffCreatePolicyVersionV1.to_json())

# convert the object into a dict
time_off_create_policy_version_v1_dict = time_off_create_policy_version_v1_instance.to_dict()
# create an instance of TimeOffCreatePolicyVersionV1 from a dict
time_off_create_policy_version_v1_from_dict = TimeOffCreatePolicyVersionV1.from_dict(time_off_create_policy_version_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


