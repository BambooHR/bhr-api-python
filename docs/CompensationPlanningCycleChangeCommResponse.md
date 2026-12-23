# CompensationPlanningCycleChangeCommResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**change_communication_message_text** | **str** | The letter body. The assembled section bodies when hasSections is true, otherwise the stored single message. | [optional] 
**change_communication_subject_text** | **str** | The letter subject template. | [optional] 
**cycle_status** | **str** | The cycle&#39;s status, such as DRAFT. | [optional] 
**variable_placeholders** | [**Dict[str, CompensationPlanningCycleChangeCommResponseVariablePlaceholdersValue]**](CompensationPlanningCycleChangeCommResponseVariablePlaceholdersValue.md) | The placeholder tokens a letter body may contain, keyed by token, each with a display name and an example value. | [optional] 
**has_sections** | **bool** | Whether this cycle&#39;s letter is assembled from sections. When true, the template PUT returns 409. Absent, along with sections, when the cycle does not exist or has been deleted: that response carries variablePlaceholders alone. | [optional] 
**sections** | [**List[CompensationPlanningCycleChangeCommResponseSectionsInner]**](CompensationPlanningCycleChangeCommResponseSectionsInner.md) | The cycle&#39;s stored sections in letter order. Read-only, and empty on a cycle still using the single message. | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_cycle_change_comm_response import CompensationPlanningCycleChangeCommResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningCycleChangeCommResponse from a JSON string
compensation_planning_cycle_change_comm_response_instance = CompensationPlanningCycleChangeCommResponse.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningCycleChangeCommResponse.to_json())

# convert the object into a dict
compensation_planning_cycle_change_comm_response_dict = compensation_planning_cycle_change_comm_response_instance.to_dict()
# create an instance of CompensationPlanningCycleChangeCommResponse from a dict
compensation_planning_cycle_change_comm_response_from_dict = CompensationPlanningCycleChangeCommResponse.from_dict(compensation_planning_cycle_change_comm_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


