# CompensationBenchmarkOverview


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**values** | [**CompensationBenchmarkOverviewValues**](CompensationBenchmarkOverviewValues.md) |  | [optional] 
**source_id** | **str** |  | [optional] 
**source** | **str** | The benchmark&#39;s stored source: &#x60;Mercer&#x60;, &#x60;Comptryx&#x60; or &#x60;BambooHR&#x60; for a survey-sourced benchmark, otherwise the custom source name. &#x60;null&#x60; when no source is stored. | [optional] 
**source_color** | **str** |  | [optional] 
**is_mercer** | **bool** | Whether the benchmark draws a Mercer-styled chart band. Covers Mercer and Comptryx only -- read &#x60;source&#x60; for provenance. | [optional] 
**data_year** | **str** | The survey data year. Defaults to the current Mercer data year when missing on a Mercer or Comptryx benchmark; reported as stored for BambooHR. &#x60;null&#x60; for benchmarks that are not survey-sourced. | [optional] 
**created_ymdt** | **str** | When the benchmark was saved. Carried on the row for every source. | [optional] 
**updated_ymdt** | **str** | When the benchmark was last edited. Carried on the row for every source. | [optional] 
**source_date** | **str** | The effective date the admin recorded for the benchmark data, where one was given. | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_benchmark_overview import CompensationBenchmarkOverview

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationBenchmarkOverview from a JSON string
compensation_benchmark_overview_instance = CompensationBenchmarkOverview.from_json(json)
# print the JSON string representation of the object
print(CompensationBenchmarkOverview.to_json())

# convert the object into a dict
compensation_benchmark_overview_dict = compensation_benchmark_overview_instance.to_dict()
# create an instance of CompensationBenchmarkOverview from a dict
compensation_benchmark_overview_from_dict = CompensationBenchmarkOverview.from_dict(compensation_benchmark_overview_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


