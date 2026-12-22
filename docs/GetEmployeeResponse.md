# GetEmployeeResponse

Employee data returned by the Get Employee endpoint.  The `id` field is always present; all other named properties are included only when explicitly requested via the `fields` query parameter.  Additional custom or company-configured fields may also appear.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The internal employee ID — the canonical, immutable identifier for this employee across all employee endpoints. Equivalent to &#x60;employeeId&#x60; on &#x60;list-employees&#x60; and &#x60;eeid&#x60; on the &#x60;employee&#x60; dataset. Use this value (not &#x60;employeeNumber&#x60;) for employee ID inputs such as &#x60;{id}&#x60; path parameters or &#x60;filter[ids]&#x60;. | 
**employee_number** | **str** | The employee&#39;s editable Employee # value (the HR-visible display field on the employee profile). This is not the internal employee ID used by API inputs such as &#x60;filter[ids]&#x60; and &#x60;{id}&#x60; path parameters; those inputs expect &#x60;id&#x60; on this endpoint, &#x60;employeeId&#x60; on &#x60;list-employees&#x60;, or &#x60;eeid&#x60; on the &#x60;employee&#x60; dataset. Passing &#x60;employeeNumber&#x60; there may fail with &#x60;404&#x60; or resolve to a different employee if its value matches another employee&#39;s internal employee ID. Only included when requested via the &#x60;fields&#x60; parameter. | [optional] 
**first_name** | **str** | Employee&#39;s first name | [optional] 
**last_name** | **str** | Employee&#39;s last name | [optional] 
**preferred_name** | **str** | Employee&#39;s preferred name | [optional] 
**middle_name** | **str** | Employee&#39;s middle name | [optional] 
**photo_url** | **str** | URL to the employee&#39;s profile photo. Left out when the caller can&#39;t view the photo, for example an OAuth app without the employee:photo scope. | [optional] 
**job_title_name** | **str** | Employee&#39;s current job title | [optional] 
**job_title_id** | **str** | Employee&#39;s job title ID | [optional] 
**status** | **str** | Employee&#39;s current status | [optional] 
**work_email** | **str** | Employee&#39;s work email address | [optional] 
**home_email** | **str** | Employee&#39;s home email address | [optional] 
**best_email** | **str** | Employee&#39;s best email address | [optional] 
**work_phone** | **str** | Employee&#39;s work phone number | [optional] 
**work_phone_extension** | **str** | Employee&#39;s work phone extension | [optional] 
**mobile_phone** | **str** | Employee&#39;s mobile phone number | [optional] 
**home_phone** | **str** | Employee&#39;s home phone number | [optional] 
**skype_username** | **str** | Employee&#39;s Skype username | [optional] 
**linkedin_url** | **str** | Employee&#39;s LinkedIn profile URL | [optional] 
**facebook_url** | **str** | Employee&#39;s Facebook profile URL | [optional] 
**instagram_url** | **str** | Employee&#39;s Instagram profile URL | [optional] 
**twitter_url** | **str** | Employee&#39;s Twitter/X profile URL | [optional] 
**pinterest_url** | **str** | Employee&#39;s Pinterest profile URL | [optional] 
**birth_date** | **str** | Employee&#39;s birth date | [optional] 
**hire_date** | **str** | Employee&#39;s hire date | [optional] 
**original_hire_date** | **str** | Employee&#39;s original hire date | [optional] 
**termination_date** | **str** | Employee&#39;s termination date | [optional] 
**address1** | **str** | Employee&#39;s street address | [optional] 
**city** | **str** | Employee&#39;s city | [optional] 
**state** | **str** | Employee&#39;s state or province | [optional] 
**country** | **str** | Employee&#39;s country | [optional] 
**gender** | **str** | Employee&#39;s gender | [optional] 
**marital** | **str** | Employee&#39;s marital status | [optional] 
**pay_rate** | **str** | Employee&#39;s pay rate | [optional] 
**pay_type** | **str** | Employee&#39;s pay type | [optional] 
**pay_period** | **str** | Employee&#39;s pay period | [optional] 
**exempt** | **str** | Whether the employee is FLSA exempt | [optional] 
**can_upload_photo** | **bool** | Whether the requesting user can upload a photo for this employee | [optional] 
**division** | **str** | Employee&#39;s division name | [optional] 
**division_id** | **str** | Employee&#39;s division ID | [optional] 
**department** | **str** | Employee&#39;s department name | [optional] 
**department_id** | **str** | Employee&#39;s department ID | [optional] 
**location** | **str** | Employee&#39;s location name | [optional] 
**location_id** | **str** | Employee&#39;s location ID | [optional] 
**employment_status** | **str** | Employee&#39;s current employment status name | [optional] 
**employment_status_id** | **str** | Employee&#39;s current employment status ID | [optional] 
**reports_to_name** | **str** | Name of the employee&#39;s manager | [optional] 
**reports_to_id** | **str** | Internal employee ID of the employee&#39;s manager | [optional] 

## Example

```python
from bamboohr_sdk.models.get_employee_response import GetEmployeeResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetEmployeeResponse from a JSON string
get_employee_response_instance = GetEmployeeResponse.from_json(json)
# print the JSON string representation of the object
print(GetEmployeeResponse.to_json())

# convert the object into a dict
get_employee_response_dict = get_employee_response_instance.to_dict()
# create an instance of GetEmployeeResponse from a dict
get_employee_response_from_dict = GetEmployeeResponse.from_dict(get_employee_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


