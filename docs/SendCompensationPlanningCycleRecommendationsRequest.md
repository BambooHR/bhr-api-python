# SendCompensationPlanningCycleRecommendationsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**template_id** | **str** | The ID of the template | 
**assignee_employee_id** | **str** | The ID of the assignee employee | 
**approval_stage** | **int** | The current approval stage | 

## Example

```python
from bamboohr_sdk.models.send_compensation_planning_cycle_recommendations_request import SendCompensationPlanningCycleRecommendationsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SendCompensationPlanningCycleRecommendationsRequest from a JSON string
send_compensation_planning_cycle_recommendations_request_instance = SendCompensationPlanningCycleRecommendationsRequest.from_json(json)
# print the JSON string representation of the object
print(SendCompensationPlanningCycleRecommendationsRequest.to_json())

# convert the object into a dict
send_compensation_planning_cycle_recommendations_request_dict = send_compensation_planning_cycle_recommendations_request_instance.to_dict()
# create an instance of SendCompensationPlanningCycleRecommendationsRequest from a dict
send_compensation_planning_cycle_recommendations_request_from_dict = SendCompensationPlanningCycleRecommendationsRequest.from_dict(send_compensation_planning_cycle_recommendations_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


