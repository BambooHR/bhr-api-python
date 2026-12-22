# CompensationBenchmarkJobLocationPairInternalJobPayBand


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**job_id** | **str** |  | [optional] 
**group** | **str** |  | [optional] 
**level** | **str** |  | [optional] 
**values** | [**CompensationBenchmarkJobLocationPairInternalJobPayBandValues**](CompensationBenchmarkJobLocationPairInternalJobPayBandValues.md) |  | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_benchmark_job_location_pair_internal_job_pay_band import CompensationBenchmarkJobLocationPairInternalJobPayBand

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationBenchmarkJobLocationPairInternalJobPayBand from a JSON string
compensation_benchmark_job_location_pair_internal_job_pay_band_instance = CompensationBenchmarkJobLocationPairInternalJobPayBand.from_json(json)
# print the JSON string representation of the object
print(CompensationBenchmarkJobLocationPairInternalJobPayBand.to_json())

# convert the object into a dict
compensation_benchmark_job_location_pair_internal_job_pay_band_dict = compensation_benchmark_job_location_pair_internal_job_pay_band_instance.to_dict()
# create an instance of CompensationBenchmarkJobLocationPairInternalJobPayBand from a dict
compensation_benchmark_job_location_pair_internal_job_pay_band_from_dict = CompensationBenchmarkJobLocationPairInternalJobPayBand.from_dict(compensation_benchmark_job_location_pair_internal_job_pay_band_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


