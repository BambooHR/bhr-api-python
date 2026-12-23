# CompensationBenchmarkDetailsMercerBenchmarkDetails

Populated when a Mercer benchmark is linked to this job/location.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**source** | **str** |  | [optional] 
**job_code** | **str** |  | [optional] 
**job_title** | **str** |  | [optional] 
**job_location** | **str** |  | [optional] 
**external_country** | **str** | Country the benchmark was saved for; jobLocation holds the secondary location when one was chosen. | [optional] 
**job_level** | **str** |  | [optional] 
**job_description** | **str** |  | [optional] 
**formatted_job_description** | **List[str]** |  | [optional] 
**companies_surveyed** | **int** |  | [optional] 
**employees_surveyed** | **int** |  | [optional] 
**last_reviewed** | **str** |  | [optional] 
**values** | [**CompensationBenchmarkDetailsMercerBenchmarkDetailsValues**](CompensationBenchmarkDetailsMercerBenchmarkDetailsValues.md) |  | [optional] 
**created_ymdt** | **str** |  | [optional] 
**updated_ymdt** | **str** |  | [optional] 
**data_year** | **str** |  | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_benchmark_details_mercer_benchmark_details import CompensationBenchmarkDetailsMercerBenchmarkDetails

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationBenchmarkDetailsMercerBenchmarkDetails from a JSON string
compensation_benchmark_details_mercer_benchmark_details_instance = CompensationBenchmarkDetailsMercerBenchmarkDetails.from_json(json)
# print the JSON string representation of the object
print(CompensationBenchmarkDetailsMercerBenchmarkDetails.to_json())

# convert the object into a dict
compensation_benchmark_details_mercer_benchmark_details_dict = compensation_benchmark_details_mercer_benchmark_details_instance.to_dict()
# create an instance of CompensationBenchmarkDetailsMercerBenchmarkDetails from a dict
compensation_benchmark_details_mercer_benchmark_details_from_dict = CompensationBenchmarkDetailsMercerBenchmarkDetails.from_dict(compensation_benchmark_details_mercer_benchmark_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


