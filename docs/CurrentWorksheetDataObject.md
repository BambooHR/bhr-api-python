# CurrentWorksheetDataObject

Details about the current compensation planning worksheet including cycle information, currency data, and approval flows

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The type of worksheet (e.g., \&quot;recommendation\&quot;) | [optional] 
**cycle_id** | **str** | The ID of the compensation cycle | [optional] 
**cycle_name** | **str** | The name of the compensation cycle | [optional] 
**cycle_currency_code** | **str** | The currency code for the cycle (e.g., \&quot;USD\&quot;) | [optional] 
**cycle_status** | **str** | The status of the compensation cycle | [optional] 
**cycle_completed_date** | **str** | The completed date of the compensation cycle | [optional] 
**cycle_effective_date** | **str** | The effective date of the compensation cycle | [optional] 
**cycle_start_date** | **str** | The start date of the compensation cycle | [optional] 
**cycle_end_date** | **str** | The end date of the compensation cycle | [optional] 
**recommendations_due_date** | **str** | The due date for recommendations | [optional] 
**approvals_due_date** | **str** | The due date for approvals | [optional] 
**my_cycle_budget** | **float** | The budget allocated for the cycle | [optional] 
**guidelines** | [**BudgetGuidelinesDataObject**](BudgetGuidelinesDataObject.md) | Budget guidelines for the cycle | [optional] 
**salary_included** | **bool** | Whether salary is included in the compensation cycle | [optional] 
**bonus_included** | **bool** | Whether bonus is included in the compensation cycle | [optional] 
**equity_included** | **bool** | Whether equity is included in the compensation cycle | [optional] 
**currency_conversion_rates** | [**List[CurrencyConversionRateResponse]**](CurrencyConversionRateResponse.md) | List of currency conversion rates. rate is null when the rate could not be fetched. | [optional] 
**employee_details** | [**Dict[str, RecommenderApproverEmployeeDetailDataObject]**](RecommenderApproverEmployeeDetailDataObject.md) | Map of employee details indexed by employee ID | [optional] 
**approval_flows** | [**List[WorksheetApprovalFlowDataObject]**](WorksheetApprovalFlowDataObject.md) | List of approval flows for the worksheet | [optional] 

## Example

```python
from bamboohr_sdk.models.current_worksheet_data_object import CurrentWorksheetDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of CurrentWorksheetDataObject from a JSON string
current_worksheet_data_object_instance = CurrentWorksheetDataObject.from_json(json)
# print the JSON string representation of the object
print(CurrentWorksheetDataObject.to_json())

# convert the object into a dict
current_worksheet_data_object_dict = current_worksheet_data_object_instance.to_dict()
# create an instance of CurrentWorksheetDataObject from a dict
current_worksheet_data_object_from_dict = CurrentWorksheetDataObject.from_dict(current_worksheet_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


