# ApproverDataObject

Information about an employee who approves compensation changes

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**level** | **int** | Approval level in the hierarchy | [optional] 
**employee_id** | **str** | ID of the approving employee | [optional] 
**is_org_chart_default** | **bool** | Whether this approver is the default from the org chart | [optional] 
**is_deleted** | **bool** | Whether the approver has been deleted from the system | [optional] 
**was_skipped** | **bool** | Whether this approval step was skipped (e.g., the approver was deleted during a Live cycle) | [optional] 

## Example

```python
from bamboohr_sdk.models.approver_data_object import ApproverDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of ApproverDataObject from a JSON string
approver_data_object_instance = ApproverDataObject.from_json(json)
# print the JSON string representation of the object
print(ApproverDataObject.to_json())

# convert the object into a dict
approver_data_object_dict = approver_data_object_instance.to_dict()
# create an instance of ApproverDataObject from a dict
approver_data_object_from_dict = ApproverDataObject.from_dict(approver_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


