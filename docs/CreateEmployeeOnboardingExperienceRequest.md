# CreateEmployeeOnboardingExperienceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sent_date_time** | **str** | Optional sent datetime for the packet when starting the experience (string). | [optional] 

## Example

```python
from bamboohr_sdk.models.create_employee_onboarding_experience_request import CreateEmployeeOnboardingExperienceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateEmployeeOnboardingExperienceRequest from a JSON string
create_employee_onboarding_experience_request_instance = CreateEmployeeOnboardingExperienceRequest.from_json(json)
# print the JSON string representation of the object
print(CreateEmployeeOnboardingExperienceRequest.to_json())

# convert the object into a dict
create_employee_onboarding_experience_request_dict = create_employee_onboarding_experience_request_instance.to_dict()
# create an instance of CreateEmployeeOnboardingExperienceRequest from a dict
create_employee_onboarding_experience_request_from_dict = CreateEmployeeOnboardingExperienceRequest.from_dict(create_employee_onboarding_experience_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


