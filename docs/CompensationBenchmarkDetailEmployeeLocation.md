# CompensationBenchmarkDetailEmployeeLocation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**value** | **str** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from bamboohr_sdk.models.compensation_benchmark_detail_employee_location import CompensationBenchmarkDetailEmployeeLocation

# TODO update the JSON string below
json = "{}"
# create an instance of CompensationBenchmarkDetailEmployeeLocation from a JSON string
compensation_benchmark_detail_employee_location_instance = CompensationBenchmarkDetailEmployeeLocation.from_json(json)
# print the JSON string representation of the object
print(CompensationBenchmarkDetailEmployeeLocation.to_json())

# convert the object into a dict
compensation_benchmark_detail_employee_location_dict = compensation_benchmark_detail_employee_location_instance.to_dict()
# create an instance of CompensationBenchmarkDetailEmployeeLocation from a dict
compensation_benchmark_detail_employee_location_from_dict = CompensationBenchmarkDetailEmployeeLocation.from_dict(compensation_benchmark_detail_employee_location_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


