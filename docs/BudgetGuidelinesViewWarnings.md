# BudgetGuidelinesViewWarnings

Budget guidelines warning errors

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**soft_min** | **str** | Soft minimum warning message | [optional] 
**soft_max** | **str** | Soft maximum warning message | [optional] 

## Example

```python
from bamboohr_sdk.models.budget_guidelines_view_warnings import BudgetGuidelinesViewWarnings

# TODO update the JSON string below
json = "{}"
# create an instance of BudgetGuidelinesViewWarnings from a JSON string
budget_guidelines_view_warnings_instance = BudgetGuidelinesViewWarnings.from_json(json)
# print the JSON string representation of the object
print(BudgetGuidelinesViewWarnings.to_json())

# convert the object into a dict
budget_guidelines_view_warnings_dict = budget_guidelines_view_warnings_instance.to_dict()
# create an instance of BudgetGuidelinesViewWarnings from a dict
budget_guidelines_view_warnings_from_dict = BudgetGuidelinesViewWarnings.from_dict(budget_guidelines_view_warnings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


