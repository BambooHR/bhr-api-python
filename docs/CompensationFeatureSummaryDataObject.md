# CompensationFeatureSummaryDataObject

Abstract base for feature summary readiness objects. Contains readiness flag, tab key, and errors.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ready** | **bool** | Whether this feature is ready for use. | [optional] 
**tab_key** | **str** | Tab key for the feature (used for navigation). | [optional] 
**errors** | **List[str]** | Errors preventing readiness. Each string describes a missing or invalid requirement. | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_feature_summary_data_object import CompensationFeatureSummaryDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationFeatureSummaryDataObject from a JSON string
compensation_feature_summary_data_object_instance = CompensationFeatureSummaryDataObject.from_json(json)
# print the JSON string representation of the object
print(CompensationFeatureSummaryDataObject.to_json())

# convert the object into a dict
compensation_feature_summary_data_object_dict = compensation_feature_summary_data_object_instance.to_dict()
# create an instance of CompensationFeatureSummaryDataObject from a dict
compensation_feature_summary_data_object_from_dict = CompensationFeatureSummaryDataObject.from_dict(compensation_feature_summary_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


