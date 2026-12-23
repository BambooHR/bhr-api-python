# BudgetSummaryDataObject

Readiness and errors for the budget feature tab.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ready** | **bool** | Whether this feature is ready for use. | [optional] 
**tab_key** | **str** | Tab key for the feature (used for navigation). | [optional] 
**errors** | **List[str]** | Errors preventing readiness. Each string describes a missing or invalid requirement. | [optional] 

## Example

```python
from bamboohr_sdk.models.budget_summary_data_object import BudgetSummaryDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of BudgetSummaryDataObject from a JSON string
budget_summary_data_object_instance = BudgetSummaryDataObject.from_json(json)
# print the JSON string representation of the object
print(BudgetSummaryDataObject.to_json())

# convert the object into a dict
budget_summary_data_object_dict = budget_summary_data_object_instance.to_dict()
# create an instance of BudgetSummaryDataObject from a dict
budget_summary_data_object_from_dict = BudgetSummaryDataObject.from_dict(budget_summary_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


