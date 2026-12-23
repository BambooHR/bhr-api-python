# TimeOffPolicyMilestoneV1

A milestone within an accruing time off policy version, defining how much time is accrued and when, along with any carryover and balance rules that apply once the milestone is reached.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The unique identifier for the milestone. | [optional] [readonly] 
**accrual_begins_interval** | **int** | How long after the accrual-begins reference point this milestone takes effect, measured in the unit given by accrualBeginsType. | [optional] 
**accrual_begins_type** | **str** | The unit used with accrualBeginsInterval to determine when this milestone begins. | [optional] 
**accrual_hours** | **float** | The amount of time accrued each interval, measured in the time off category unit. Null when the policy accrues per hour worked. | [optional] 
**accrual_interval** | **str** | How often time is accrued for this milestone. | [optional] 
**maximum_hours** | **float** | The maximum balance an employee may hold under this milestone. Null when there is no cap. | [optional] 
**maximum_carry_over** | **float** | The maximum balance that may carry over at the carryover date. Null when there is no carryover cap. | [optional] 
**minimum_carry_over** | **float** | The minimum balance retained at the carryover date. Null when no minimum is configured. | [optional] 
**accrues_per_hour_worked** | **bool** | Whether time accrues per hour worked rather than on a fixed schedule. | [optional] 
**preaccruing** | **bool** | Whether the accrual is granted at the start of the period (preaccruing) rather than at the end. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_off_policy_milestone_v1 import TimeOffPolicyMilestoneV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeOffPolicyMilestoneV1 from a JSON string
time_off_policy_milestone_v1_instance = TimeOffPolicyMilestoneV1.from_json(json)
# print the JSON string representation of the object
print(TimeOffPolicyMilestoneV1.to_json())

# convert the object into a dict
time_off_policy_milestone_v1_dict = time_off_policy_milestone_v1_instance.to_dict()
# create an instance of TimeOffPolicyMilestoneV1 from a dict
time_off_policy_milestone_v1_from_dict = TimeOffPolicyMilestoneV1.from_dict(time_off_policy_milestone_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


