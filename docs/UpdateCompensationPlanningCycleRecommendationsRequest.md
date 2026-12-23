# UpdateCompensationPlanningCycleRecommendationsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **str** | The internal employee ID of the employee receiving the recommendation | 
**assignee_employee_id** | **str** | The internal employee ID of the employee making the recommendation | 
**approval_flow_id** | **int** | The ID of the approval flow | [optional] 
**approval_stage** | **int** | The approval stage | 
**rec_salary_increase** | [**UpdateCompensationPlanningCycleRecommendationsRequestRecSalaryIncrease**](UpdateCompensationPlanningCycleRecommendationsRequestRecSalaryIncrease.md) |  | [optional] 
**rec_bonus_increase** | [**UpdateCompensationPlanningCycleRecommendationsRequestRecSalaryIncrease**](UpdateCompensationPlanningCycleRecommendationsRequestRecSalaryIncrease.md) |  | [optional] 
**rec_equity_increase** | [**UpdateCompensationPlanningCycleRecommendationsRequestRecSalaryIncrease**](UpdateCompensationPlanningCycleRecommendationsRequestRecSalaryIncrease.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.update_compensation_planning_cycle_recommendations_request import UpdateCompensationPlanningCycleRecommendationsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateCompensationPlanningCycleRecommendationsRequest from a JSON string
update_compensation_planning_cycle_recommendations_request_instance = UpdateCompensationPlanningCycleRecommendationsRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateCompensationPlanningCycleRecommendationsRequest.to_json())

# convert the object into a dict
update_compensation_planning_cycle_recommendations_request_dict = update_compensation_planning_cycle_recommendations_request_instance.to_dict()
# create an instance of UpdateCompensationPlanningCycleRecommendationsRequest from a dict
update_compensation_planning_cycle_recommendations_request_from_dict = UpdateCompensationPlanningCycleRecommendationsRequest.from_dict(update_compensation_planning_cycle_recommendations_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


