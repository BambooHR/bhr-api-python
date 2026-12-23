# BudgetGuidelinesDataObject

Budget guidelines min and max values

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**soft_min** | **float** | Soft guideline minimum percentage value | [optional] 
**soft_max** | **float** | Soft guideline maximum percentage value | [optional] 
**use_guidelines** | **bool** | Whether soft guidelines are enabled for this cycle | [optional] 
**require_comments** | **bool** | Whether a comment is required when a recommendation falls outside the guidelines | [optional] 

## Example

```python
from bamboohr_sdk.models.budget_guidelines_data_object import BudgetGuidelinesDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of BudgetGuidelinesDataObject from a JSON string
budget_guidelines_data_object_instance = BudgetGuidelinesDataObject.from_json(json)
# print the JSON string representation of the object
print(BudgetGuidelinesDataObject.to_json())

# convert the object into a dict
budget_guidelines_data_object_dict = budget_guidelines_data_object_instance.to_dict()
# create an instance of BudgetGuidelinesDataObject from a dict
budget_guidelines_data_object_from_dict = BudgetGuidelinesDataObject.from_dict(budget_guidelines_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


