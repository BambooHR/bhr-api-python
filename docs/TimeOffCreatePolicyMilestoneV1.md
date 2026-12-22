# TimeOffCreatePolicyMilestoneV1

A milestone to include on the initial version of an accruing time off policy.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accrual_begins_interval** | **int** | How long after the accrual-begins reference point this milestone takes effect, measured in the unit given by accrualBeginsType. Must be 0 when accrualBeginsType is IMMEDIATELY. | 
**accrual_begins_type** | **str** | The unit used with accrualBeginsInterval to determine when this milestone begins. | 
**accrual_hours** | **float** | The amount of time accrued each interval, measured in the time off category unit. Required unless accruesPerHourWorked is true. Must be between 0 and 99999.9999. | [optional] 
**accrual_interval** | **str** | How often time is accrued for this milestone. | 
**maximum_hours** | **float** | The maximum balance an employee may hold under this milestone. Null when there is no cap. Must be between 0 and 99999.9999. | [optional] 
**maximum_carry_over** | **float** | The maximum balance that may carry over at the carryover date. Null when there is no carryover cap. Must be between 0 and 99999.9999. | [optional] 
**minimum_carry_over** | **float** | The minimum balance retained at the carryover date. Null when no minimum is configured. Overridden to 0 when the parent version has negativeBalanceResetOnCarryOver true. Must be between 0 and 99999.9999. | [optional] 
**accrues_per_hour_worked** | **bool** | Whether time accrues per hour worked rather than on a fixed schedule. | [optional] [default to False]
**preaccruing** | **bool** | Whether the accrual is granted at the start of the period (preaccruing) rather than at the end. | [optional] [default to False]

## Example

```python
from bamboohr_sdk.models.time_off_create_policy_milestone_v1 import TimeOffCreatePolicyMilestoneV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffCreatePolicyMilestoneV1 from a JSON string
time_off_create_policy_milestone_v1_instance = TimeOffCreatePolicyMilestoneV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffCreatePolicyMilestoneV1.to_json())

# convert the object into a dict
time_off_create_policy_milestone_v1_dict = time_off_create_policy_milestone_v1_instance.to_dict()
# create an instance of TimeOffCreatePolicyMilestoneV1 from a dict
time_off_create_policy_milestone_v1_from_dict = TimeOffCreatePolicyMilestoneV1.from_dict(time_off_create_policy_milestone_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


