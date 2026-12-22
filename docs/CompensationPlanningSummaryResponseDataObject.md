# CompensationPlanningSummaryResponseDataObject

Root response object for compensation planning readiness summary. Contains readiness and details for each major feature tab.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cycle_details** | [**CycleDetailsSummaryDataObject**](CycleDetailsSummaryDataObject.md) | Details about the compensation cycle, including dates, currency, and employee count. | [optional] 
**details_and_currency** | [**DetailsAndCurrencySummaryDataObject**](DetailsAndCurrencySummaryDataObject.md) | Readiness and errors for the details and currency feature tab. | [optional] 
**employee_picker** | [**EmployeePickerSummaryDataObject**](EmployeePickerSummaryDataObject.md) | Readiness and errors for the employee picker feature tab. | [optional] 
**approval_flow** | [**ApprovalFlowSummaryDataObject**](ApprovalFlowSummaryDataObject.md) | Readiness and errors for the approval flow feature tab. | [optional] 
**budget** | [**BudgetSummaryDataObject**](BudgetSummaryDataObject.md) | Readiness and errors for the budget feature tab. | [optional] 
**communications** | [**CommunicationsSummaryDataObject**](CommunicationsSummaryDataObject.md) | Readiness and errors for the communications feature tab. | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_planning_summary_response_data_object import CompensationPlanningSummaryResponseDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationPlanningSummaryResponseDataObject from a JSON string
compensation_planning_summary_response_data_object_instance = CompensationPlanningSummaryResponseDataObject.from_json(json)
# print the JSON string representation of the object
print(CompensationPlanningSummaryResponseDataObject.to_json())

# convert the object into a dict
compensation_planning_summary_response_data_object_dict = compensation_planning_summary_response_data_object_instance.to_dict()
# create an instance of CompensationPlanningSummaryResponseDataObject from a dict
compensation_planning_summary_response_data_object_from_dict = CompensationPlanningSummaryResponseDataObject.from_dict(compensation_planning_summary_response_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


