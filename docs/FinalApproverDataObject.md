# FinalApproverDataObject

The final approver for a compensation change

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**employee_id** | **str** | ID of the approving employee | [optional] 
**level** | **int** | Level of the approving employee. jsonSerialize writes the ApprovalStages integer, 999 for the final approver. | [optional] 
**is_deleted** | **bool** | Whether the final approver has been deleted from the system | [optional] 
**was_skipped** | **bool** | Whether this approval step was skipped (e.g., the final approver was deleted during a Live cycle) | [optional] 

## Example

```python
from bamboohr_sdk.models.final_approver_data_object import FinalApproverDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of FinalApproverDataObject from a JSON string
final_approver_data_object_instance = FinalApproverDataObject.from_json(json)
# print the JSON string representation of the object
print(FinalApproverDataObject.to_json())

# convert the object into a dict
final_approver_data_object_dict = final_approver_data_object_instance.to_dict()
# create an instance of FinalApproverDataObject from a dict
final_approver_data_object_from_dict = FinalApproverDataObject.from_dict(final_approver_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


