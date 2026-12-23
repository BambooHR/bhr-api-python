# RecommenderApproverEmployeeDetailDataObject

Basic employee details for compensation planning

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **str** | The employee ID | [optional] 
**name** | **str** | The employee name | [optional] 
**first_name** | **str** | The employee first name | [optional] 
**photo_url** | **str** | The URL to the employee photo | [optional] 
**is_deleted** | **bool** | True when there is no live employees row (e.g. deleted) | [optional] 

## Example

```python
from bamboohr_sdk.models.recommender_approver_employee_detail_data_object import RecommenderApproverEmployeeDetailDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of RecommenderApproverEmployeeDetailDataObject from a JSON string
recommender_approver_employee_detail_data_object_instance = RecommenderApproverEmployeeDetailDataObject.from_json(json)
# print the JSON string representation of the object
print(RecommenderApproverEmployeeDetailDataObject.to_json())

# convert the object into a dict
recommender_approver_employee_detail_data_object_dict = recommender_approver_employee_detail_data_object_instance.to_dict()
# create an instance of RecommenderApproverEmployeeDetailDataObject from a dict
recommender_approver_employee_detail_data_object_from_dict = RecommenderApproverEmployeeDetailDataObject.from_dict(recommender_approver_employee_detail_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


