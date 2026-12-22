# GetDataFromDatasetV2Request


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fields** | **List[str]** | Field names to return for each row. Names are dataset-specific; discover valid names via Get Fields from Dataset (v1.2) (&#x60;get-fields-from-dataset-v1_2&#x60;). The field-name vocabulary differs from the dedicated employee endpoints (e.g., the &#x60;employee&#x60; dataset uses &#x60;jobInformationReportsTo&#x60; / &#x60;jobInformationDepartment&#x60; / &#x60;employmentStatus&#x60; rather than List Employees&#39; &#x60;reportsTo&#x60; / &#x60;department&#x60; / &#x60;status&#x60;). | 
**filter** | **str** | OData-style filter expression. Comparison operators: &#x60;eq&#x60;, &#x60;ne&#x60;, &#x60;lt&#x60;, &#x60;le&#x60;, &#x60;gt&#x60;, &#x60;ge&#x60;. List-membership operator: &#x60;in (...)&#x60; (the parser does not support &#x60;not in&#x60;; use &#x60;ne&#x60; for the inverse). Logical operators: &#x60;and&#x60;, &#x60;or&#x60;. A single filter expression may use &#x60;and&#x60; or &#x60;or&#x60;, but not both; mixed logical expressions return &#x60;422&#x60; with code &#x60;INVALID_FILTER&#x60;. Operator support varies by field type. &#x60;eq&#x60; / &#x60;ne&#x60; work on text, numeric, date, and options-type (single-select enum) fields. Ordering operators (&#x60;lt&#x60;, &#x60;le&#x60;, &#x60;gt&#x60;, &#x60;ge&#x60;) work on numeric and date fields. &#x60;in (...)&#x60; is the natural fit on options-type fields like &#x60;status&#x60;, &#x60;employmentStatus&#x60;, and &#x60;jobInformationDepartment&#x60;, and is also accepted on text, numeric, and date fields when the list has a single value (equivalent to &#x60;eq&#x60;). Multi-value &#x60;in&#x60; on non-options fields returns &#x60;422&#x60;. On date fields, the ordering operators also accept a relative-date ISO 8601 duration literal with a single date component, e.g. &#x60;hireDate ge duration&#39;P30D&#39;&#x60; — resolved against today (&#x60;lt&#x60; / &#x60;le&#x60;: today minus the duration; &#x60;gt&#x60; / &#x60;ge&#x60;: today plus the duration). A negative duration reverses the direction: &#x60;hireDate ge duration&#39;-P30D&#39;&#x60; matches dates from 30 days ago onward, including future dates. Combined components (&#x60;P1Y6M&#x60;), time components (&#x60;PT12H&#x60;), and duration literals with &#x60;eq&#x60; / &#x60;ne&#x60; / &#x60;in&#x60; return &#x60;422&#x60;. To check a field&#39;s type, see the &#x60;type&#x60; value returned by Get Fields from Dataset (v1.2). String literals are wrapped in single quotes. Filter fields do not need to appear in &#x60;fields&#x60;. | [optional] 
**order_by** | **str** | Comma-separated sort rules; each rule is a field name followed by &#x60;asc&#x60; or &#x60;desc&#x60;. Every field referenced in &#x60;orderBy&#x60; must also appear in &#x60;fields&#x60; — otherwise the request is rejected with &#x60;400&#x60; and code &#x60;UE-1001&#x60;. Omit to leave row order unspecified. | [optional] 
**page** | **int** | Page number to retrieve (1-indexed). Defaults to 1. | [optional] [default to 1]
**page_size** | **int** | Number of records per page. Defaults to 100. Maximum is 1000. | [optional] [default to 100]

## Example

```python
from bamboohr_sdk.models.get_data_from_dataset_v2_request import GetDataFromDatasetV2Request

# TODO update the JSON string below
json = "{}"
# create an instance of GetDataFromDatasetV2Request from a JSON string
get_data_from_dataset_v2_request_instance = GetDataFromDatasetV2Request.from_json(json)
# print the JSON string representation of the object
print(GetDataFromDatasetV2Request.to_json())

# convert the object into a dict
get_data_from_dataset_v2_request_dict = get_data_from_dataset_v2_request_instance.to_dict()
# create an instance of GetDataFromDatasetV2Request from a dict
get_data_from_dataset_v2_request_from_dict = GetDataFromDatasetV2Request.from_dict(get_data_from_dataset_v2_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


