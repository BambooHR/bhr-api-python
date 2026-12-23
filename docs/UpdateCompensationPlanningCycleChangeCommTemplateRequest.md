# UpdateCompensationPlanningCycleChangeCommTemplateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message_text** | **str** | The email body template text | 
**subject_text** | **str** | The email subject template text | 

## Example

```python
from bamboohr_sdk.models.update_compensation_planning_cycle_change_comm_template_request import UpdateCompensationPlanningCycleChangeCommTemplateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateCompensationPlanningCycleChangeCommTemplateRequest from a JSON string
update_compensation_planning_cycle_change_comm_template_request_instance = UpdateCompensationPlanningCycleChangeCommTemplateRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateCompensationPlanningCycleChangeCommTemplateRequest.to_json())

# convert the object into a dict
update_compensation_planning_cycle_change_comm_template_request_dict = update_compensation_planning_cycle_change_comm_template_request_instance.to_dict()
# create an instance of UpdateCompensationPlanningCycleChangeCommTemplateRequest from a dict
update_compensation_planning_cycle_change_comm_template_request_from_dict = UpdateCompensationPlanningCycleChangeCommTemplateRequest.from_dict(update_compensation_planning_cycle_change_comm_template_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


