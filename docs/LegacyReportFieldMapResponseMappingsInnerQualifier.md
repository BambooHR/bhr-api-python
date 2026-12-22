# LegacyReportFieldMapResponseMappingsInnerQualifier

Filter required to scope the mapped field the way the legacy field was scoped. Null when no filter is needed, including the `completedTraining` entries — that legacy column was never scoped to a single training.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**field_name** | **str** | Field to filter on, in the same field-name vocabulary as &#x60;fieldName&#x60;. Which field this is depends on the legacy field&#39;s group — time off entries qualify on &#x60;timeOffCategory&#x60; or &#x60;timeOffPolicyName&#x60;, benefit entries on &#x60;benefitPlanName&#x60;, training entries on &#x60;trainingName&#x60;. | [optional] 
**operator** | **str** | Filter operator to apply. &#x60;includes&#x60; expects the value wrapped in an array; &#x60;equal&#x60; expects it as-is. This is not uniform across qualifier fields, so use the value given here rather than assuming one. In OData-style filter strings the equivalents are &#x60;in (&#39;value&#39;)&#x60; and &#x60;eq &#39;value&#39;&#x60;. | [optional] 
**value** | **str** | Value to filter that field to, taken from the legacy field&#39;s name and not validated against the values the qualifier field currently accepts. Always a plain string, including when &#x60;operator&#x60; is &#x60;includes&#x60; — wrap it in an array yourself for that operator. | [optional] 

## Example

```python
from bamboohr_sdk.models.legacy_report_field_map_response_mappings_inner_qualifier import LegacyReportFieldMapResponseMappingsInnerQualifier

# TODO update the JSON string below
json = "{}"
# create an instance of LegacyReportFieldMapResponseMappingsInnerQualifier from a JSON string
legacy_report_field_map_response_mappings_inner_qualifier_instance = LegacyReportFieldMapResponseMappingsInnerQualifier.from_json(json)
# print the JSON string representation of the object
print(LegacyReportFieldMapResponseMappingsInnerQualifier.to_json())

# convert the object into a dict
legacy_report_field_map_response_mappings_inner_qualifier_dict = legacy_report_field_map_response_mappings_inner_qualifier_instance.to_dict()
# create an instance of LegacyReportFieldMapResponseMappingsInnerQualifier from a dict
legacy_report_field_map_response_mappings_inner_qualifier_from_dict = LegacyReportFieldMapResponseMappingsInnerQualifier.from_dict(legacy_report_field_map_response_mappings_inner_qualifier_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


