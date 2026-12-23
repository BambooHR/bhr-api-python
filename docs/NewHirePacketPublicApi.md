# NewHirePacketPublicApi

Flat new hire packet instance for public read APIs (list and detail).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Primary key of the new hire packet instance. | [optional] 
**employee_id** | **int** | Employee this packet belongs to. | [optional] 
**contact_employee_id** | **int** | Contact employee for the packet, if any. | [optional] 
**requires_personal_information** | **bool** |  | [optional] 
**requires_photo** | **bool** |  | [optional] 
**requires_personal_questions** | **bool** |  | [optional] 
**arrive_by_time** | **str** | Expected arrival time (time portion). | [optional] 
**location** | **str** | Work location label for the new hire. | [optional] 
**sent_datetime** | **str** | When the packet was sent (datetime string). | [optional] 
**viewed_datetime** | **str** | When the packet was first viewed (datetime string). | [optional] 
**completed_datetime** | **str** | When the packet was completed (datetime string). | [optional] 
**created_by_user_id** | **int** |  | [optional] 
**created_datetime** | **str** | When the packet row was created (datetime string). | [optional] 
**send_get_to_know_you_email** | **bool** |  | [optional] 
**get_to_know_you_email_sent** | **bool** |  | [optional] 
**show_payroll_state** | **bool** |  | [optional] 
**show_payroll_federal** | **bool** |  | [optional] 
**show_payroll_direct_deposit** | **bool** |  | [optional] 
**nhp_configuration_id** | **int** | Linked new hire packet configuration id, if any. | [optional] 
**nhp_template_id** | **int** |  | [optional] 
**count_nhp_gtky_sent** | **int** |  | [optional] 
**cancelled** | **bool** |  | [optional] 
**include_photo_option** | **bool** | Whether photo collection is offered based on configuration. | [optional] 
**status** | **str** | Derived lifecycle status for the instance. | [optional] 

## Example

```python
from bamboohr_sdk.models.new_hire_packet_public_api import NewHirePacketPublicApi

# TODO update the JSON string below
json = "{}"
# create an instance of NewHirePacketPublicApi from a JSON string
new_hire_packet_public_api_instance = NewHirePacketPublicApi.from_json(json)
# print the JSON string representation of the object
print(NewHirePacketPublicApi.to_json())

# convert the object into a dict
new_hire_packet_public_api_dict = new_hire_packet_public_api_instance.to_dict()
# create an instance of NewHirePacketPublicApi from a dict
new_hire_packet_public_api_from_dict = NewHirePacketPublicApi.from_dict(new_hire_packet_public_api_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


