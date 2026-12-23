# CompensationPlanningCycleCreateResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**uuid** | **str** |  | [optional] 
**cycle_name** | **str** |  | [optional] 
**cycle_effective_date** | **str** |  | [optional] 
**cycle_status** | **str** |  | [optional] 
**cycle_budget** | **float** |  | [optional] 
**cycle_currency** | **str** |  | [optional] 
**salary_included** | **bool** |  | [optional] 
**bonus_included** | **bool** |  | [optional] 
**equity_included** | **bool** |  | [optional] 
**cycle_currency_conversion_rates** | [**List[CurrencyConversionRateResponse]**](CurrencyConversionRateResponse.md) | Currency conversion rates for the new cycle. rate is null when the rate could not be fetched. | [optional] 
**rates_locked** | **bool** |  | [optional] 
**cycle_window_start_ymd** | **date** |  | [optional] 
**cycle_window_end_ymd** | **date** |  | [optional] 
**recommendations_due_ymd** | **date** |  | [optional] 
**guidelines** | [**CompensationPlanningCycleCreateResponseGuidelines**](CompensationPlanningCycleCreateResponseGuidelines.md) |  | [optional] 
**approvals_due_ymd** | **date** |  | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_cycle_create_response import CompensationPlanningCycleCreateResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningCycleCreateResponse from a JSON string
compensation_planning_cycle_create_response_instance = CompensationPlanningCycleCreateResponse.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningCycleCreateResponse.to_json())

# convert the object into a dict
compensation_planning_cycle_create_response_dict = compensation_planning_cycle_create_response_instance.to_dict()
# create an instance of CompensationPlanningCycleCreateResponse from a dict
compensation_planning_cycle_create_response_from_dict = CompensationPlanningCycleCreateResponse.from_dict(compensation_planning_cycle_create_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


