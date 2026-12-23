# TimeTrackingCreateTimeTrackingBreakPolicyV1

Data contract for creating a break policy

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name of the break policy | 
**description** | **str** | Optional description of the break policy | [optional] 
**all_employees_assigned** | **bool** | Whether all employees are assigned to this break policy | [optional] 
**breaks** | [**List[TimeTrackingCreateOrUpdateTimeTrackingBreakWithoutPolicyV1]**](TimeTrackingCreateOrUpdateTimeTrackingBreakWithoutPolicyV1.md) | Collection of time tracking breaks to create or update without a policy | [optional] 
**employee_ids** | **List[int]** | The employees that should be assigned to this policy | [optional] 
**attestation_required** | **bool** | Whether employees attest their breaks under this policy (Meal &amp; Rest Break Attestation). Requires at least one covered type and one attestable break. Defaults to false. Ignored on input when the TIME_MEAL_REST_ATTESTATION release toggle is off for the company. | [optional] 
**attestation_covered_types** | **List[str]** | The break types employees attest for under this policy, a subset of MEAL and REST. Ignored on input when the TIME_MEAL_REST_ATTESTATION release toggle is off for the company. | [optional] 

## Example

```python
from bamboohr_sdk.models.time_tracking_create_time_tracking_break_policy_v1 import TimeTrackingCreateTimeTrackingBreakPolicyV1

# TODO update the JSON string below
json = "{}"
# create an instance of TimeTrackingCreateTimeTrackingBreakPolicyV1 from a JSON string
time_tracking_create_time_tracking_break_policy_v1_instance = TimeTrackingCreateTimeTrackingBreakPolicyV1.from_json(json)
# print the JSON string representation of the object
print(TimeTrackingCreateTimeTrackingBreakPolicyV1.to_json())

# convert the object into a dict
time_tracking_create_time_tracking_break_policy_v1_dict = time_tracking_create_time_tracking_break_policy_v1_instance.to_dict()
# create an instance of TimeTrackingCreateTimeTrackingBreakPolicyV1 from a dict
time_tracking_create_time_tracking_break_policy_v1_from_dict = TimeTrackingCreateTimeTrackingBreakPolicyV1.from_dict(time_tracking_create_time_tracking_break_policy_v1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


