# SaveRecommendationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comp_planning_cycle_id** | **str** |  | [optional] 
**employee_id** | **str** |  | [optional] 
**rec_salary_increase** | **float** |  | [optional] 
**rec_salary_increase_type** | **str** |  | [optional] 
**rec_bonus_increase** | **float** |  | [optional] 
**rec_bonus_increase_type** | **str** |  | [optional] 
**rec_equity_increase** | **float** |  | [optional] 
**rec_equity_increase_type** | **str** |  | [optional] 
**assignee_employee_id** | **str** |  | [optional] 
**approval_stage** | **int** |  | [optional] 
**approval_flow_id** | **int** |  | [optional] 
**is_current** | **bool** |  | [optional] 
**next_approver_employee_id** | **str** |  | [optional] 

## Example

```python
from bamboohr_sdk.models.save_recommendation_response import SaveRecommendationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SaveRecommendationResponse from a JSON string
save_recommendation_response_instance = SaveRecommendationResponse.from_json(json)
# print the JSON string representation of the object
print(SaveRecommendationResponse.to_json())

# convert the object into a dict
save_recommendation_response_dict = save_recommendation_response_instance.to_dict()
# create an instance of SaveRecommendationResponse from a dict
save_recommendation_response_from_dict = SaveRecommendationResponse.from_dict(save_recommendation_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


