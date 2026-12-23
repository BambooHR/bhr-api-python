# DataRequestAggregations

Aggregation configuration. Set `defaultAggregation` to apply one aggregation type to every requested field, or use `overridingAggregations` to target specific fields. Both may be combined.  Empty values (`\"\"` and null, and `0000-00-00` on date fields) are left out of the calculation: `avg` leaves them out of both the sum and the count rather than treating them as 0, `count_unique` does not count them as a distinct value, and `min` and `max` skip them. An aggregation left with no usable value returns null; `count_unique` returns 0.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**default_aggregation** | **str** | Aggregation type applied to all requested fields when set. Fields whose type does not support it are skipped. percentile and percent_of_sum need options, so they are available only in &#x60;overridingAggregations&#x60;. Pass null to skip the default. | [optional] 
**overriding_aggregations** | **List[Dict[str, object]]** | Per-field aggregation overrides. Each element is an object whose single key is the field name. Its value is either the aggregation type as a string, or an aggregation definition object with &#x60;aggregation&#x60; and the options that aggregation takes: - &#x60;percent_of_sum&#x60;: &#x60;denominatorField&#x60; (required), a numeric field to divide by. It does not need to be in &#x60;fields&#x60;. - &#x60;percentile&#x60;: &#x60;p&#x60; (required), a number from 0 to 100. - &#x60;list&#x60;: &#x60;separator&#x60; (1-10 characters, default &#x60;\&quot;, \&quot;&#x60;), &#x60;sort&#x60; (&#x60;asc&#x60;, &#x60;desc&#x60; or &#x60;none&#x60;, default &#x60;asc&#x60;) and &#x60;maxCount&#x60; (an integer of at least 1; extra values become a &#x60;\&quot; +N more\&quot;&#x60; suffix). - &#x60;percent_of_total&#x60;: &#x60;basis&#x60; (optional): &#x60;count&#x60; (default), &#x60;count_unique&#x60; or &#x60;sum&#x60; (int fields only).  Only these aggregations take options. An unknown or invalid option, an option on any other aggregation, an override with no aggregation, or an aggregation the field&#39;s type does not support returns a 400. Aggregations that take options echo them in the response as &#x60;options&#x60;. | [optional] 

## Example

```python
from bamboohr_sdk.models.data_request_aggregations import DataRequestAggregations

# TODO update the JSON string below
json = "{}"
# create an instance of DataRequestAggregations from a JSON string
data_request_aggregations_instance = DataRequestAggregations.from_json(json)
# print the JSON string representation of the object
print(DataRequestAggregations.to_json())

# convert the object into a dict
data_request_aggregations_dict = data_request_aggregations_instance.to_dict()
# create an instance of DataRequestAggregations from a dict
data_request_aggregations_from_dict = DataRequestAggregations.from_dict(data_request_aggregations_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


