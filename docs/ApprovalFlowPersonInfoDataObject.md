# ApprovalFlowPersonInfoDataObject

Employee information for compensation approval flow

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **str** | Unique identifier for the employee | [optional] 
**name** | **str** | Full name of the employee | [optional] 
**job_title_id** | **str** | ID of employee&#39;s job title | [optional] 
**photo_url** | **str** | URL to employee&#39;s profile photo | [optional] 
**department_id** | **str** | ID of employee&#39;s department | [optional] 
**manager_id** | **str** | ID of employee&#39;s manager | [optional] 
**location_id** | **str** | ID of employee&#39;s location | [optional] 
**division_id** | **str** | ID of employee&#39;s division | [optional] 
**is_terminated** | **bool** | Whether this cycle member&#39;s employment status is terminated. Only terminated people who already belong to the cycle are included. | [optional] 
**self_service** | **bool** | Whether this employee has self-service access | [optional] 

## Example

```python
from bamboohr_sdk.models.approval_flow_person_info_data_object import ApprovalFlowPersonInfoDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of ApprovalFlowPersonInfoDataObject from a JSON string
approval_flow_person_info_data_object_instance = ApprovalFlowPersonInfoDataObject.from_json(json)
# print the JSON string representation of the object
print(ApprovalFlowPersonInfoDataObject.to_json())

# convert the object into a dict
approval_flow_person_info_data_object_dict = approval_flow_person_info_data_object_instance.to_dict()
# create an instance of ApprovalFlowPersonInfoDataObject from a dict
approval_flow_person_info_data_object_from_dict = ApprovalFlowPersonInfoDataObject.from_dict(approval_flow_person_info_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


