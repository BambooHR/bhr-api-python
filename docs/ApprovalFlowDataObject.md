# ApprovalFlowDataObject

Data object containing the approval flow information including recommender and approvers

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**recommender** | [**RecommenderDataObject**](RecommenderDataObject.md) | The employee who recommends the compensation changes (employeeId can be null if finalApprover is set) | [optional] 
**approvers** | [**Dict[str, ApproverDataObject]**](ApproverDataObject.md) | Approvers keyed by approval level. jsonSerialize writes {\&quot;1\&quot;: approver, \&quot;2\&quot;: approver}, not a list. An empty collection encodes as []. | [optional] 
**is_default** | **bool** | Whether this is the default approval flow | [optional] 
**final_approver** | [**FinalApproverDataObject**](FinalApproverDataObject.md) | Optional final approver for the approval flow | [optional] 
**is_org_default_flow** | **bool** | Whether this flow is the organization chart default | [optional] 

## Example

```python
from bamboohr_sdk.models.approval_flow_data_object import ApprovalFlowDataObject

# TODO update the JSON string below
json = "{}"
# create an instance of ApprovalFlowDataObject from a JSON string
approval_flow_data_object_instance = ApprovalFlowDataObject.from_json(json)
# print the JSON string representation of the object
print(ApprovalFlowDataObject.to_json())

# convert the object into a dict
approval_flow_data_object_dict = approval_flow_data_object_instance.to_dict()
# create an instance of ApprovalFlowDataObject from a dict
approval_flow_data_object_from_dict = ApprovalFlowDataObject.from_dict(approval_flow_data_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


