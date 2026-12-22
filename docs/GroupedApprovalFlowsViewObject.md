# GroupedApprovalFlowsViewObject

View object containing grouped approval flows and related information

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group_by** | **str** | Field used for grouping (e.g., department, division, location, title) | [optional] 
**grouped_data** | **Dict[str, List[ApprovalGroupDataObject]]** | Approval groups keyed by group id. jsonSerialize writes {\&quot;groupId\&quot;: [group, ...]}. An empty collection serializes as []. | [optional] 
**ungrouped_data_by_template_id** | **Dict[str, List[ApprovalGroupDataObject]]** | Approval groups keyed by group id. jsonSerialize writes {\&quot;groupId\&quot;: [group, ...]}. An empty collection serializes as []. | [optional] 
**unassigned_employee_ids** | **List[str]** | List of employee IDs that are not assigned to any approval group | [optional] 
**person_info** | [**Dict[str, ApprovalFlowPersonInfoDataObject]**](ApprovalFlowPersonInfoDataObject.md) | Employee information keyed by employee ID. jsonSerialize writes {\&quot;employeeId\&quot;: person}. An empty collection serializes as []. | [optional] 
**filter_list_values** | **List[str]** | List of filter list values | [optional] 
**dismiss_approvals_intro** | **bool** | Whether the approvals intro has been dismissed or not | [optional] 
**dismiss_perms_boost_banner** | **bool** | Whether the permissions boost banner has been dismissed for the current user | [optional] 
**cycle_status** | **str** | Status of the cycle | [optional] 
**completed_worksheet_viewable** | **bool** | Whether recommenders, approvers, and cycle admins can view worksheets after the cycle is completed | [optional] 
**needs_v1_migration** | **bool** | Whether the cycle needs migration from v1 | [optional] 
**migrated_from_v1** | **bool** | Whether the cycle was migrated from v1 | [optional] 

## Example

```python
from bamboohr_sdk.models.grouped_approval_flows_view_object import GroupedApprovalFlowsViewObject

# TODO update the JSON string below
json = "{}"
# create an instance of GroupedApprovalFlowsViewObject from a JSON string
grouped_approval_flows_view_object_instance = GroupedApprovalFlowsViewObject.from_json(json)
# print the JSON string representation of the object
print(GroupedApprovalFlowsViewObject.to_json())

# convert the object into a dict
grouped_approval_flows_view_object_dict = grouped_approval_flows_view_object_instance.to_dict()
# create an instance of GroupedApprovalFlowsViewObject from a dict
grouped_approval_flows_view_object_from_dict = GroupedApprovalFlowsViewObject.from_dict(grouped_approval_flows_view_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


