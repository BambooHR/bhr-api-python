# bamboohr_sdk.OnboardingApi

All URIs are relative to *https://companySubDomain.bamboohr.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**cancel_new_hire_packet**](OnboardingApi.md#cancel_new_hire_packet) | **POST** /api/v1/new-hire-packets/{id}/cancel | Cancel New Hire Packet
[**create_employee_onboarding_experience**](OnboardingApi.md#create_employee_onboarding_experience) | **POST** /api/v1/employees/{employeeId}/onboarding-experiences | Create Employee Onboarding Experience
[**create_new_hire_packet**](OnboardingApi.md#create_new_hire_packet) | **POST** /api/v1/new-hire-packets | Create New Hire Packet
[**delete_new_hire_packet**](OnboardingApi.md#delete_new_hire_packet) | **DELETE** /api/v1/new-hire-packets/{id} | Delete New Hire Packet
[**get_employee_onboarding_experience**](OnboardingApi.md#get_employee_onboarding_experience) | **GET** /api/v1/employees/{employeeId}/onboarding-experiences/{onboardingExperienceId} | Get Employee Onboarding Experience by Id
[**get_new_hire_packet**](OnboardingApi.md#get_new_hire_packet) | **GET** /api/v1/new-hire-packets/{id} | Get New Hire Packet by Id
[**get_welcome_new_hires_widget**](OnboardingApi.md#get_welcome_new_hires_widget) | **GET** /api/v1/onboarding/new-hire-widget | Get Welcome New Hires Widget
[**list_employee_onboarding_experiences**](OnboardingApi.md#list_employee_onboarding_experiences) | **GET** /api/v1/employees/{employeeId}/onboarding-experiences | List Employee Onboarding Experiences
[**list_new_hire_packets**](OnboardingApi.md#list_new_hire_packets) | **GET** /api/v1/new-hire-packets | List New Hire Packets
[**send_new_hire_packet**](OnboardingApi.md#send_new_hire_packet) | **POST** /api/v1/new-hire-packets/{id}/send | Send New Hire Packet
[**update_new_hire_packet**](OnboardingApi.md#update_new_hire_packet) | **PUT** /api/v1/new-hire-packets/{id} | Update New Hire Packet
[**update_new_hire_packet_gtky_answer_visibility**](OnboardingApi.md#update_new_hire_packet_gtky_answer_visibility) | **PUT** /api/v1/new-hire-packets/{id}/question-visibility | Update GTKY Answer Visibility for a New Hire Packet


# **cancel_new_hire_packet**
> NewHirePacketPublicApi cancel_new_hire_packet(id)

Cancel New Hire Packet

Cancels the new hire packet. Completed packets cannot be cancelled.

OAuth Scopes: onboarding.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.new_hire_packet_public_api import NewHirePacketPublicApi
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)
    id = 56 # int | 

    try:
        # Cancel New Hire Packet
        api_response = api_instance.cancel_new_hire_packet(id)
        print("The response of OnboardingApi->cancel_new_hire_packet:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OnboardingApi->cancel_new_hire_packet: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**NewHirePacketPublicApi**](NewHirePacketPublicApi.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_employee_onboarding_experience**
> OnboardingExperiencePublicApi create_employee_onboarding_experience(employee_id, create_employee_onboarding_experience_request=create_employee_onboarding_experience_request)

Create Employee Onboarding Experience

Creates (starts) an onboarding experience workflow for the employee’s existing new hire packet instance. Requires the onboarding experience phase-1 and workflow framework company toggles. Optional sentDateTime may be supplied for workflow idempotency (ISO 8601 or legacy datetime string accepted when non-empty).

OAuth Scopes: onboarding.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.create_employee_onboarding_experience_request import CreateEmployeeOnboardingExperienceRequest
from bamboohr_sdk.models.onboarding_experience_public_api import OnboardingExperiencePublicApi
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)
    employee_id = 56 # int | 
    create_employee_onboarding_experience_request = bamboohr_sdk.CreateEmployeeOnboardingExperienceRequest() # CreateEmployeeOnboardingExperienceRequest |  (optional)

    try:
        # Create Employee Onboarding Experience
        api_response = api_instance.create_employee_onboarding_experience(employee_id, create_employee_onboarding_experience_request=create_employee_onboarding_experience_request)
        print("The response of OnboardingApi->create_employee_onboarding_experience:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OnboardingApi->create_employee_onboarding_experience: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **int**|  | 
 **create_employee_onboarding_experience_request** | [**CreateEmployeeOnboardingExperienceRequest**](CreateEmployeeOnboardingExperienceRequest.md)|  | [optional] 

### Return type

[**OnboardingExperiencePublicApi**](OnboardingExperiencePublicApi.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  -  |
**400** | Bad request |  -  |
**403** | Forbidden — missing OAuth permission, or onboarding experience phase-1 / workflow framework feature not enabled for the company. |  -  |
**409** | Conflict — an onboarding experience workflow already exists for this employee. |  -  |
**422** | Workflow instance could not be started or is not running. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_new_hire_packet**
> NewHirePacketPublicApi create_new_hire_packet(create_new_hire_packet_request)

Create New Hire Packet

Creates a new hire packet instance (draft) for an employee. Company configuration is applied for default inclusion flags.

OAuth Scopes: onboarding.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.create_new_hire_packet_request import CreateNewHirePacketRequest
from bamboohr_sdk.models.new_hire_packet_public_api import NewHirePacketPublicApi
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)
    create_new_hire_packet_request = bamboohr_sdk.CreateNewHirePacketRequest() # CreateNewHirePacketRequest | 

    try:
        # Create New Hire Packet
        api_response = api_instance.create_new_hire_packet(create_new_hire_packet_request)
        print("The response of OnboardingApi->create_new_hire_packet:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OnboardingApi->create_new_hire_packet: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_new_hire_packet_request** | [**CreateNewHirePacketRequest**](CreateNewHirePacketRequest.md)|  | 

### Return type

[**NewHirePacketPublicApi**](NewHirePacketPublicApi.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**409** | Conflict — the employee already has an in-progress new hire packet. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_new_hire_packet**
> delete_new_hire_packet(id)

Delete New Hire Packet

Deletes a new hire packet instance by primary key.

OAuth Scopes: onboarding.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)
    id = 56 # int | 

    try:
        # Delete New Hire Packet
        api_instance.delete_new_hire_packet(id)
    except Exception as e:
        print("Exception when calling OnboardingApi->delete_new_hire_packet: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

void (empty response body)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | No content |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_employee_onboarding_experience**
> OnboardingExperiencePublicApi get_employee_onboarding_experience(employee_id, onboarding_experience_id)

Get Employee Onboarding Experience by Id

Returns a single onboarding experience when the onboarding experience phase-1 and workflow framework company toggles are enabled, the employee has at least one running OnboardingExperienceWorkflow (execution status RUNNING), the path id matches their current new hire packet instance id, and the row belongs to the employee. NHP fields are referenced by id only.

OAuth Scopes: onboarding

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.onboarding_experience_public_api import OnboardingExperiencePublicApi
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)
    employee_id = 56 # int | 
    onboarding_experience_id = 56 # int | 

    try:
        # Get Employee Onboarding Experience by Id
        api_response = api_instance.get_employee_onboarding_experience(employee_id, onboarding_experience_id)
        print("The response of OnboardingApi->get_employee_onboarding_experience:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OnboardingApi->get_employee_onboarding_experience: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **int**|  | 
 **onboarding_experience_id** | **int**|  | 

### Return type

[**OnboardingExperiencePublicApi**](OnboardingExperiencePublicApi.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**403** | Forbidden — missing OAuth permission, onboarding experience phase-1 / workflow framework feature not enabled for the company, or caller cannot access the employee. |  -  |
**404** | Not found — no matching running workflow, id does not match the employee’s current packet instance, or no such row. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_new_hire_packet**
> NewHirePacketPublicApi get_new_hire_packet(id)

Get New Hire Packet by Id

Returns a single new hire packet instance with a derived status. Sub-resources (sections, tasks, questions, GTKY) are not included.

OAuth Scopes: onboarding

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.new_hire_packet_public_api import NewHirePacketPublicApi
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)
    id = 56 # int | 

    try:
        # Get New Hire Packet by Id
        api_response = api_instance.get_new_hire_packet(id)
        print("The response of OnboardingApi->get_new_hire_packet:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OnboardingApi->get_new_hire_packet: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**NewHirePacketPublicApi**](NewHirePacketPublicApi.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_welcome_new_hires_widget**
> NewHireWidgetResponse get_welcome_new_hires_widget()

Get Welcome New Hires Widget

Returns the upcoming-new-hires data that powers the BambooHR home "Welcome New Hires" widget. Items are ordered by most recent hire date first. The list reflects the authenticated user's new-hire-packet and company-directory access — when either is missing the response is an empty list (not 403). Sensitive contact fields (work email, home email) are never returned.

OAuth Scopes: onboarding

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.new_hire_widget_response import NewHireWidgetResponse
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)

    try:
        # Get Welcome New Hires Widget
        api_response = api_instance.get_welcome_new_hires_widget()
        print("The response of OnboardingApi->get_welcome_new_hires_widget:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OnboardingApi->get_welcome_new_hires_widget: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**NewHireWidgetResponse**](NewHireWidgetResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**403** | Forbidden |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_employee_onboarding_experiences**
> OnboardingExperiencesListResponse list_employee_onboarding_experiences(employee_id)

List Employee Onboarding Experiences

Returns onboarding experiences for the employee when the onboarding experience phase-1 and workflow framework company toggles are enabled, and at least one OnboardingExperienceWorkflow execution is running for them. Each item is projected from the employee’s new hire packet instance row for the same public id contract (no embedded NHP payload).

OAuth Scopes: onboarding

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.onboarding_experiences_list_response import OnboardingExperiencesListResponse
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)
    employee_id = 56 # int | 

    try:
        # List Employee Onboarding Experiences
        api_response = api_instance.list_employee_onboarding_experiences(employee_id)
        print("The response of OnboardingApi->list_employee_onboarding_experiences:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OnboardingApi->list_employee_onboarding_experiences: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **int**|  | 

### Return type

[**OnboardingExperiencesListResponse**](OnboardingExperiencesListResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**403** | Forbidden — missing OAuth permission, onboarding experience phase-1 / workflow framework feature not enabled for the company, or caller cannot access the employee. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_new_hire_packets**
> NewHirePacketsListResponse list_new_hire_packets(page=page, page_size=page_size)

List New Hire Packets

Returns a paginated list of new hire packet instances for the company. Each item is a flat summary (no sections, tasks, questions, or GTKY recipients).

OAuth Scopes: onboarding

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.new_hire_packets_list_response import NewHirePacketsListResponse
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)
    page = 56 # int |  (optional)
    page_size = 56 # int |  (optional)

    try:
        # List New Hire Packets
        api_response = api_instance.list_new_hire_packets(page=page, page_size=page_size)
        print("The response of OnboardingApi->list_new_hire_packets:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OnboardingApi->list_new_hire_packets: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**|  | [optional] 
 **page_size** | **int**|  | [optional] 

### Return type

[**NewHirePacketsListResponse**](NewHirePacketsListResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **send_new_hire_packet**
> NewHirePacketPublicApi send_new_hire_packet(id)

Send New Hire Packet

Sends the new hire packet for that packet's employee (email or onboarding experience workflow, depending on company configuration). The packet must be in draft state.

OAuth Scopes: onboarding.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.new_hire_packet_public_api import NewHirePacketPublicApi
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)
    id = 56 # int | 

    try:
        # Send New Hire Packet
        api_response = api_instance.send_new_hire_packet(id)
        print("The response of OnboardingApi->send_new_hire_packet:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OnboardingApi->send_new_hire_packet: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**NewHirePacketPublicApi**](NewHirePacketPublicApi.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_new_hire_packet**
> NewHirePacketPublicApi update_new_hire_packet(id, new_hire_packet_public_api_writable_body)

Update New Hire Packet

Updates an existing new hire packet instance. Sent, viewed, and completed timestamps are not changed through this endpoint.

OAuth Scopes: onboarding.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.new_hire_packet_public_api import NewHirePacketPublicApi
from bamboohr_sdk.models.new_hire_packet_public_api_writable_body import NewHirePacketPublicApiWritableBody
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)
    id = 56 # int | 
    new_hire_packet_public_api_writable_body = bamboohr_sdk.NewHirePacketPublicApiWritableBody() # NewHirePacketPublicApiWritableBody | 

    try:
        # Update New Hire Packet
        api_response = api_instance.update_new_hire_packet(id, new_hire_packet_public_api_writable_body)
        print("The response of OnboardingApi->update_new_hire_packet:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OnboardingApi->update_new_hire_packet: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **new_hire_packet_public_api_writable_body** | [**NewHirePacketPublicApiWritableBody**](NewHirePacketPublicApiWritableBody.md)|  | 

### Return type

[**NewHirePacketPublicApi**](NewHirePacketPublicApi.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_new_hire_packet_gtky_answer_visibility**
> NewHirePacketGtkyAnswerVisibilityResponse update_new_hire_packet_gtky_answer_visibility(id, new_hire_packet_gtky_answer_visibility_request)

Update GTKY Answer Visibility for a New Hire Packet

Shows or hides get-to-know-you (GTKY) question answers for the packet. Omit questionIds to toggle all answers (same as the legacy BFF POST /onboarding/questions/visibility/{newHirePacketId} with a visible query flag). Send questionIds to toggle only specific personal questions linked to this new hire packet. Requires the same edit access as other NHP writes. When the employee has a hire date set, updates are rejected once the company-local calendar date is on or after that date (same rule as GET /onboarding/questions/{newHirePacketId}, which redirects to expired in that case). Draft employees without a hire date are not blocked.

OAuth Scopes: onboarding.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.new_hire_packet_gtky_answer_visibility_request import NewHirePacketGtkyAnswerVisibilityRequest
from bamboohr_sdk.models.new_hire_packet_gtky_answer_visibility_response import NewHirePacketGtkyAnswerVisibilityResponse
from bamboohr_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://companySubDomain.bamboohr.com
# See configuration.py for a list of all supported configuration parameters.
configuration = bamboohr_sdk.Configuration(
    host = "https://companySubDomain.bamboohr.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.OnboardingApi(api_client)
    id = 56 # int | 
    new_hire_packet_gtky_answer_visibility_request = bamboohr_sdk.NewHirePacketGtkyAnswerVisibilityRequest() # NewHirePacketGtkyAnswerVisibilityRequest | 

    try:
        # Update GTKY Answer Visibility for a New Hire Packet
        api_response = api_instance.update_new_hire_packet_gtky_answer_visibility(id, new_hire_packet_gtky_answer_visibility_request)
        print("The response of OnboardingApi->update_new_hire_packet_gtky_answer_visibility:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OnboardingApi->update_new_hire_packet_gtky_answer_visibility: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **new_hire_packet_gtky_answer_visibility_request** | [**NewHirePacketGtkyAnswerVisibilityRequest**](NewHirePacketGtkyAnswerVisibilityRequest.md)|  | 

### Return type

[**NewHirePacketGtkyAnswerVisibilityResponse**](NewHirePacketGtkyAnswerVisibilityResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success — returns the current visibility for each GTKY answer row on the packet. |  -  |
**400** | Bad request — invalid body (e.g. hidden type, questionIds shape, ids not linked to this packet), or visibility change not allowed on or after the employee hire date when a hire date is set |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

