# CompensationBenchmarkDetailsInternalJobPayBand

Company-configured internal pay band for this job.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**median** | **float** |  | [optional] 
**min** | **float** |  | [optional] 
**max** | **float** |  | [optional] 
**currency_code** | **str** |  | [optional] 
**original_median** | **float** |  | [optional] 
**original_min** | **float** |  | [optional] 
**original_max** | **float** |  | [optional] 
**original_currency_code** | **str** |  | [optional] 
**description** | **str** |  | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_benchmark_details_internal_job_pay_band import CompensationBenchmarkDetailsInternalJobPayBand

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationBenchmarkDetailsInternalJobPayBand from a JSON string
compensation_benchmark_details_internal_job_pay_band_instance = CompensationBenchmarkDetailsInternalJobPayBand.from_json(json)
# print the JSON string representation of the object
print(CompensationBenchmarkDetailsInternalJobPayBand.to_json())

# convert the object into a dict
compensation_benchmark_details_internal_job_pay_band_dict = compensation_benchmark_details_internal_job_pay_band_instance.to_dict()
# create an instance of CompensationBenchmarkDetailsInternalJobPayBand from a dict
compensation_benchmark_details_internal_job_pay_band_from_dict = CompensationBenchmarkDetailsInternalJobPayBand.from_dict(compensation_benchmark_details_internal_job_pay_band_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


