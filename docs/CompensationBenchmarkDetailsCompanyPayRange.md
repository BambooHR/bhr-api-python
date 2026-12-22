# CompensationBenchmarkDetailsCompanyPayRange

Pay range aggregated from the current employees in this job and location.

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

## Example

```python
from bamboohr_sdk.models.compensation_benchmark_details_company_pay_range import CompensationBenchmarkDetailsCompanyPayRange

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationBenchmarkDetailsCompanyPayRange from a JSON string
compensation_benchmark_details_company_pay_range_instance = CompensationBenchmarkDetailsCompanyPayRange.from_json(json)
# print the JSON string representation of the object
print(CompensationBenchmarkDetailsCompanyPayRange.to_json())

# convert the object into a dict
compensation_benchmark_details_company_pay_range_dict = compensation_benchmark_details_company_pay_range_instance.to_dict()
# create an instance of CompensationBenchmarkDetailsCompanyPayRange from a dict
compensation_benchmark_details_company_pay_range_from_dict = CompensationBenchmarkDetailsCompanyPayRange.from_dict(compensation_benchmark_details_company_pay_range_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


