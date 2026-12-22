# CreateNewHirePacketRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contact_employee_id** | **int** | Contact employee for the packet, if any. | [optional] 
**requires_personal_information** | **bool** | Whether personal information collection is required. | [optional] 
**requires_photo** | **bool** | Whether a photo is required. | [optional] 
**requires_personal_questions** | **bool** | Whether personal questions are required. | [optional] 
**arrive_by_time** | **str** | Expected arrival time (time portion). | [optional] 
**location** | **str** | Work location label for the new hire. | [optional] 
**send_get_to_know_you_email** | **bool** | Whether to send the Get To Know You email. | [optional] 
**show_payroll_state** | **bool** | Whether to show state payroll fields. | [optional] 
**show_payroll_federal** | **bool** | Whether to show federal payroll fields. | [optional] 
**show_payroll_direct_deposit** | **bool** | Whether to show direct deposit payroll fields. | [optional] 
**nhp_template_id** | **int** | Linked new hire packet template id, if any. | [optional] 
**employee_id** | **int** | Employee to attach the new packet to. | 

## Example

```python
from bamboohr_sdk.models.create_new_hire_packet_request import CreateNewHirePacketRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateNewHirePacketRequest from a JSON string
create_new_hire_packet_request_instance = CreateNewHirePacketRequest.from_json(json)
# print the JSON string representation of the object
print(CreateNewHirePacketRequest.to_json())

# convert the object into a dict
create_new_hire_packet_request_dict = create_new_hire_packet_request_instance.to_dict()
# create an instance of CreateNewHirePacketRequest from a dict
create_new_hire_packet_request_from_dict = CreateNewHirePacketRequest.from_dict(create_new_hire_packet_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


