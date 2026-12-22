# bamboohr_sdk.SchedulingApi

All URIs are relative to *https://companySubDomain.bamboohr.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**scheduling_approve_shift_claim**](SchedulingApi.md#scheduling_approve_shift_claim) | **POST** /api/v1/scheduling/shift-claims/{claimId}/approve | Approve a Shift Claim
[**scheduling_create_schedule**](SchedulingApi.md#scheduling_create_schedule) | **POST** /api/v1/scheduling/schedules | Create Schedule
[**scheduling_create_shift**](SchedulingApi.md#scheduling_create_shift) | **POST** /api/v1/scheduling/shifts | Create Shift
[**scheduling_create_shift_claim**](SchedulingApi.md#scheduling_create_shift_claim) | **POST** /api/v1/scheduling/shift-claims | Claim a Shift
[**scheduling_decline_shift_claim**](SchedulingApi.md#scheduling_decline_shift_claim) | **POST** /api/v1/scheduling/shift-claims/{claimId}/decline | Decline a Shift Claim
[**scheduling_delete_schedule**](SchedulingApi.md#scheduling_delete_schedule) | **DELETE** /api/v1/scheduling/schedules/{id} | Delete Schedule
[**scheduling_delete_shift**](SchedulingApi.md#scheduling_delete_shift) | **DELETE** /api/v1/scheduling/shifts/{id} | Delete Shift
[**scheduling_evaluate_shift_claims**](SchedulingApi.md#scheduling_evaluate_shift_claims) | **POST** /api/v1/scheduling/shift-claims/evaluate | Evaluate Shift Claims
[**scheduling_get_schedule**](SchedulingApi.md#scheduling_get_schedule) | **GET** /api/v1/scheduling/schedules/{id} | Get Schedule
[**scheduling_get_schedule_pdf**](SchedulingApi.md#scheduling_get_schedule_pdf) | **GET** /api/v1/scheduling/schedules/{id}/pdf | Get Schedule PDF
[**scheduling_get_shift**](SchedulingApi.md#scheduling_get_shift) | **GET** /api/v1/scheduling/shifts/{id} | Get Shift
[**scheduling_list_open_shifts**](SchedulingApi.md#scheduling_list_open_shifts) | **GET** /api/v1/scheduling/open-shifts | List Open Shifts
[**scheduling_list_schedules**](SchedulingApi.md#scheduling_list_schedules) | **GET** /api/v1/scheduling/schedules | List Schedules
[**scheduling_list_shift_assessments**](SchedulingApi.md#scheduling_list_shift_assessments) | **GET** /api/v1/scheduling/shift-assessments | List Shift Assessments
[**scheduling_list_shift_claims**](SchedulingApi.md#scheduling_list_shift_claims) | **GET** /api/v1/scheduling/shift-claims | List Shift Claims
[**scheduling_list_shifts**](SchedulingApi.md#scheduling_list_shifts) | **GET** /api/v1/scheduling/shifts | List Shifts
[**scheduling_list_timezones**](SchedulingApi.md#scheduling_list_timezones) | **GET** /api/v1/scheduling/timezones | List Timezones
[**scheduling_publish_shifts**](SchedulingApi.md#scheduling_publish_shifts) | **POST** /api/v1/scheduling/shifts/publish | Publish Shifts
[**scheduling_update_schedule**](SchedulingApi.md#scheduling_update_schedule) | **PATCH** /api/v1/scheduling/schedules/{id} | Update Schedule
[**scheduling_update_shift**](SchedulingApi.md#scheduling_update_shift) | **PATCH** /api/v1/scheduling/shifts/{id} | Update Shift
[**scheduling_withdraw_shift_claim**](SchedulingApi.md#scheduling_withdraw_shift_claim) | **POST** /api/v1/scheduling/shift-claims/{claimId}/withdraw | Withdraw a Shift Claim


# **scheduling_approve_shift_claim**
> SchedulingSchedulingShiftClaimV1 scheduling_approve_shift_claim(claim_id)

Approve a Shift Claim

A manager approves a pending claim, assigning the claimant to the shift at once, with no publish. The shift may already have started, and a pending claim can be approved at any time after that. The assignment is checked again against current schedules, since they may have changed since the claim was made. A success body is the approved claim only, with no evaluation data. When approval fills the last open spot, the other pending claims on the shift may now be `declined` with `shift_filled`; they are not in this response, and `GET /shift-claims` shows them. A claim the caller cannot see answers `404` exactly as a claim that does not exist, and a caller who can see it but may not edit the shift gets `403`. `shift_not_claimable` means the claim's shift is no longer published. Approving fails with `open_shifts_disabled` while Open Shifts is off.

OAuth Scopes: scheduling:shifts.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_scheduling_shift_claim_v1 import SchedulingSchedulingShiftClaimV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    claim_id = 'claim_id_example' # str | The ID of the claim to approve.

    try:
        # Approve a Shift Claim
        api_response = api_instance.scheduling_approve_shift_claim(claim_id)
        print("The response of SchedulingApi->scheduling_approve_shift_claim:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_approve_shift_claim: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **claim_id** | **str**| The ID of the claim to approve. | 

### Return type

[**SchedulingSchedulingShiftClaimV1**](SchedulingSchedulingShiftClaimV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The claim was approved and the claimant is assigned to the shift. |  -  |
**403** | Forbidden. The caller can see the claim but may not decide it, or Open Shifts is off (&#x60;open_shifts_disabled&#x60;). |  -  |
**404** | No claim with that ID is visible to the caller (&#x60;invalid_shift_claim_id&#x60;), or the claim&#39;s shift was deleted (&#x60;invalid_shift_id&#x60;). |  -  |
**409** | The approval conflicts with current state: &#x60;shift_claim_not_pending&#x60;, &#x60;shift_full&#x60;, &#x60;employee_already_assigned&#x60;, &#x60;employee_not_eligible_for_shift&#x60; when the claimant is no longer on the shift&#39;s schedule, or &#x60;assignment_evaluation_blocked&#x60; when the assignment would overlap the claimant&#39;s other shifts or the claimant is no longer active. A blocked response is plain &#x60;application/json&#x60; and also carries an &#x60;evaluation&#x60; member explaining the block; the claim stays pending. |  -  |
**422** | The shift can no longer take the claimant: &#x60;shift_not_claimable&#x60; when it is no longer published. A shift that has already started can still take the claimant. |  -  |
**503** | The assignment could not be evaluated right now (&#x60;assignment_evaluation_undetermined&#x60;). The claim stays pending. Retry after the number of seconds in the &#x60;Retry-After&#x60; header. The response is plain &#x60;application/json&#x60; and also carries an &#x60;evaluation&#x60; member. |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_create_schedule**
> SchedulingScheduleV1 scheduling_create_schedule(scheduling_create_schedule_request_v1)

Create Schedule

Creates a new schedule for the company. Rejects duplicate schedule data for the same location and configuration.

OAuth Scopes: scheduling:schedules.write, time_tracking.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_create_schedule_request_v1 import SchedulingCreateScheduleRequestV1
from bamboohr_sdk.models.scheduling_schedule_v1 import SchedulingScheduleV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    scheduling_create_schedule_request_v1 = bamboohr_sdk.SchedulingCreateScheduleRequestV1() # SchedulingCreateScheduleRequestV1 | 

    try:
        # Create Schedule
        api_response = api_instance.scheduling_create_schedule(scheduling_create_schedule_request_v1)
        print("The response of SchedulingApi->scheduling_create_schedule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_create_schedule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scheduling_create_schedule_request_v1** | [**SchedulingCreateScheduleRequestV1**](SchedulingCreateScheduleRequestV1.md)|  | 

### Return type

[**SchedulingScheduleV1**](SchedulingScheduleV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Schedule created successfully |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**422** | Unprocessable entity - validation failed |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_create_shift**
> SchedulingSchedulingShiftV1 scheduling_create_shift(scheduling_create_scheduling_shift_request_v1)

Create Shift

Creates a new shift in the specified schedule. While Open Shifts is enabled, a shift created as published must have at least one employee assigned or allow claiming.

OAuth Scopes: scheduling:shifts.write, time_tracking.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_create_scheduling_shift_request_v1 import SchedulingCreateSchedulingShiftRequestV1
from bamboohr_sdk.models.scheduling_scheduling_shift_v1 import SchedulingSchedulingShiftV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    scheduling_create_scheduling_shift_request_v1 = bamboohr_sdk.SchedulingCreateSchedulingShiftRequestV1() # SchedulingCreateSchedulingShiftRequestV1 | 

    try:
        # Create Shift
        api_response = api_instance.scheduling_create_shift(scheduling_create_scheduling_shift_request_v1)
        print("The response of SchedulingApi->scheduling_create_shift:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_create_shift: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scheduling_create_scheduling_shift_request_v1** | [**SchedulingCreateSchedulingShiftRequestV1**](SchedulingCreateSchedulingShiftRequestV1.md)|  | 

### Return type

[**SchedulingSchedulingShiftV1**](SchedulingSchedulingShiftV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successfully created a shift. |  -  |
**403** | Forbidden - user does not have permission. |  -  |
**404** | Not Found - the referenced schedule does not exist. |  -  |
**422** | Invalid request data, including a published shift with no one assigned and claiming off. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_create_shift_claim**
> SchedulingSchedulingShiftClaimV1 scheduling_create_shift_claim(scheduling_create_scheduling_shift_claim_v1)

Claim a Shift

Claims a shift for the authenticated employee. There is no employee parameter: the claimant is always the caller, and a caller with no employee record gets `claimant_not_an_employee`. When the shift requires approval the claim is created `pending` and the employee is not assigned. Otherwise the claim is `approved` and the employee is assigned in the same request. A recurring occurrence is identified by a composite ID, `<definitionUuid>_<Ymd\THis>`, and can be claimed once it has a row; an occurrence that has no row yet is not claimable and returns `shift_not_claimable`. A success body carries the claim only, with no evaluation data. Claiming fails with `open_shifts_disabled` while Open Shifts is off.

OAuth Scopes: scheduling:shifts.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_create_scheduling_shift_claim_v1 import SchedulingCreateSchedulingShiftClaimV1
from bamboohr_sdk.models.scheduling_scheduling_shift_claim_v1 import SchedulingSchedulingShiftClaimV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    scheduling_create_scheduling_shift_claim_v1 = bamboohr_sdk.SchedulingCreateSchedulingShiftClaimV1() # SchedulingCreateSchedulingShiftClaimV1 | 

    try:
        # Claim a Shift
        api_response = api_instance.scheduling_create_shift_claim(scheduling_create_scheduling_shift_claim_v1)
        print("The response of SchedulingApi->scheduling_create_shift_claim:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_create_shift_claim: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scheduling_create_scheduling_shift_claim_v1** | [**SchedulingCreateSchedulingShiftClaimV1**](SchedulingCreateSchedulingShiftClaimV1.md)|  | 

### Return type

[**SchedulingSchedulingShiftClaimV1**](SchedulingSchedulingShiftClaimV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The claim was created. |  -  |
**403** | Forbidden. The caller is not on the shift&#39;s schedule or is previewing as another user, or Open Shifts is off (&#x60;open_shifts_disabled&#x60;). |  -  |
**404** | No shift has that ID (&#x60;invalid_shift_id&#x60;). |  -  |
**409** | The claim conflicts with the shift&#39;s current state: &#x60;shift_full&#x60;, &#x60;employee_already_assigned&#x60;, &#x60;shift_claim_already_exists&#x60;, &#x60;shift_claim_previously_declined&#x60;, or &#x60;assignment_evaluation_blocked&#x60; when the claim would overlap the employee&#39;s other shifts or the employee has no active employment status on the day the shift starts. A blocked response is plain &#x60;application/json&#x60; and also carries an &#x60;evaluation&#x60; member explaining the block, with &#x60;RESTRICTED_REASON&#x60; in place of a reason the caller may not see. |  -  |
**422** | Invalid input: &#x60;shiftId&#x60; is missing or empty, or the shift cannot be claimed: &#x60;claimant_not_an_employee&#x60;, &#x60;shift_not_claimable&#x60;, &#x60;shift_already_started&#x60;. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_decline_shift_claim**
> SchedulingSchedulingShiftClaimV1 scheduling_decline_shift_claim(claim_id)

Decline a Shift Claim

A manager declines a pending claim. The claim stays listed as `declined` with the resolution reason `manager_denied`, and that employee cannot claim the shift again. Declining runs no evaluation and needs no open spot, so it works on a shift that is full, started, or no longer published. A claim the caller cannot see answers `404` exactly as a claim that does not exist, and a caller who can see it but may not edit the shift gets `403`. Declining fails with `open_shifts_disabled` while Open Shifts is off.

OAuth Scopes: scheduling:shifts.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_scheduling_shift_claim_v1 import SchedulingSchedulingShiftClaimV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    claim_id = 'claim_id_example' # str | The ID of the claim to decline.

    try:
        # Decline a Shift Claim
        api_response = api_instance.scheduling_decline_shift_claim(claim_id)
        print("The response of SchedulingApi->scheduling_decline_shift_claim:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_decline_shift_claim: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **claim_id** | **str**| The ID of the claim to decline. | 

### Return type

[**SchedulingSchedulingShiftClaimV1**](SchedulingSchedulingShiftClaimV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The claim was declined. |  -  |
**403** | Forbidden. The caller can see the claim but may not decide it, or Open Shifts is off (&#x60;open_shifts_disabled&#x60;). |  -  |
**404** | No claim with that ID is visible to the caller (&#x60;invalid_shift_claim_id&#x60;), or the claim&#39;s shift was deleted (&#x60;invalid_shift_id&#x60;). |  -  |
**409** | The claim is no longer pending (&#x60;shift_claim_not_pending&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_delete_schedule**
> scheduling_delete_schedule(id)

Delete Schedule

Deletes a schedule by its UUID. Unworked shifts will be deleted as a result.

OAuth Scopes: scheduling:schedules.write, time_tracking.write

### Example

* Basic Authentication (basic):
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    id = 'id_example' # str | The schedule UUID

    try:
        # Delete Schedule
        api_instance.scheduling_delete_schedule(id)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_delete_schedule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The schedule UUID | 

### Return type

void (empty response body)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Schedule deleted successfully |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**404** | Schedule not found |  -  |
**422** | Invalid request data |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_delete_shift**
> scheduling_delete_shift(id, recurrence_edit_option=recurrence_edit_option)

Delete Shift

Deletes a shift by its UUID or composite recurrence ID. Use `recurrenceEditOption` to control the scope to delete one or many consecutive recurring shifts

OAuth Scopes: scheduling:shifts.write, time_tracking.write

### Example

* Basic Authentication (basic):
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    id = 'id_example' # str | The shift UUID, or the projected shift composite ID.
    recurrence_edit_option = instance # str | How should the shift be deleted? Choose 'instance' for deleting a single target shift,    'future' for deleting the target shift and all following shifts that are in the same recurrence,    'all' for deleting all shifts starting from now that are in the same recurrence as the target shift. (optional) (default to instance)

    try:
        # Delete Shift
        api_instance.scheduling_delete_shift(id, recurrence_edit_option=recurrence_edit_option)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_delete_shift: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The shift UUID, or the projected shift composite ID. | 
 **recurrence_edit_option** | **str**| How should the shift be deleted? Choose &#39;instance&#39; for deleting a single target shift,    &#39;future&#39; for deleting the target shift and all following shifts that are in the same recurrence,    &#39;all&#39; for deleting all shifts starting from now that are in the same recurrence as the target shift. | [optional] [default to instance]

### Return type

void (empty response body)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Shift deleted successfully. No content returned. |  -  |
**403** | Forbidden - user does not have permission. |  -  |
**404** | Not Found - shift not found. |  -  |
**422** | Invalid request data. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_evaluate_shift_claims**
> SchedulingSchedulingShiftClaimEvaluationBatchV1 scheduling_evaluate_shift_claims(scheduling_evaluate_shift_claims_v1)

Evaluate Shift Claims

Asks what the scheduling rules say about a claim, without writing anything. A proposal item gives an `employeeId` and a `shiftId` and asks what happens if the employee took the shift, and a reference item gives a `shiftClaimId` and asks whether that pending claim could be approved. Each item names the `actions` to decide, and gets one evaluation per action, evaluated with the shift's published times and the employee's published commitments. A reference is evaluated for its claimant and shift as they are now. The operation writes nothing and reserves nothing. A result never authorizes a write: claiming and approving evaluate again when they commit. An employee is evaluated for the shifts `GET /api/v1/scheduling/open-shifts` would list for them, so a shift that is not open to the employee, or a projected occurrence that has no row yet, fails its item with `invalid_shift_id`. The one exception is a shift starting on a day the employee has no active employment status: the list leaves it out, and this operation evaluates it and blocks it with `EMPLOYEE_NOT_ACTIVE`, or with `RESTRICTED_REASON` when the caller may not see the employee's employment status. A reference is accepted for exactly the claims `GET /api/v1/scheduling/shift-claims` would show the caller. An employee, shift or claim that does not exist and one the caller may not see fail identically. A blocked outcome is shown to the claimant and the approver alike, and findings and coverage a caller may not see are withheld. Returns `200` when every item was evaluated and `207` when any item failed, including when every item did. A request holds at most 100 items, and proposals and references may be mixed. Evaluating fails with `open_shifts_disabled` while Open Shifts is off.

OAuth Scopes: scheduling:shifts

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_evaluate_shift_claims_v1 import SchedulingEvaluateShiftClaimsV1
from bamboohr_sdk.models.scheduling_scheduling_shift_claim_evaluation_batch_v1 import SchedulingSchedulingShiftClaimEvaluationBatchV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    scheduling_evaluate_shift_claims_v1 = bamboohr_sdk.SchedulingEvaluateShiftClaimsV1() # SchedulingEvaluateShiftClaimsV1 | 

    try:
        # Evaluate Shift Claims
        api_response = api_instance.scheduling_evaluate_shift_claims(scheduling_evaluate_shift_claims_v1)
        print("The response of SchedulingApi->scheduling_evaluate_shift_claims:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_evaluate_shift_claims: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scheduling_evaluate_shift_claims_v1** | [**SchedulingEvaluateShiftClaimsV1**](SchedulingEvaluateShiftClaimsV1.md)|  | 

### Return type

[**SchedulingSchedulingShiftClaimEvaluationBatchV1**](SchedulingSchedulingShiftClaimEvaluationBatchV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Every item was evaluated. |  -  |
**207** | At least one item could not be evaluated, and is in &#x60;errors&#x60;: &#x60;404&#x60; with &#x60;invalid_employee_id&#x60;, &#x60;invalid_shift_id&#x60; or &#x60;invalid_shift_claim_id&#x60;, &#x60;409&#x60; with &#x60;shift_claim_not_pending&#x60;, or a claim that approval would refuse, &#x60;409&#x60; with &#x60;employee_already_assigned&#x60;, &#x60;shift_full&#x60; or &#x60;employee_not_eligible_for_shift&#x60;. The other items are still evaluated and are in &#x60;results&#x60;. Every item failing is also a &#x60;207&#x60;. |  -  |
**403** | Forbidden. Open Shifts is off (&#x60;open_shifts_disabled&#x60;), which fails the whole request. |  -  |
**422** | Invalid request, with no results: a malformed body, no items or more than 100, a missing or duplicate &#x60;ref&#x60;, an item with both &#x60;shiftClaimId&#x60; and &#x60;employeeId&#x60; or &#x60;shiftId&#x60;, or with neither form, a proposal missing &#x60;employeeId&#x60; or &#x60;shiftId&#x60;, an item missing &#x60;actions&#x60;, or an action the item&#39;s form does not support, such as &#x60;APPROVE_SHIFT_CLAIM&#x60; on a proposal. &#x60;fields&#x60; names each malformed item by position, such as &#x60;items[1]&#x60;. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_get_schedule**
> SchedulingScheduleV1 scheduling_get_schedule(id)

Get Schedule

Retrieves a specific schedule by its UUID. Schedules organize shifts for employees.

OAuth Scopes: scheduling:schedules, time_tracking

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_schedule_v1 import SchedulingScheduleV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    id = 'id_example' # str | The ID of the schedule

    try:
        # Get Schedule
        api_response = api_instance.scheduling_get_schedule(id)
        print("The response of SchedulingApi->scheduling_get_schedule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_get_schedule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The ID of the schedule | 

### Return type

[**SchedulingScheduleV1**](SchedulingScheduleV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Schedule retrieved successfully |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**404** | Schedule not found. |  -  |
**422** | Unprocessable entity - invalid UUID format. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_get_schedule_pdf**
> scheduling_get_schedule_pdf(id, start_ymd, end_ymd, group_by=group_by, employee_ids=employee_ids, include_employees_without_shifts=include_employees_without_shifts, include_holidays=include_holidays, include_time_off=include_time_off)

Get Schedule PDF

Generates and streams a PDF of the schedule view for the given schedule and date range.

OAuth Scopes: scheduling:schedules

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
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    id = 'id_example' # str | The schedule ID
    start_ymd = '2013-10-20' # date | Start date in YYYY-MM-DD format
    end_ymd = '2013-10-20' # date | End date in YYYY-MM-DD format
    group_by = 'group_by_example' # str | Group employees by this field (optional)
    employee_ids = ['employee_ids_example'] # List[str] | Filter by employee IDs. Pass the string \"null\" as an element to include open shifts. (optional)
    include_employees_without_shifts = False # bool | Whether to include employees who have no shifts in the date range (optional) (default to False)
    include_holidays = False # bool | Whether to include holidays in the PDF (optional) (default to False)
    include_time_off = False # bool | Whether to include time-off entries in the PDF (optional) (default to False)

    try:
        # Get Schedule PDF
        api_instance.scheduling_get_schedule_pdf(id, start_ymd, end_ymd, group_by=group_by, employee_ids=employee_ids, include_employees_without_shifts=include_employees_without_shifts, include_holidays=include_holidays, include_time_off=include_time_off)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_get_schedule_pdf: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The schedule ID | 
 **start_ymd** | **date**| Start date in YYYY-MM-DD format | 
 **end_ymd** | **date**| End date in YYYY-MM-DD format | 
 **group_by** | **str**| Group employees by this field | [optional] 
 **employee_ids** | [**List[str]**](str.md)| Filter by employee IDs. Pass the string \&quot;null\&quot; as an element to include open shifts. | [optional] 
 **include_employees_without_shifts** | **bool**| Whether to include employees who have no shifts in the date range | [optional] [default to False]
 **include_holidays** | **bool**| Whether to include holidays in the PDF | [optional] [default to False]
 **include_time_off** | **bool**| Whether to include time-off entries in the PDF | [optional] [default to False]

### Return type

void (empty response body)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/pdf

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | PDF binary stream |  -  |
**403** | Forbidden |  -  |
**404** | Schedule not found |  -  |
**422** | Invalid parameters |  -  |
**500** | Failed to render PDF |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_get_shift**
> SchedulingSchedulingShiftV1 scheduling_get_shift(id)

Get Shift

Retrieves a single shift by its UUID. Returns the full shift object including recurrence settings, assigned employee IDs, and status. Returns 404 if the shift does not exist or has been deleted.

OAuth Scopes: scheduling:shifts, time_tracking

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_scheduling_shift_v1 import SchedulingSchedulingShiftV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    id = 'id_example' # str | The shift uuid

    try:
        # Get Shift
        api_response = api_instance.scheduling_get_shift(id)
        print("The response of SchedulingApi->scheduling_get_shift:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_get_shift: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The shift uuid | 

### Return type

[**SchedulingSchedulingShiftV1**](SchedulingSchedulingShiftV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully fetched a shift |  -  |
**403** | Forbidden - user does not have permission |  -  |
**404** | Not Found - shift not found |  -  |
**422** | Invalid request data |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_list_open_shifts**
> SchedulingOpenShiftListResponseV1 scheduling_list_open_shifts(filter, sort=sort, page=page, page_size=page_size)

List Open Shifts

Lists the open shifts the authenticated employee could claim: published, claimable shifts on the employee's schedules that have not started, have a spot left, are not already assigned to them, and start on a day the employee has an active employment status. A shift the employee was previously declined for stays listed. Rows carry no evaluation; evaluate them with POST /api/v1/scheduling/shift-claims/evaluate. There is no employee parameter, and a caller without an employee record gets an empty list, as does every caller while Open Shifts is off. The filter must bound start or end from below and above, within 31 days.

OAuth Scopes: scheduling:shifts

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_open_shift_list_response_v1 import SchedulingOpenShiftListResponseV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    filter = 'start ge 2026-01-01T00:00:00Z and start lt 2026-01-08T00:00:00Z' # str | OData v4 filter expression. Required: a date window on start or end, bounded below (ge, gt, eq) and above (le, lt, eq), at most 31 days wide. Allowed fields: id, scheduleId, name, start, end, claimsRequireApproval.
    sort = 'sort_example' # str | Sort expression on any filterable field (e.g. start desc). Defaults to start ascending. (optional)
    page = 1 # int | The starting page for pagination. (optional) (default to 1)
    page_size = 100 # int | The number of items to be returned. Maximum 100. (optional) (default to 100)

    try:
        # List Open Shifts
        api_response = api_instance.scheduling_list_open_shifts(filter, sort=sort, page=page, page_size=page_size)
        print("The response of SchedulingApi->scheduling_list_open_shifts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_list_open_shifts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **filter** | **str**| OData v4 filter expression. Required: a date window on start or end, bounded below (ge, gt, eq) and above (le, lt, eq), at most 31 days wide. Allowed fields: id, scheduleId, name, start, end, claimsRequireApproval. | 
 **sort** | **str**| Sort expression on any filterable field (e.g. start desc). Defaults to start ascending. | [optional] 
 **page** | **int**| The starting page for pagination. | [optional] [default to 1]
 **page_size** | **int**| The number of items to be returned. Maximum 100. | [optional] [default to 100]

### Return type

[**SchedulingOpenShiftListResponseV1**](SchedulingOpenShiftListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Open shifts retrieved successfully |  -  |
**422** | Invalid input: unknown filter or sort field, missing or too-wide date window, malformed date, or pageSize above 100 |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_list_schedules**
> SchedulingScheduleListResponseV1 scheduling_list_schedules(filter=filter, sort=sort, page=page, page_size=page_size)

List Schedules

Retrieves a paginated list of all schedules for the company. Supports optional OData-style filtering and sorting.

OAuth Scopes: scheduling:schedules, time_tracking

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_schedule_list_response_v1 import SchedulingScheduleListResponseV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    filter = 'filter_example' # str | OData filter expression applied to schedules. Supported operators: `eq` (equals, use `eq null` to match NULL), `ne` (not equals, use `ne null` to match NOT NULL), `lt` (less than), `le` (less than or equal), `gt` (greater than), `ge` (greater than or equal), `in` (value in list), `and` (combine clauses). Not supported: `or`, `not`, parenthesized grouping. Filterable fields: `id`, `name`, `locationId`, `timezone`, `startOfWeek`, `earlyClockInThreshold`, `lateClockInThreshold`, `earlyClockOutThreshold`, `lateClockOutThreshold`, `createdAt`, `updatedAt`, `deletedAt`. Examples: `name eq 'Default Schedule'`, `deletedAt eq null`, `name eq 'Default Schedule' and locationId in (1, 2)`. (optional)
    sort = 'sort_example' # str | Sorting options. Supported sorts are: name, locationId, timezone, startOfWeek, earlyClockInThreshold, lateClockInThreshold, earlyClockOutThreshold, lateClockOutThreshold, createdAt, updatedAt, deletedAt (optional)
    page = 1 # int | The starting page for pagination (optional) (default to 1)
    page_size = 100 # int | The number of items to be returned (optional) (default to 100)

    try:
        # List Schedules
        api_response = api_instance.scheduling_list_schedules(filter=filter, sort=sort, page=page, page_size=page_size)
        print("The response of SchedulingApi->scheduling_list_schedules:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_list_schedules: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **filter** | **str**| OData filter expression applied to schedules. Supported operators: &#x60;eq&#x60; (equals, use &#x60;eq null&#x60; to match NULL), &#x60;ne&#x60; (not equals, use &#x60;ne null&#x60; to match NOT NULL), &#x60;lt&#x60; (less than), &#x60;le&#x60; (less than or equal), &#x60;gt&#x60; (greater than), &#x60;ge&#x60; (greater than or equal), &#x60;in&#x60; (value in list), &#x60;and&#x60; (combine clauses). Not supported: &#x60;or&#x60;, &#x60;not&#x60;, parenthesized grouping. Filterable fields: &#x60;id&#x60;, &#x60;name&#x60;, &#x60;locationId&#x60;, &#x60;timezone&#x60;, &#x60;startOfWeek&#x60;, &#x60;earlyClockInThreshold&#x60;, &#x60;lateClockInThreshold&#x60;, &#x60;earlyClockOutThreshold&#x60;, &#x60;lateClockOutThreshold&#x60;, &#x60;createdAt&#x60;, &#x60;updatedAt&#x60;, &#x60;deletedAt&#x60;. Examples: &#x60;name eq &#39;Default Schedule&#39;&#x60;, &#x60;deletedAt eq null&#x60;, &#x60;name eq &#39;Default Schedule&#39; and locationId in (1, 2)&#x60;. | [optional] 
 **sort** | **str**| Sorting options. Supported sorts are: name, locationId, timezone, startOfWeek, earlyClockInThreshold, lateClockInThreshold, earlyClockOutThreshold, lateClockOutThreshold, createdAt, updatedAt, deletedAt | [optional] 
 **page** | **int**| The starting page for pagination | [optional] [default to 1]
 **page_size** | **int**| The number of items to be returned | [optional] [default to 100]

### Return type

[**SchedulingScheduleListResponseV1**](SchedulingScheduleListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of schedules |  -  |
**400** | Bad request - invalid filter, sort, or pagination parameters. |  -  |
**403** | Forbidden - insufficient permissions. |  -  |
**422** | Unprocessable entity - invalid filter or sort syntax. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_list_shift_assessments**
> SchedulingShiftAssessmentListResponseV1 scheduling_list_shift_assessments(filter=filter, sort=sort, page=page, page_size=page_size)

List Shift Assessments

Lists shift assessments matching the given filters. A filter is required and must include at least one of: employeeId, shiftId, or a date filter (eq/gt/ge/lt/le on date). Results are scoped to the assessments the authenticated user may view.

OAuth Scopes: scheduling:shifts

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_shift_assessment_list_response_v1 import SchedulingShiftAssessmentListResponseV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    filter = 'filter_example' # str | OData v4 filter expression. Must include at least one of: employeeId eq {int}, shiftId eq {uuid}, or a date filter (eq/ge/gt/le/lt on date). Allowed fields: employeeId, shiftId, date. (optional)
    sort = 'sort_example' # str | Sort expression (e.g. date desc). (optional)
    page = 1 # int | The starting page for pagination. (optional) (default to 1)
    page_size = 100 # int | The number of items to be returned. Maximum 1000. (optional) (default to 100)

    try:
        # List Shift Assessments
        api_response = api_instance.scheduling_list_shift_assessments(filter=filter, sort=sort, page=page, page_size=page_size)
        print("The response of SchedulingApi->scheduling_list_shift_assessments:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_list_shift_assessments: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **filter** | **str**| OData v4 filter expression. Must include at least one of: employeeId eq {int}, shiftId eq {uuid}, or a date filter (eq/ge/gt/le/lt on date). Allowed fields: employeeId, shiftId, date. | [optional] 
 **sort** | **str**| Sort expression (e.g. date desc). | [optional] 
 **page** | **int**| The starting page for pagination. | [optional] [default to 1]
 **page_size** | **int**| The number of items to be returned. Maximum 1000. | [optional] [default to 100]

### Return type

[**SchedulingShiftAssessmentListResponseV1**](SchedulingShiftAssessmentListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Shift assessments retrieved successfully |  -  |
**400** | Bad request |  -  |
**422** | Invalid input — missing or invalid filter, or pageSize exceeds maximum |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_list_shift_claims**
> SchedulingShiftClaimListResponseV1 scheduling_list_shift_claims(filter=filter, sort=sort, page=page, page_size=page_size)

List Shift Claims

Lists shift claims. Employees see their own claims; managers also see claims on the schedules they manage; scheduling administrators see every claim. Filters are optional, and the same visibility applies whatever filter is passed. Rows carry no evaluation data. Withdrawn and declined claims stay listed. An employee's own pending claims are always listed, whatever the date of the claimed shift, and their closed claims stay listed until that date has passed in the shift's timezone and are absent after; claims on schedules a manager manages are not bounded by date. Results are oldest first unless sorted, and the list is empty while Open Shifts is off.

OAuth Scopes: scheduling:shifts

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_shift_claim_list_response_v1 import SchedulingShiftClaimListResponseV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    filter = 'shiftId in (\'019aa09f-0712-74cb-9186-8ad0eb6038dc\') and status eq \'pending\'' # str | OData v4 filter expression. Allowed fields: id, shiftId, employeeId, status, resolutionReason, createdAt, updatedAt, shiftStart, shiftEnd. shiftStart and shiftEnd are the claimed shift's start and end. They take ISO 8601 date-times, compared in UTC. A date alone is read as midnight UTC; a value with a time must carry an offset (Z or ±HH:MM). They only narrow the results. (optional)
    sort = 'sort_example' # str | Sort expression on any filterable field (e.g. createdAt desc). Defaults to createdAt ascending. (optional)
    page = 1 # int | The starting page for pagination. (optional) (default to 1)
    page_size = 100 # int | The number of items to be returned. Maximum 100. (optional) (default to 100)

    try:
        # List Shift Claims
        api_response = api_instance.scheduling_list_shift_claims(filter=filter, sort=sort, page=page, page_size=page_size)
        print("The response of SchedulingApi->scheduling_list_shift_claims:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_list_shift_claims: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **filter** | **str**| OData v4 filter expression. Allowed fields: id, shiftId, employeeId, status, resolutionReason, createdAt, updatedAt, shiftStart, shiftEnd. shiftStart and shiftEnd are the claimed shift&#39;s start and end. They take ISO 8601 date-times, compared in UTC. A date alone is read as midnight UTC; a value with a time must carry an offset (Z or ±HH:MM). They only narrow the results. | [optional] 
 **sort** | **str**| Sort expression on any filterable field (e.g. createdAt desc). Defaults to createdAt ascending. | [optional] 
 **page** | **int**| The starting page for pagination. | [optional] [default to 1]
 **page_size** | **int**| The number of items to be returned. Maximum 100. | [optional] [default to 100]

### Return type

[**SchedulingShiftClaimListResponseV1**](SchedulingShiftClaimListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Shift claims retrieved successfully |  -  |
**422** | Invalid input: unknown filter or sort field, malformed filter, a page or pageSize that is not an integer, page below 1, or pageSize above 100 |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_list_shifts**
> SchedulingShiftListResponseV1 scheduling_list_shifts(ids=ids, start=start, end=end, employee_ids=employee_ids, schedule_ids=schedule_ids, statuses=statuses, page=page, page_size=page_size)

List Shifts

Lists shifts matching the given filters. Either provide `ids` (ignores all other filters) or provide `start`, `end`, and at least one of `employeeIds` or `scheduleIds`. The time window must be no longer than 1 month. Defaults to returning planned and published shifts.

OAuth Scopes: scheduling:shifts, time_tracking

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_shift_list_response_v1 import SchedulingShiftListResponseV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    ids = ['ids_example'] # List[str] | Filter by shift IDs, as either a comma-separated string (e.g. id1,id2) or an array. If provided, other filters are ignored. (optional)
    start = '2013-10-20T19:20:30+01:00' # datetime | Start datetime for the shift window (ISO-8601 datetime string). Required if ids not provided. (optional)
    end = '2013-10-20T19:20:30+01:00' # datetime | End datetime for the shift window (ISO-8601 datetime string). Required if ids not provided. (optional)
    employee_ids = ['employee_ids_example'] # List[str] | Filter by employee IDs, as either a comma-separated string (e.g. 10,20) or an array. Use the string \"null\" as a value to include unassigned shifts (e.g. employeeIds=10,null). (optional)
    schedule_ids = ['schedule_ids_example'] # List[str] | Filter by schedule IDs, as either a comma-separated string (e.g. id1,id2) or an array. (optional)
    statuses = ["planned","published"] # List[str] | Filter by shift statuses, as either a comma-separated string (e.g. planned,published) or an array. (optional) (default to ["planned","published"])
    page = 1 # int | The starting page for pagination. (optional) (default to 1)
    page_size = 1000 # int | The number of items to be returned. (optional) (default to 1000)

    try:
        # List Shifts
        api_response = api_instance.scheduling_list_shifts(ids=ids, start=start, end=end, employee_ids=employee_ids, schedule_ids=schedule_ids, statuses=statuses, page=page, page_size=page_size)
        print("The response of SchedulingApi->scheduling_list_shifts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_list_shifts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ids** | [**List[str]**](str.md)| Filter by shift IDs, as either a comma-separated string (e.g. id1,id2) or an array. If provided, other filters are ignored. | [optional] 
 **start** | **datetime**| Start datetime for the shift window (ISO-8601 datetime string). Required if ids not provided. | [optional] 
 **end** | **datetime**| End datetime for the shift window (ISO-8601 datetime string). Required if ids not provided. | [optional] 
 **employee_ids** | [**List[str]**](str.md)| Filter by employee IDs, as either a comma-separated string (e.g. 10,20) or an array. Use the string \&quot;null\&quot; as a value to include unassigned shifts (e.g. employeeIds&#x3D;10,null). | [optional] 
 **schedule_ids** | [**List[str]**](str.md)| Filter by schedule IDs, as either a comma-separated string (e.g. id1,id2) or an array. | [optional] 
 **statuses** | [**List[str]**](str.md)| Filter by shift statuses, as either a comma-separated string (e.g. planned,published) or an array. | [optional] [default to [&quot;planned&quot;,&quot;published&quot;]]
 **page** | **int**| The starting page for pagination. | [optional] [default to 1]
 **page_size** | **int**| The number of items to be returned. | [optional] [default to 1000]

### Return type

[**SchedulingShiftListResponseV1**](SchedulingShiftListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Shifts retrieved successfully |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**422** | Invalid input |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_list_timezones**
> SchedulingTimezoneListResponseV1 scheduling_list_timezones(filter=filter, sort=sort, page=page, page_size=page_size)

List Timezones

Returns a paginated list of timezones available for use when creating or editing schedules. Supports OData-style filtering on the `name` field.

OAuth Scopes: scheduling:schedules, time_tracking

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_timezone_list_response_v1 import SchedulingTimezoneListResponseV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    filter = 'filter_example' # str | OData filter expression applied to the `name` field. Supported operators: `eq` (exact match), `ne` (exclude), `and` (combine clauses). Supported string functions: `contains`, `startswith`, `endswith` (all case-insensitive). Not supported: `or`, `not`, parenthesized grouping. Examples: `name eq 'America/Denver'`, `name ne 'UTC'`, `contains(name, 'America')`, `startswith(name, 'US/')`, `endswith(name, 'York')`. (optional)
    sort = 'sort_example' # str | Sorting options. Supported sort fields: `name` (alphabetical), `offset` (numeric UTC offset). Example: `name asc` or `offset desc` (optional)
    page = 1 # int | The starting page for pagination. Defaults to 1. (optional) (default to 1)
    page_size = 100 # int | The number of items to be returned. Defaults to 100. (optional) (default to 100)

    try:
        # List Timezones
        api_response = api_instance.scheduling_list_timezones(filter=filter, sort=sort, page=page, page_size=page_size)
        print("The response of SchedulingApi->scheduling_list_timezones:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_list_timezones: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **filter** | **str**| OData filter expression applied to the &#x60;name&#x60; field. Supported operators: &#x60;eq&#x60; (exact match), &#x60;ne&#x60; (exclude), &#x60;and&#x60; (combine clauses). Supported string functions: &#x60;contains&#x60;, &#x60;startswith&#x60;, &#x60;endswith&#x60; (all case-insensitive). Not supported: &#x60;or&#x60;, &#x60;not&#x60;, parenthesized grouping. Examples: &#x60;name eq &#39;America/Denver&#39;&#x60;, &#x60;name ne &#39;UTC&#39;&#x60;, &#x60;contains(name, &#39;America&#39;)&#x60;, &#x60;startswith(name, &#39;US/&#39;)&#x60;, &#x60;endswith(name, &#39;York&#39;)&#x60;. | [optional] 
 **sort** | **str**| Sorting options. Supported sort fields: &#x60;name&#x60; (alphabetical), &#x60;offset&#x60; (numeric UTC offset). Example: &#x60;name asc&#x60; or &#x60;offset desc&#x60; | [optional] 
 **page** | **int**| The starting page for pagination. Defaults to 1. | [optional] [default to 1]
 **page_size** | **int**| The number of items to be returned. Defaults to 100. | [optional] [default to 100]

### Return type

[**SchedulingTimezoneListResponseV1**](SchedulingTimezoneListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A paginated list of timezones. |  -  |
**403** | Forbidden - insufficient permissions. |  -  |
**422** | Unprocessable entity - invalid filter or pagination parameters. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_publish_shifts**
> SchedulingPublishShiftsResultV1 scheduling_publish_shifts(scheduling_publish_shifts_request)

Publish Shifts

Publishes one or more planned shifts, making them visible to employees. A shift that cannot be published, such as one with a scheduling conflict or one with no one assigned and claiming off, is skipped and reported as a failure with a reason. Returns 200 if all shifts succeed, 207 if some shifts failed, or 409 if all shifts failed.

OAuth Scopes: scheduling:shifts.write, time_tracking.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_publish_shifts_request import SchedulingPublishShiftsRequest
from bamboohr_sdk.models.scheduling_publish_shifts_result_v1 import SchedulingPublishShiftsResultV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    scheduling_publish_shifts_request = bamboohr_sdk.SchedulingPublishShiftsRequest() # SchedulingPublishShiftsRequest | 

    try:
        # Publish Shifts
        api_response = api_instance.scheduling_publish_shifts(scheduling_publish_shifts_request)
        print("The response of SchedulingApi->scheduling_publish_shifts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_publish_shifts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scheduling_publish_shifts_request** | [**SchedulingPublishShiftsRequest**](SchedulingPublishShiftsRequest.md)|  | 

### Return type

[**SchedulingPublishShiftsResultV1**](SchedulingPublishShiftsResultV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | All shifts published successfully |  -  |
**207** | Some shifts published successfully, but one or more failed |  -  |
**409** | All shifts failed to publish |  -  |
**403** | Forbidden - user does not have permission |  -  |
**422** | Invalid request data |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_update_schedule**
> SchedulingScheduleV1 scheduling_update_schedule(id, scheduling_update_schedule_request_v1)

Update Schedule

Partially updates an existing schedule by its UUID. Fields not provided retain their existing values.

OAuth Scopes: scheduling:schedules.write, time_tracking.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_schedule_v1 import SchedulingScheduleV1
from bamboohr_sdk.models.scheduling_update_schedule_request_v1 import SchedulingUpdateScheduleRequestV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    id = 'id_example' # str | The schedule UUID
    scheduling_update_schedule_request_v1 = bamboohr_sdk.SchedulingUpdateScheduleRequestV1() # SchedulingUpdateScheduleRequestV1 | 

    try:
        # Update Schedule
        api_response = api_instance.scheduling_update_schedule(id, scheduling_update_schedule_request_v1)
        print("The response of SchedulingApi->scheduling_update_schedule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_update_schedule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The schedule UUID | 
 **scheduling_update_schedule_request_v1** | [**SchedulingUpdateScheduleRequestV1**](SchedulingUpdateScheduleRequestV1.md)|  | 

### Return type

[**SchedulingScheduleV1**](SchedulingScheduleV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Schedule updated successfully |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**404** | Schedule not found. |  -  |
**422** | Unprocessable entity - validation failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_update_shift**
> SchedulingSchedulingShiftV1 scheduling_update_shift(id, scheduling_update_scheduling_shift_request_v1)

Update Shift

Updates a shift by its UUID. Fields not provided will retain their existing values. For published shifts, changes are not applied directly — they are stored as pending (`unpublishedChanges`) and take effect when the shift is published. `recurrenceEditOption` is required when the shift already has recurrence settings; ALL and FUTURE edits propagate to published sibling occurrences the same way, staging changes rather than applying them immediately. Sibling shifts may be permanently removed if they no longer conform to changed recurrence fields. If `updatedAt` is provided and no longer matches the stored value, the update is rejected with 409.

OAuth Scopes: scheduling:shifts.write, time_tracking.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_scheduling_shift_v1 import SchedulingSchedulingShiftV1
from bamboohr_sdk.models.scheduling_update_scheduling_shift_request_v1 import SchedulingUpdateSchedulingShiftRequestV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    id = 'id_example' # str | The shift uuid
    scheduling_update_scheduling_shift_request_v1 = bamboohr_sdk.SchedulingUpdateSchedulingShiftRequestV1() # SchedulingUpdateSchedulingShiftRequestV1 | 

    try:
        # Update Shift
        api_response = api_instance.scheduling_update_shift(id, scheduling_update_scheduling_shift_request_v1)
        print("The response of SchedulingApi->scheduling_update_shift:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_update_shift: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The shift uuid | 
 **scheduling_update_scheduling_shift_request_v1** | [**SchedulingUpdateSchedulingShiftRequestV1**](SchedulingUpdateSchedulingShiftRequestV1.md)|  | 

### Return type

[**SchedulingSchedulingShiftV1**](SchedulingSchedulingShiftV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully updated a shift |  -  |
**403** | Forbidden - user does not have permission |  -  |
**404** | Not Found - shift not found. |  -  |
**409** | Conflict - the shift was updated since the client&#39;s &#x60;updatedAt&#x60; was read |  -  |
**422** | Invalid request data |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scheduling_withdraw_shift_claim**
> SchedulingSchedulingShiftClaimV1 scheduling_withdraw_shift_claim(claim_id)

Withdraw a Shift Claim

The claiming employee withdraws their own pending claim. The claim stays listed as `withdrawn`, and claiming the shift again creates a new claim. A claim the caller cannot see answers `404` exactly as a claim that does not exist. A manager who can see a claim they do not own gets `403`. Withdrawing works on a shift that has already started. Withdrawing fails with `open_shifts_disabled` while Open Shifts is off.

OAuth Scopes: scheduling:shifts.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.scheduling_scheduling_shift_claim_v1 import SchedulingSchedulingShiftClaimV1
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

# Configure HTTP basic authorization: basic
configuration = bamboohr_sdk.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.SchedulingApi(api_client)
    claim_id = 'claim_id_example' # str | The ID of the claim to withdraw.

    try:
        # Withdraw a Shift Claim
        api_response = api_instance.scheduling_withdraw_shift_claim(claim_id)
        print("The response of SchedulingApi->scheduling_withdraw_shift_claim:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SchedulingApi->scheduling_withdraw_shift_claim: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **claim_id** | **str**| The ID of the claim to withdraw. | 

### Return type

[**SchedulingSchedulingShiftClaimV1**](SchedulingSchedulingShiftClaimV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The claim was withdrawn. |  -  |
**403** | Forbidden. The caller can see the claim but it is not theirs, the caller is previewing as another user, or Open Shifts is off (&#x60;open_shifts_disabled&#x60;). |  -  |
**404** | No claim with that ID is visible to the caller (&#x60;invalid_shift_claim_id&#x60;), or the claim&#39;s shift was deleted (&#x60;invalid_shift_id&#x60;). |  -  |
**409** | The claim is no longer pending (&#x60;shift_claim_not_pending&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

