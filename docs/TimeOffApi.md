# bamboohr_sdk.TimeOffApi

All URIs are relative to *https://companySubDomain.bamboohr.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**adjust_time_off_balance**](TimeOffApi.md#adjust_time_off_balance) | **PUT** /api/v1/employees/{employeeId}/time_off/balance_adjustment | Adjust Time Off Balance
[**assign_employee_time_off_policy**](TimeOffApi.md#assign_employee_time_off_policy) | **POST** /api/v1/employees/{employeeId}/time-off/policies | Assign Employee Time Off Policy
[**assign_time_off_policies_v1**](TimeOffApi.md#assign_time_off_policies_v1) | **PUT** /api/v1/employees/{employeeId}/time_off/policies | Assign Time Off Policies (v1)
[**assign_time_off_policies_v11**](TimeOffApi.md#assign_time_off_policies_v11) | **PUT** /api/v1_1/employees/{employeeId}/time_off/policies | Assign Time Off Policies (v1.1)
[**bulk_unassign_employee_time_off_policies**](TimeOffApi.md#bulk_unassign_employee_time_off_policies) | **POST** /api/v1/time-off/policy-assignments/bulk-delete | Bulk Unassign Employee Time Off Policies
[**create_time_off_category**](TimeOffApi.md#create_time_off_category) | **POST** /api/v1/time-off/categories | Create Time Off Category
[**create_time_off_history**](TimeOffApi.md#create_time_off_history) | **PUT** /api/v1/employees/{employeeId}/time_off/history | Create Time Off History Item
[**create_time_off_policy**](TimeOffApi.md#create_time_off_policy) | **POST** /api/v1/time-off/policies | Create Time Off Policy
[**create_time_off_request**](TimeOffApi.md#create_time_off_request) | **PUT** /api/v1/employees/{employeeId}/time_off/request | Create Time Off Request
[**create_time_off_request_approval**](TimeOffApi.md#create_time_off_request_approval) | **POST** /api/v1/time-off/requests/{id}/approvals | Approve Time Off Request
[**create_time_off_request_cancellation**](TimeOffApi.md#create_time_off_request_cancellation) | **POST** /api/v1/time-off/requests/{id}/cancellations | Cancel Time Off Request
[**create_time_off_request_comment**](TimeOffApi.md#create_time_off_request_comment) | **POST** /api/v1/time-off/requests/{id}/comments | Create Time Off Request Comment
[**create_time_off_request_denial**](TimeOffApi.md#create_time_off_request_denial) | **POST** /api/v1/time-off/requests/{id}/denials | Deny Time Off Request
[**create_time_off_request_v1**](TimeOffApi.md#create_time_off_request_v1) | **POST** /api/v1/time-off/requests | Create Time Off Request
[**delete_time_off_category**](TimeOffApi.md#delete_time_off_category) | **DELETE** /api/v1/time-off/categories/{id} | Delete Time Off Category
[**delete_time_off_policy**](TimeOffApi.md#delete_time_off_policy) | **DELETE** /api/v1/time-off/policies/{id} | Delete Time Off Policy
[**get_time_off_balance**](TimeOffApi.md#get_time_off_balance) | **GET** /api/v1/employees/{employeeId}/time_off/calculator | Get Time Off Balance
[**get_time_off_category**](TimeOffApi.md#get_time_off_category) | **GET** /api/v1/time-off/categories/{id} | Get Time Off Category
[**get_time_off_policy**](TimeOffApi.md#get_time_off_policy) | **GET** /api/v1/time-off/policies/{id} | Get Time Off Policy
[**get_time_off_request**](TimeOffApi.md#get_time_off_request) | **GET** /api/v1/time-off/requests/{id} | Get Time Off Request
[**list_employee_time_off_policies**](TimeOffApi.md#list_employee_time_off_policies) | **GET** /api/v1/employees/{employeeId}/time-off/policies | List Employee Time Off Policies
[**list_employee_time_off_policies_v1**](TimeOffApi.md#list_employee_time_off_policies_v1) | **GET** /api/v1/employees/{employeeId}/time_off/policies | List Employee Time Off Policies (v1)
[**list_employee_time_off_policies_v11**](TimeOffApi.md#list_employee_time_off_policies_v11) | **GET** /api/v1_1/employees/{employeeId}/time_off/policies | List Employee Time Off Policies (v1.1)
[**list_time_off_policies**](TimeOffApi.md#list_time_off_policies) | **GET** /api/v1/meta/time_off/policies | List Time Off Policies
[**list_time_off_policies_v1**](TimeOffApi.md#list_time_off_policies_v1) | **GET** /api/v1/time-off/policies | List Time Off Policies
[**list_time_off_policy_versions**](TimeOffApi.md#list_time_off_policy_versions) | **GET** /api/v1/time-off/policies/{id}/versions | List Time Off Policy Versions
[**list_time_off_request_comments**](TimeOffApi.md#list_time_off_request_comments) | **GET** /api/v1/time-off/requests/{id}/comments | List Time Off Request Comments
[**list_time_off_requests**](TimeOffApi.md#list_time_off_requests) | **GET** /api/v1/time_off/requests | List Time Off Requests
[**list_time_off_requests_v1**](TimeOffApi.md#list_time_off_requests_v1) | **GET** /api/v1/time-off/requests | List Time Off Requests
[**list_time_off_types**](TimeOffApi.md#list_time_off_types) | **GET** /api/v1/meta/time_off/types | List Time Off Types
[**list_whos_out**](TimeOffApi.md#list_whos_out) | **GET** /api/v1/time_off/whos_out | List Who’s Out
[**list_whos_out_v1**](TimeOffApi.md#list_whos_out_v1) | **GET** /api/v1/whos-out | List Who&#39;s Out
[**unassign_employee_time_off_policy**](TimeOffApi.md#unassign_employee_time_off_policy) | **DELETE** /api/v1/employees/{employeeId}/time-off/policies/{assignmentId} | Unassign Employee Time Off Policy
[**update_employee_time_off_policy_assignment**](TimeOffApi.md#update_employee_time_off_policy_assignment) | **PATCH** /api/v1/employees/{employeeId}/time-off/policies/{assignmentId} | Update Employee Time Off Policy Assignment
[**update_time_off_category**](TimeOffApi.md#update_time_off_category) | **PATCH** /api/v1/time-off/categories/{id} | Update Time Off Category
[**update_time_off_policy**](TimeOffApi.md#update_time_off_policy) | **PATCH** /api/v1/time-off/policies/{id} | Update Time Off Policy
[**update_time_off_request**](TimeOffApi.md#update_time_off_request) | **PATCH** /api/v1/time-off/requests/{id} | Update Time Off Request
[**update_time_off_request_status**](TimeOffApi.md#update_time_off_request_status) | **PUT** /api/v1/time_off/requests/{requestId}/status | Update Time Off Request Status


# **adjust_time_off_balance**
> adjust_time_off_balance(employee_id, adjust_time_off_balance)

Adjust Time Off Balance

Creates a balance adjustment for an employee's time off type. The adjustment is recorded as an override history item. Cannot adjust balances for discretionary (unlimited) time off types.

OAuth Scopes: time_off.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.adjust_time_off_balance import AdjustTimeOffBalance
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 56 # int | The internal employee ID.
    adjust_time_off_balance = bamboohr_sdk.AdjustTimeOffBalance() # AdjustTimeOffBalance | 

    try:
        # Adjust Time Off Balance
        api_instance.adjust_time_off_balance(employee_id, adjust_time_off_balance)
    except Exception as e:
        print("Exception when calling TimeOffApi->adjust_time_off_balance: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **int**| The internal employee ID. | 
 **adjust_time_off_balance** | [**AdjustTimeOffBalance**](AdjustTimeOffBalance.md)|  | 

### Return type

void (empty response body)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json, application/xml
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The balance adjustment has been created. |  -  |
**400** | Empty or malformed JSON/XML, an invalid date format, an invalid time off type, an invalid override amount, or an attempt to adjust a discretionary time off type. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |
**403** | Insufficient permissions to perform this action. |  -  |
**404** | Employee not found. |  -  |
**503** | Service unavailable due to a database error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **assign_employee_time_off_policy**
> EmployeeTimeOffPolicyAssignmentWithSupersededV1 assign_employee_time_off_policy(employee_id, employee_time_off_create_policy_assignment_v1)

Assign Employee Time Off Policy

Assigns a time off policy to an employee, effective from `effectiveDate`. An employee holds at most one assignment per time off category at any point in time, and this call keeps that true rather than refusing: an assignment in the same category that is in force on `effectiveDate` is end-dated to the day before, and any assignment in that category starting on or after `effectiveDate`, scheduled or already in effect, is archived: it is no longer in effect for any date and is kept as history. Neither is an error: both changed assignments are returned in the response's `supersededAssignments`, the end-dated one with its new `endDate` and status `ACTIVE`, the archived ones with status `ARCHIVED`. A subsequent `GET` of the employee's policies shows the end-dated assignment; archived assignments are not listed anywhere else, so this response is the one place a caller sees them. The one conflict is assigning the policy the employee already holds with the same `effectiveDate`, which would change nothing and returns `409`; that applies to any active assignment on that policy and date, scheduled or already ended, not only the one in force today. `effectiveDate` is required for every policy type and must not precede the employee's hire date. `endDate` is not accepted: new assignments are always open ended, and are ended later by unassigning or by a successor assignment. Accruals for the category are recalculated from the effective date.

OAuth Scopes: time_off:policies.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.employee_time_off_create_policy_assignment_v1 import EmployeeTimeOffCreatePolicyAssignmentV1
from bamboohr_sdk.models.employee_time_off_policy_assignment_with_superseded_v1 import EmployeeTimeOffPolicyAssignmentWithSupersededV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 56 # int | The employee ID.
    employee_time_off_create_policy_assignment_v1 = bamboohr_sdk.EmployeeTimeOffCreatePolicyAssignmentV1() # EmployeeTimeOffCreatePolicyAssignmentV1 | 

    try:
        # Assign Employee Time Off Policy
        api_response = api_instance.assign_employee_time_off_policy(employee_id, employee_time_off_create_policy_assignment_v1)
        print("The response of TimeOffApi->assign_employee_time_off_policy:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->assign_employee_time_off_policy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **int**| The employee ID. | 
 **employee_time_off_create_policy_assignment_v1** | [**EmployeeTimeOffCreatePolicyAssignmentV1**](EmployeeTimeOffCreatePolicyAssignmentV1.md)|  | 

### Return type

[**EmployeeTimeOffPolicyAssignmentWithSupersededV1**](EmployeeTimeOffPolicyAssignmentWithSupersededV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The created assignment, with &#x60;supersededAssignments&#x60; listing every assignment in the same category the write end-dated or archived (empty when nothing collided). |  -  |
**400** | Malformed request body. |  -  |
**401** | Unauthorized. The credentials are missing or invalid. |  -  |
**403** | Forbidden. The authenticated user may not manage this employee&#39;s time off policy assignments. |  -  |
**404** | Employee or policy not found. A deleted policy is reported as not found. |  -  |
**409** | The employee already holds this policy with the same effective date, so there is nothing to change. |  -  |
**422** | Invalid request data. &#x60;fields&#x60; names the offending property: a missing, non-integer or non-positive &#x60;policyId&#x60;, a missing or malformed &#x60;effectiveDate&#x60;, an &#x60;effectiveDate&#x60; before the employee&#39;s hire date or an employee with no hire date (both reported on &#x60;effectiveDate&#x60;), an &#x60;endDate&#x60; in the body, or a category managed by an employer of record (reported on &#x60;policyId&#x60;). |  -  |
**500** | The assignment was written but could not be read back. The assignment exists and a &#x60;GET&#x60; of the employee&#39;s policies shows it; retrying the same request returns &#x60;409&#x60;. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **assign_time_off_policies_v1**
> List[AssignedTimeOffPolicy] assign_time_off_policies_v1(employee_id, assign_time_off_policies_v1_request_inner)

Assign Time Off Policies (v1)

Deprecated. Use **Assign Time Off Policies (v1.1)** instead (`assign-time-off-policies-v1_1`). Assigns time off policies to an employee with accruals starting on the specified date. A null start date removes the existing assignment. On success, returns the current list of assigned policies.

OAuth Scopes: time_off.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.assign_time_off_policies_v1_request_inner import AssignTimeOffPoliciesV1RequestInner
from bamboohr_sdk.models.assigned_time_off_policy import AssignedTimeOffPolicy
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 56 # int | The internal employee ID of the employee whose time off policies are being assigned.
    assign_time_off_policies_v1_request_inner = [bamboohr_sdk.AssignTimeOffPoliciesV1RequestInner()] # List[AssignTimeOffPoliciesV1RequestInner] | 

    try:
        # Assign Time Off Policies (v1)
        api_response = api_instance.assign_time_off_policies_v1(employee_id, assign_time_off_policies_v1_request_inner)
        print("The response of TimeOffApi->assign_time_off_policies_v1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->assign_time_off_policies_v1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **int**| The internal employee ID of the employee whose time off policies are being assigned. | 
 **assign_time_off_policies_v1_request_inner** | [**List[AssignTimeOffPoliciesV1RequestInner]**](AssignTimeOffPoliciesV1RequestInner.md)|  | 

### Return type

[**List[AssignedTimeOffPolicy]**](AssignedTimeOffPolicy.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The current list of assigned policies for the employee. |  -  |
**400** | Invalid request. Possible causes: employee not found, missing hire date, malformed JSON, missing timeOffPolicyId, or a policy is already assigned for the time off type. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |
**403** | Insufficient permissions to assign time off policies. |  -  |
**422** | Unprocessable entity. The operation is not allowed for this employee, for example because of EOR restrictions. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **assign_time_off_policies_v11**
> List[AssignedTimeOffPolicyV11] assign_time_off_policies_v11(employee_id, assign_time_off_policies_v11_request_inner)

Assign Time Off Policies (v1.1)

Assigns time off policies to an employee with accruals starting on the specified date. On success, returns the current list of assigned policies including manual and unlimited policy types.

OAuth Scopes: time_off.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.assign_time_off_policies_v11_request_inner import AssignTimeOffPoliciesV11RequestInner
from bamboohr_sdk.models.assigned_time_off_policy_v11 import AssignedTimeOffPolicyV11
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 56 # int | The internal employee ID of the employee whose time off policies are being assigned.
    assign_time_off_policies_v11_request_inner = [bamboohr_sdk.AssignTimeOffPoliciesV11RequestInner()] # List[AssignTimeOffPoliciesV11RequestInner] | 

    try:
        # Assign Time Off Policies (v1.1)
        api_response = api_instance.assign_time_off_policies_v11(employee_id, assign_time_off_policies_v11_request_inner)
        print("The response of TimeOffApi->assign_time_off_policies_v11:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->assign_time_off_policies_v11: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **int**| The internal employee ID of the employee whose time off policies are being assigned. | 
 **assign_time_off_policies_v11_request_inner** | [**List[AssignTimeOffPoliciesV11RequestInner]**](AssignTimeOffPoliciesV11RequestInner.md)|  | 

### Return type

[**List[AssignedTimeOffPolicyV11]**](AssignedTimeOffPolicyV11.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The current list of assigned policies for the employee, including manual and unlimited types. |  -  |
**400** | Invalid request. Possible causes: malformed JSON, missing required fields, missing hire date, or duplicate policy type. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |
**403** | Insufficient permissions to assign time off policies. |  -  |
**422** | Unprocessable entity. The operation is not allowed for this employee, such as an employer of record or a contractor time off policy. |  -  |
**500** | Internal server error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **bulk_unassign_employee_time_off_policies**
> EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1 bulk_unassign_employee_time_off_policies(employee_time_off_bulk_unassign_policy_assignment_v1, atomic=atomic)

Bulk Unassign Employee Time Off Policies

Unassigns up to 100 time off policy assignments, across one or more employees, in one synchronous call. Use this to unassign several assignments at once. For a single assignment, use Unassign Employee Time Off Policy (`unassign-employee-time-off-policy`) instead. Each record behaves as `unassign-employee-time-off-policy` does: the assignment stops being current as of today in the company's time zone, or as of its own effective date when that is later; nothing is deleted, and historical balances and time off requests are kept.

Take each `assignmentId` and internal employee ID from the `id` and `employeeId` of List Employee Time Off Policies (`list-employee-time-off-policies`). Do not use Employee # (`employeeNumber`); it may target a different employee.

An `assignmentId` that is unknown, belongs to a different employee, or is no longer the employee's current assignment for its policy succeeds and changes nothing. Every record is checked before anything is written, then every record that passed is unassigned in one transaction. A record fails with the status and code the single unassign returns for it: `404` when the employee does not exist, `403` when the authenticated user may not manage that employee's policy assignments or edit the category of an accruing policy, and `422` when it would remove a contractor from the Time Off Notice policy. Permission failures are reported per record, never as a request-level `403`.

Returns `200` when every record succeeded, `207` when some failed and the rest were unassigned, and `422` when nothing was unassigned. With `atomic=true`, one failed record aborts the batch; only the failed records appear in `errors`, so `totalProcessed` plus `failed` can be less than `totalRequested`.

OAuth Scopes: time_off:policies.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.employee_time_off_bulk_unassign_policy_assignment_v1 import EmployeeTimeOffBulkUnassignPolicyAssignmentV1
from bamboohr_sdk.models.employee_time_off_bulk_unassign_policy_assignments_response_v1 import EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_time_off_bulk_unassign_policy_assignment_v1 = [bamboohr_sdk.EmployeeTimeOffBulkUnassignPolicyAssignmentV1()] # List[EmployeeTimeOffBulkUnassignPolicyAssignmentV1] | 
    atomic = False # bool | When true, one failed record means nothing is unassigned and the response is `422`. When false, the records that pass are unassigned and the failures are reported per record. Accepted values: true/false, 1/0, yes/no, on/off. (optional) (default to False)

    try:
        # Bulk Unassign Employee Time Off Policies
        api_response = api_instance.bulk_unassign_employee_time_off_policies(employee_time_off_bulk_unassign_policy_assignment_v1, atomic=atomic)
        print("The response of TimeOffApi->bulk_unassign_employee_time_off_policies:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->bulk_unassign_employee_time_off_policies: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_time_off_bulk_unassign_policy_assignment_v1** | [**List[EmployeeTimeOffBulkUnassignPolicyAssignmentV1]**](EmployeeTimeOffBulkUnassignPolicyAssignmentV1.md)|  | 
 **atomic** | **bool**| When true, one failed record means nothing is unassigned and the response is &#x60;422&#x60;. When false, the records that pass are unassigned and the failures are reported per record. Accepted values: true/false, 1/0, yes/no, on/off. | [optional] [default to False]

### Return type

[**EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1**](EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Every record succeeded. |  -  |
**207** | Some records failed and the others were unassigned. Each failure carries its &#x60;recordIndex&#x60;, the record&#39;s zero-based position in the request body. |  -  |
**400** | The body is not a JSON array of objects, or a record&#39;s &#x60;employeeId&#x60; or &#x60;assignmentId&#x60; is missing or not an integer. Nothing was unassigned. |  -  |
**401** | Unauthorized. The credentials are missing or invalid. |  -  |
**403** | Forbidden. The credentials lack the scope this endpoint requires. When the authenticated user may not manage one employee&#39;s assignments, that record fails with &#x60;403&#x60; in &#x60;errors&#x60; instead. |  -  |
**422** | Nothing was unassigned. No records, more than 100, or an invalid &#x60;atomic&#x60; returns a problem body (&#x60;application/problem+json&#x60;). Every record failing, or an &#x60;atomic&#x60; request with a failed record, returns the bulk envelope (&#x60;application/json&#x60;) with status &#x60;failed&#x60; and an empty &#x60;records&#x60;. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_time_off_category**
> TimeOffCategoryV1 create_time_off_category(time_off_create_category_v1)

Create Time Off Category

Creates a time off category. Category names are unique among all of the company's categories, including disabled and deleted ones; a name collision returns a 409 that identifies the conflicting category so the caller can resolve it (for example by choosing a different name).

OAuth Scopes: time_off:categories.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_category_v1 import TimeOffCategoryV1
from bamboohr_sdk.models.time_off_create_category_v1 import TimeOffCreateCategoryV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    time_off_create_category_v1 = bamboohr_sdk.TimeOffCreateCategoryV1() # TimeOffCreateCategoryV1 | 

    try:
        # Create Time Off Category
        api_response = api_instance.create_time_off_category(time_off_create_category_v1)
        print("The response of TimeOffApi->create_time_off_category:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->create_time_off_category: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **time_off_create_category_v1** | [**TimeOffCreateCategoryV1**](TimeOffCreateCategoryV1.md)|  | 

### Return type

[**TimeOffCategoryV1**](TimeOffCategoryV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The created time off category. |  -  |
**400** | Malformed request body. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller may not manage time off categories. |  -  |
**409** | A time off category (possibly disabled or deleted) already uses the requested name. The response&#39;s conflictingCategory member identifies the category holding it (id, name, enabled, deleted), or is null when it could not be identified. |  -  |
**422** | The request body failed validation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_time_off_history**
> create_time_off_history(employee_id, time_off_history)

Create Time Off History Item

Creates a time off history item for an employee. For `used` type entries, a `timeOffRequestId` referencing an approved request is required. For `override` (balance adjustment) entries via the /history path, provide the `amount` and `timeOffTypeId` directly. The `eventType` defaults based on the URI path when omitted.

OAuth Scopes: time_off.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_history import TimeOffHistory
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 56 # int | The internal employee ID.
    time_off_history = bamboohr_sdk.TimeOffHistory() # TimeOffHistory | 

    try:
        # Create Time Off History Item
        api_instance.create_time_off_history(employee_id, time_off_history)
    except Exception as e:
        print("Exception when calling TimeOffApi->create_time_off_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **int**| The internal employee ID. | 
 **time_off_history** | [**TimeOffHistory**](TimeOffHistory.md)|  | 

### Return type

void (empty response body)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json, application/xml
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The history item has been created. |  -  |
**400** | Empty or malformed JSON/XML, an invalid date format, an invalid event type, an invalid time off request, an invalid time off type, or an invalid override amount. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |
**403** | Invalid permissions to perform this action. |  -  |
**404** | Employee not found. |  -  |
**409** | The time off request already has a history item. |  -  |
**503** | Service unavailable due to a database error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_time_off_policy**
> TimeOffPolicyV1 create_time_off_policy(time_off_create_policy_v1)

Create Time Off Policy

Creates a time off policy. Accruing policies include an inlined initial version with milestones; unlimited and manual policies have no version.

OAuth Scopes: time_off:policies.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_create_policy_v1 import TimeOffCreatePolicyV1
from bamboohr_sdk.models.time_off_policy_v1 import TimeOffPolicyV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    time_off_create_policy_v1 = bamboohr_sdk.TimeOffCreatePolicyV1() # TimeOffCreatePolicyV1 | 

    try:
        # Create Time Off Policy
        api_response = api_instance.create_time_off_policy(time_off_create_policy_v1)
        print("The response of TimeOffApi->create_time_off_policy:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->create_time_off_policy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **time_off_create_policy_v1** | [**TimeOffCreatePolicyV1**](TimeOffCreatePolicyV1.md)|  | 

### Return type

[**TimeOffPolicyV1**](TimeOffPolicyV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The created time off policy, including currentVersion for accruing policies. |  -  |
**400** | Malformed request body. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller may not manage time off policies. |  -  |
**404** | The referenced time off category does not exist. |  -  |
**409** | A policy with the same name already exists in the category. |  -  |
**422** | The request body failed validation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_time_off_request**
> CreatedTimeOffRequest create_time_off_request(employee_id, time_off_request)

Create Time Off Request

Creates a time off request for an employee. The request can be submitted with a status of `approved`, `denied`, or `requested`. Submitting `approved` or `denied` is only honored when the caller is an owner/admin or has view/edit access to the time off type field for the target employee; other callers receive 403. When honored, these statuses record the request directly and suppress approval notifications. Supplying a `previousRequest` ID performs a destructive supersede: the prior request's status is set to `superceded`, all approvals on its workflow are removed and the workflow is marked deleted, and any home-page notifications tied to that workflow are deleted. Accepts both JSON and XML request bodies.

OAuth Scopes: private.mobile, time_off.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.created_time_off_request import CreatedTimeOffRequest
from bamboohr_sdk.models.time_off_request import TimeOffRequest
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 'employee_id_example' # str | The internal employee ID of the employee for whom to create the time off request.
    time_off_request = bamboohr_sdk.TimeOffRequest() # TimeOffRequest | 

    try:
        # Create Time Off Request
        api_response = api_instance.create_time_off_request(employee_id, time_off_request)
        print("The response of TimeOffApi->create_time_off_request:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->create_time_off_request: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **str**| The internal employee ID of the employee for whom to create the time off request. | 
 **time_off_request** | [**TimeOffRequest**](TimeOffRequest.md)|  | 

### Return type

[**CreatedTimeOffRequest**](CreatedTimeOffRequest.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json, application/xml
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Request created. The &#x60;Location&#x60; header contains the URL of the new request. When &#x60;Accept: application/json&#x60; is set, the response body contains the full created request — use the &#x60;id&#x60; field to chain follow-up operations (e.g. approve, cancel, supersede) without a separate lookup. |  -  |
**400** | Malformed JSON or XML, an invalid time off type, an invalid previous request ID, or other invalid request data. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |
**403** | Forbidden. The caller does not have permission to create or record this request for the employee, time off type, or requested status. |  -  |
**404** | Employee not found. |  -  |
**422** | Unprocessable entity. Returned when a remote/EOR time off request cannot be created for the requested action. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_time_off_request_approval**
> TimeOffRequestV1 create_time_off_request_approval(id, return_actions=return_actions, time_off_create_approval_v1=time_off_create_approval_v1)

Approve Time Off Request

Approves a time off request. Completes the caller's step in the approval chain, or every remaining step when `bypass` is true. Returns the updated time off request, which remains in REQUESTED status when further approvals are still outstanding.

OAuth Scopes: time_off:requests.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_create_approval_v1 import TimeOffCreateApprovalV1
from bamboohr_sdk.models.time_off_request_v1 import TimeOffRequestV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off request ID.
    return_actions = False # bool | Set to `true` to include the `_links` block naming the state transitions available to the caller for this time off request. Also accepts `1`, `yes` and `on`. Omitted from the response by default. (optional) (default to False)
    time_off_create_approval_v1 = bamboohr_sdk.TimeOffCreateApprovalV1() # TimeOffCreateApprovalV1 |  (optional)

    try:
        # Approve Time Off Request
        api_response = api_instance.create_time_off_request_approval(id, return_actions=return_actions, time_off_create_approval_v1=time_off_create_approval_v1)
        print("The response of TimeOffApi->create_time_off_request_approval:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->create_time_off_request_approval: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off request ID. | 
 **return_actions** | **bool**| Set to &#x60;true&#x60; to include the &#x60;_links&#x60; block naming the state transitions available to the caller for this time off request. Also accepts &#x60;1&#x60;, &#x60;yes&#x60; and &#x60;on&#x60;. Omitted from the response by default. | [optional] [default to False]
 **time_off_create_approval_v1** | [**TimeOffCreateApprovalV1**](TimeOffCreateApprovalV1.md)|  | [optional] 

### Return type

[**TimeOffRequestV1**](TimeOffRequestV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The updated time off request. |  -  |
**400** | Malformed request body. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller cannot approve this time off request. |  -  |
**404** | The time off request does not exist. |  -  |
**409** | The request is not in REQUESTED status, or approving it would bypass remaining approvers. |  -  |
**422** | Invalid request data (e.g. an over-long manager note or a non-boolean bypass), or the employment provider rejected the change. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_time_off_request_cancellation**
> TimeOffRequestV1 create_time_off_request_cancellation(id, return_actions=return_actions)

Cancel Time Off Request

Cancels a time off request. Available to the employee who requested the time off and to anyone with authority to manage it. A request can be canceled while it is REQUESTED, and after approval only while it has not started yet. Takes no request body.

OAuth Scopes: time_off:requests.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_request_v1 import TimeOffRequestV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off request ID.
    return_actions = False # bool | Set to `true` to include the `_links` block naming the state transitions available to the caller for this time off request. Also accepts `1`, `yes` and `on`. Omitted from the response by default. (optional) (default to False)

    try:
        # Cancel Time Off Request
        api_response = api_instance.create_time_off_request_cancellation(id, return_actions=return_actions)
        print("The response of TimeOffApi->create_time_off_request_cancellation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->create_time_off_request_cancellation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off request ID. | 
 **return_actions** | **bool**| Set to &#x60;true&#x60; to include the &#x60;_links&#x60; block naming the state transitions available to the caller for this time off request. Also accepts &#x60;1&#x60;, &#x60;yes&#x60; and &#x60;on&#x60;. Omitted from the response by default. | [optional] [default to False]

### Return type

[**TimeOffRequestV1**](TimeOffRequestV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The updated time off request. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller cannot cancel this time off request. |  -  |
**404** | The time off request does not exist. |  -  |
**409** | The request is already denied or canceled, or it is approved and has already started. |  -  |
**422** | Invalid time off request id, or the employment provider that manages this time off refused the cancellation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_time_off_request_comment**
> TimeOffRequestCommentV1 create_time_off_request_comment(id, time_off_create_request_comment_v1)

Create Time Off Request Comment

Adds a comment to a time off request.

OAuth Scopes: time_off:requests.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_create_request_comment_v1 import TimeOffCreateRequestCommentV1
from bamboohr_sdk.models.time_off_request_comment_v1 import TimeOffRequestCommentV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off request ID.
    time_off_create_request_comment_v1 = bamboohr_sdk.TimeOffCreateRequestCommentV1() # TimeOffCreateRequestCommentV1 | 

    try:
        # Create Time Off Request Comment
        api_response = api_instance.create_time_off_request_comment(id, time_off_create_request_comment_v1)
        print("The response of TimeOffApi->create_time_off_request_comment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->create_time_off_request_comment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off request ID. | 
 **time_off_create_request_comment_v1** | [**TimeOffCreateRequestCommentV1**](TimeOffCreateRequestCommentV1.md)|  | 

### Return type

[**TimeOffRequestCommentV1**](TimeOffRequestCommentV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The created comment. |  -  |
**400** | Malformed request body. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller cannot comment on this time off request. |  -  |
**404** | The time off request does not exist. |  -  |
**422** | Invalid request data, for example an empty or whitespace-only comment, or an invalid id. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_time_off_request_denial**
> TimeOffRequestV1 create_time_off_request_denial(id, return_actions=return_actions, time_off_create_denial_v1=time_off_create_denial_v1)

Deny Time Off Request

Denies a time off request. A single denial is final: it completes the caller's step and discards any remaining steps in the approval chain, so the returned time off request is always in DENIED status.

OAuth Scopes: time_off:requests.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_create_denial_v1 import TimeOffCreateDenialV1
from bamboohr_sdk.models.time_off_request_v1 import TimeOffRequestV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off request ID.
    return_actions = False # bool | Set to `true` to include the `_links` block naming the state transitions available to the caller for this time off request. Also accepts `1`, `yes` and `on`. Omitted from the response by default. (optional) (default to False)
    time_off_create_denial_v1 = bamboohr_sdk.TimeOffCreateDenialV1() # TimeOffCreateDenialV1 |  (optional)

    try:
        # Deny Time Off Request
        api_response = api_instance.create_time_off_request_denial(id, return_actions=return_actions, time_off_create_denial_v1=time_off_create_denial_v1)
        print("The response of TimeOffApi->create_time_off_request_denial:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->create_time_off_request_denial: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off request ID. | 
 **return_actions** | **bool**| Set to &#x60;true&#x60; to include the &#x60;_links&#x60; block naming the state transitions available to the caller for this time off request. Also accepts &#x60;1&#x60;, &#x60;yes&#x60; and &#x60;on&#x60;. Omitted from the response by default. | [optional] [default to False]
 **time_off_create_denial_v1** | [**TimeOffCreateDenialV1**](TimeOffCreateDenialV1.md)|  | [optional] 

### Return type

[**TimeOffRequestV1**](TimeOffRequestV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The updated time off request. |  -  |
**400** | Malformed request body. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller cannot deny this time off request. |  -  |
**404** | The time off request does not exist. |  -  |
**409** | The request is not in REQUESTED status, or denying it would bypass remaining approvers. |  -  |
**422** | Invalid request data (e.g. an over-long manager note or a non-boolean bypass), or the employment provider rejected the change. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_time_off_request_v1**
> TimeOffRequestV1 create_time_off_request_v1(time_off_create_request_v1, return_actions=return_actions)

Create Time Off Request

Creates a time off request on behalf of an employee. The request is created with status REQUESTED and enters the approval workflow.

OAuth Scopes: time_off:requests.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_create_request_v1 import TimeOffCreateRequestV1
from bamboohr_sdk.models.time_off_request_v1 import TimeOffRequestV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    time_off_create_request_v1 = bamboohr_sdk.TimeOffCreateRequestV1() # TimeOffCreateRequestV1 | 
    return_actions = False # bool | Set to `true` to include the `_links` block naming the state transitions available to the caller for this time off request. Also accepts `1`, `yes` and `on`. Omitted from the response by default. (optional) (default to False)

    try:
        # Create Time Off Request
        api_response = api_instance.create_time_off_request_v1(time_off_create_request_v1, return_actions=return_actions)
        print("The response of TimeOffApi->create_time_off_request_v1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->create_time_off_request_v1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **time_off_create_request_v1** | [**TimeOffCreateRequestV1**](TimeOffCreateRequestV1.md)|  | 
 **return_actions** | **bool**| Set to &#x60;true&#x60; to include the &#x60;_links&#x60; block naming the state transitions available to the caller for this time off request. Also accepts &#x60;1&#x60;, &#x60;yes&#x60; and &#x60;on&#x60;. Omitted from the response by default. | [optional] [default to False]

### Return type

[**TimeOffRequestV1**](TimeOffRequestV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The time off request was created. |  * Location - URL of the created time off request. <br>  |
**400** | Malformed request body. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller cannot record time off for this employee. |  -  |
**404** | The employee or category does not exist. |  -  |
**422** | Invalid request data (e.g. invalid dates, out-of-range daily amounts, inactive/unenrolled category, or an overlapping request). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_time_off_category**
> delete_time_off_category(id)

Delete Time Off Category

Soft deletes a time off category and retires everything under it: every active policy on the category is unassigned from its employees and soft deleted with it. Historical balances and time off requests are preserved, and the category is removed from payroll. There is no gate on active assignments, so one call retires the whole tree. Deleting is idempotent, so an id that does not exist or is already deleted also returns 204.

OAuth Scopes: time_off:categories.write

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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off category ID.

    try:
        # Delete Time Off Category
        api_instance.delete_time_off_category(id)
    except Exception as e:
        print("Exception when calling TimeOffApi->delete_time_off_category: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off category ID. | 

### Return type

void (empty response body)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | The time off category was deleted, or did not exist. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller may not manage time off categories, or the company does not have the Time Off product. |  -  |
**422** | The provided time off category id is not a valid positive integer. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_time_off_policy**
> delete_time_off_policy(id)

Delete Time Off Policy

Soft-deletes a time off policy. Every employee currently assigned to the policy is unassigned first and their assignment rows are archived, so a single call replaces what an admin does by hand; there is no conflict response for a policy that still has assignments. Historical balances and time off requests tied to the policy are retained; the policy simply stops appearing in policy lists and can no longer be assigned. The operation is idempotent: an id that has already been deleted, and an id no policy has ever carried, both return 204 rather than 404.

OAuth Scopes: time_off:policies.write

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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off policy ID.

    try:
        # Delete Time Off Policy
        api_instance.delete_time_off_policy(id)
    except Exception as e:
        print("Exception when calling TimeOffApi->delete_time_off_policy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off policy ID. | 

### Return type

void (empty response body)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | The policy is deleted. Returned whether this call deleted it, an earlier call already did, or no policy with that id has ever existed. No response body. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller does not have permission to manage time off policies, or the company does not have the Time Off product. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_time_off_balance**
> List[TimeOffBalanceEntry] get_time_off_balance(employee_id, accept_header_parameter=accept_header_parameter, end=end, precision=precision)

Get Time Off Balance

Returns time off balances for an employee across all assigned categories as of a given date. Each category's balance is calculated by summing all historical balance events (accruals, manual adjustments, used time off, and carry-over events) plus any future accruals and adjustments up to the specified date. To get current balances, pass today's date; to project future balances, pass a future date. Response defaults to XML unless Accept: application/json is provided.

**This endpoint does not accept the `0` self sentinel.** Unlike Get Employee (`get-employee`), passing `0` as `employeeId` returns `404` with an empty body and the header `x-bamboohr-error-message: Employee not found`. To read the authenticated caller's own balances, first resolve their internal employee ID with `get-employee` using the id `0`, then call this endpoint with that ID.

**Permissions.** Access is gated on the same Time Off tab view permission the web application uses. That permission is configured per access level and is **not** implied by the reporting structure: being an employee's manager does not by itself grant it, and a manager may receive `403` for their own direct reports. A caller without permission for the target employee receives an explicit `403` rather than an empty success, so the two cases are distinguishable: a `403` means access was denied, while an empty array with `200` means the employee has no assigned policies among the time off types this caller can view. Do not read a `403` as the employee having no time off, and do not read an empty array as a permission problem.

Because the categories returned are limited to the time off types the caller can view for that employee, two callers can legitimately receive different subsets for the same person. Treat the returned set as what this caller may see, not as the employee's complete policy list. `list-employee-time-off-policies-v1_1` is the companion endpoint for the underlying assignments and is gated on the same permission.

A category returning `0.00` is not an error and does not necessarily mean the time cannot be requested. Discretionary policies (for example Bereavement or FMLA) are granted as needed rather than accrued, so they normally report a zero balance while still being available to request. Use `policyType` to distinguish `accruing` from `discretionary` before characterizing a zero.

OAuth Scopes: private.mobile, time_off

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_balance_entry import TimeOffBalanceEntry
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 'employee_id_example' # str | The internal employee ID of the employee whose time off balances are returned.
    accept_header_parameter = 'accept_header_parameter_example' # str | This endpoint can produce either JSON or XML. (optional)
    end = '2026-12-31' # date | The date to calculate the time off balance as of, in YYYY-MM-DD format. Defaults to company today if not provided. Example: use a future date to project balance. (optional)
    precision = 2 # int | Number of decimal places for balance and usedYearToDate values. Minimum 0, maximum 4. Defaults to 2. (optional) (default to 2)

    try:
        # Get Time Off Balance
        api_response = api_instance.get_time_off_balance(employee_id, accept_header_parameter=accept_header_parameter, end=end, precision=precision)
        print("The response of TimeOffApi->get_time_off_balance:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->get_time_off_balance: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **str**| The internal employee ID of the employee whose time off balances are returned. | 
 **accept_header_parameter** | **str**| This endpoint can produce either JSON or XML. | [optional] 
 **end** | **date**| The date to calculate the time off balance as of, in YYYY-MM-DD format. Defaults to company today if not provided. Example: use a future date to project balance. | [optional] 
 **precision** | **int**| Number of decimal places for balance and usedYearToDate values. Minimum 0, maximum 4. Defaults to 2. | [optional] [default to 2]

### Return type

[**List[TimeOffBalanceEntry]**](TimeOffBalanceEntry.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | An array of time off balance entries, one per assigned time off type. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |
**403** | Insufficient permissions to view this employee&#39;s time off. |  -  |
**404** | Employee not found. Some clients may receive an empty HTML response body for this legacy error case. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_time_off_category**
> TimeOffCategoryV1 get_time_off_category(id)

Get Time Off Category

Retrieves a single time off category by its ID. Disabled categories are returned with `enabled` set to false; soft-deleted categories are treated as non-existent.

OAuth Scopes: time_off:categories

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_category_v1 import TimeOffCategoryV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off category ID.

    try:
        # Get Time Off Category
        api_response = api_instance.get_time_off_category(id)
        print("The response of TimeOffApi->get_time_off_category:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->get_time_off_category: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off category ID. | 

### Return type

[**TimeOffCategoryV1**](TimeOffCategoryV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The time off category. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller does not have access to this time off category. |  -  |
**404** | The time off category does not exist. |  -  |
**422** | The provided time off category id is not a valid positive integer. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_time_off_policy**
> TimeOffPolicyV1 get_time_off_policy(id)

Get Time Off Policy

Retrieves a single time off policy by its ID. Accruing policies include their currently effective version with milestones inlined.

OAuth Scopes: time_off:policies

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_policy_v1 import TimeOffPolicyV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off policy ID.

    try:
        # Get Time Off Policy
        api_response = api_instance.get_time_off_policy(id)
        print("The response of TimeOffApi->get_time_off_policy:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->get_time_off_policy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off policy ID. | 

### Return type

[**TimeOffPolicyV1**](TimeOffPolicyV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The time off policy. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller does not have access to this time off policy. |  -  |
**404** | The time off policy does not exist. |  -  |
**422** | The provided time off policy id is not a valid positive integer. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_time_off_request**
> TimeOffRequestV1 get_time_off_request(id, return_actions=return_actions)

Get Time Off Request

Retrieves a single time off request by its ID.

OAuth Scopes: time_off:requests

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_request_v1 import TimeOffRequestV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off request ID.
    return_actions = False # bool | Set to `true` to include the `_links` block naming the state transitions available to the caller for this time off request. Also accepts `1`, `yes` and `on`. Omitted from the response by default. (optional) (default to False)

    try:
        # Get Time Off Request
        api_response = api_instance.get_time_off_request(id, return_actions=return_actions)
        print("The response of TimeOffApi->get_time_off_request:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->get_time_off_request: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off request ID. | 
 **return_actions** | **bool**| Set to &#x60;true&#x60; to include the &#x60;_links&#x60; block naming the state transitions available to the caller for this time off request. Also accepts &#x60;1&#x60;, &#x60;yes&#x60; and &#x60;on&#x60;. Omitted from the response by default. | [optional] [default to False]

### Return type

[**TimeOffRequestV1**](TimeOffRequestV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The time off request. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller does not have access to this time off request. |  -  |
**404** | The time off request does not exist. |  -  |
**422** | The provided time off request id is not a valid positive integer. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_employee_time_off_policies**
> EmployeeTimeOffPolicyAssignmentListResponseV1 list_employee_time_off_policies(employee_id, filter=filter, page=page, page_size=page_size)

List Employee Time Off Policies

Lists the time off policies assigned to an employee, with support for filtering and pagination. Ordered by effective date descending, so the most recent assignment is first. Only active assignments are returned; the archived and superceded rows the server keeps to track reassignment history are not surfaced. An active assignment may carry a past `endDate`: it remained in force up to that date and still contributes to historical accrual.

OAuth Scopes: time_off:policies

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.employee_time_off_policy_assignment_list_response_v1 import EmployeeTimeOffPolicyAssignmentListResponseV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 56 # int | The employee ID.
    filter = 'filter_example' # str | OData filter expression applied to the employee's policy assignments. Supported operators: `eq` (equals, use `eq null` to match NULL), `ne` (not equals, use `ne null` to match NOT NULL), `lt` (less than), `le` (less than or equal), `gt` (greater than), `ge` (greater than or equal), `in` (value in list), `and` (combine clauses). Not supported: `or`, `not`, parenthesized grouping. Filterable fields: `policyId`, `categoryId`. Examples: `policyId eq 15`, `categoryId in (62, 64)`, `categoryId eq 64 and policyId eq 15`. (optional)
    page = 1 # int | The page number to retrieve. Rejected when the resulting offset would exceed the largest supported integer. (optional) (default to 1)
    page_size = 50 # int | The number of items to return per page. (optional) (default to 50)

    try:
        # List Employee Time Off Policies
        api_response = api_instance.list_employee_time_off_policies(employee_id, filter=filter, page=page, page_size=page_size)
        print("The response of TimeOffApi->list_employee_time_off_policies:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_employee_time_off_policies: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **int**| The employee ID. | 
 **filter** | **str**| OData filter expression applied to the employee&#39;s policy assignments. Supported operators: &#x60;eq&#x60; (equals, use &#x60;eq null&#x60; to match NULL), &#x60;ne&#x60; (not equals, use &#x60;ne null&#x60; to match NOT NULL), &#x60;lt&#x60; (less than), &#x60;le&#x60; (less than or equal), &#x60;gt&#x60; (greater than), &#x60;ge&#x60; (greater than or equal), &#x60;in&#x60; (value in list), &#x60;and&#x60; (combine clauses). Not supported: &#x60;or&#x60;, &#x60;not&#x60;, parenthesized grouping. Filterable fields: &#x60;policyId&#x60;, &#x60;categoryId&#x60;. Examples: &#x60;policyId eq 15&#x60;, &#x60;categoryId in (62, 64)&#x60;, &#x60;categoryId eq 64 and policyId eq 15&#x60;. | [optional] 
 **page** | **int**| The page number to retrieve. Rejected when the resulting offset would exceed the largest supported integer. | [optional] [default to 1]
 **page_size** | **int**| The number of items to return per page. | [optional] [default to 50]

### Return type

[**EmployeeTimeOffPolicyAssignmentListResponseV1**](EmployeeTimeOffPolicyAssignmentListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A paginated list of the employee&#39;s active time off policy assignments. |  -  |
**401** | Unauthorized. The credentials are missing or invalid. |  -  |
**403** | Forbidden. The authenticated user may not view this employee&#39;s time off. |  -  |
**404** | Employee not found. |  -  |
**422** | Invalid query parameters (e.g. invalid page, pageSize, or an unsupported filter field). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_employee_time_off_policies_v1**
> List[EmployeeTimeOffPolicyAssignment] list_employee_time_off_policies_v1(employee_id)

List Employee Time Off Policies (v1)

Deprecated. Use **List Employee Time Off Policies (v1.1)** instead (`list-employee-time-off-policies-v1_1`). Returns the time off policies currently assigned to the specified employee, including policy ID, time off type, and accrual start date.

OAuth Scopes: time_off

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.employee_time_off_policy_assignment import EmployeeTimeOffPolicyAssignment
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 'employee_id_example' # str | The internal employee ID.

    try:
        # List Employee Time Off Policies (v1)
        api_response = api_instance.list_employee_time_off_policies_v1(employee_id)
        print("The response of TimeOffApi->list_employee_time_off_policies_v1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_employee_time_off_policies_v1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **str**| The internal employee ID. | 

### Return type

[**List[EmployeeTimeOffPolicyAssignment]**](EmployeeTimeOffPolicyAssignment.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The list of time off policies assigned to the employee. Only includes regular (accruing) policy types. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |
**403** | Insufficient permissions to view time off policy assignments. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_employee_time_off_policies_v11**
> List[EmployeeTimeOffPolicyAssignmentV11] list_employee_time_off_policies_v11(employee_id)

List Employee Time Off Policies (v1.1)

Returns the time off policies currently assigned to a specific employee, as a list of `{timeOffPolicyId, timeOffTypeId, accrualStartDate}` records. Use this to find which policy governs each time off type for this employee and when their accruals began. This is the per-employee assignment view; use `list-time-off-policies` for the company-wide policy catalog. Includes all policy types (accruing, manual, and unlimited); the v1 form of this endpoint excluded manual and unlimited types — v1.1 includes them.

OAuth Scopes: time_off

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.employee_time_off_policy_assignment_v11 import EmployeeTimeOffPolicyAssignmentV11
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 'employee_id_example' # str | The internal employee ID.

    try:
        # List Employee Time Off Policies (v1.1)
        api_response = api_instance.list_employee_time_off_policies_v11(employee_id)
        print("The response of TimeOffApi->list_employee_time_off_policies_v11:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_employee_time_off_policies_v11: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **str**| The internal employee ID. | 

### Return type

[**List[EmployeeTimeOffPolicyAssignmentV11]**](EmployeeTimeOffPolicyAssignmentV11.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The list of time off policies assigned to the employee, including manual and unlimited types. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |
**403** | Insufficient permissions to view time off policy assignments. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_time_off_policies**
> List[TimeOffPolicy] list_time_off_policies(accept_header_parameter=accept_header_parameter)

List Time Off Policies

Returns all non-deleted time off policies for the company, sorted alphabetically by name. Only includes policies whose time off type has not been deleted.

OAuth Scopes: time_off

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_policy import TimeOffPolicy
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    accept_header_parameter = 'accept_header_parameter_example' # str | This endpoint can produce either JSON or XML. (optional)

    try:
        # List Time Off Policies
        api_response = api_instance.list_time_off_policies(accept_header_parameter=accept_header_parameter)
        print("The response of TimeOffApi->list_time_off_policies:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_time_off_policies: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **accept_header_parameter** | **str**| This endpoint can produce either JSON or XML. | [optional] 

### Return type

[**List[TimeOffPolicy]**](TimeOffPolicy.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of all non-deleted time off policies, sorted alphabetically by name. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |
**403** | Insufficient permissions to view time off policies. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_time_off_policies_v1**
> TimeOffPolicyListResponseV1 list_time_off_policies_v1(filter=filter, order_by=order_by, page=page, page_size=page_size)

List Time Off Policies

Lists time off policies, with support for filtering, sorting, and pagination. Each accruing policy includes its currently effective version with milestones inlined.

OAuth Scopes: time_off:policies

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_policy_list_response_v1 import TimeOffPolicyListResponseV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    filter = 'filter_example' # str | OData filter expression applied to time off policies. Supported operators: `eq` (equals, use `eq null` to match NULL), `ne` (not equals, use `ne null` to match NOT NULL), `lt` (less than), `le` (less than or equal), `gt` (greater than), `ge` (greater than or equal), `in` (value in list), `and` (combine clauses). Not supported: `or`, `not`, parenthesized grouping. Filterable fields: `id`, `name`, `categoryId`, `type`, `createdAt`, `updatedAt`. Examples: `type eq 'ACCRUING'`, `categoryId in (22, 23)`, `type eq 'ACCRUING' and name eq 'Standard Vacation'`. (optional)
    order_by = 'order_by_example' # str | Sort the results by a property and direction, e.g. `name asc`. Sortable fields: `id`, `name`, `categoryId`, `type`, `createdAt`, `updatedAt`. (optional)
    page = 1 # int | The page number to retrieve. (optional) (default to 1)
    page_size = 50 # int | The number of items to return per page. (optional) (default to 50)

    try:
        # List Time Off Policies
        api_response = api_instance.list_time_off_policies_v1(filter=filter, order_by=order_by, page=page, page_size=page_size)
        print("The response of TimeOffApi->list_time_off_policies_v1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_time_off_policies_v1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **filter** | **str**| OData filter expression applied to time off policies. Supported operators: &#x60;eq&#x60; (equals, use &#x60;eq null&#x60; to match NULL), &#x60;ne&#x60; (not equals, use &#x60;ne null&#x60; to match NOT NULL), &#x60;lt&#x60; (less than), &#x60;le&#x60; (less than or equal), &#x60;gt&#x60; (greater than), &#x60;ge&#x60; (greater than or equal), &#x60;in&#x60; (value in list), &#x60;and&#x60; (combine clauses). Not supported: &#x60;or&#x60;, &#x60;not&#x60;, parenthesized grouping. Filterable fields: &#x60;id&#x60;, &#x60;name&#x60;, &#x60;categoryId&#x60;, &#x60;type&#x60;, &#x60;createdAt&#x60;, &#x60;updatedAt&#x60;. Examples: &#x60;type eq &#39;ACCRUING&#39;&#x60;, &#x60;categoryId in (22, 23)&#x60;, &#x60;type eq &#39;ACCRUING&#39; and name eq &#39;Standard Vacation&#39;&#x60;. | [optional] 
 **order_by** | **str**| Sort the results by a property and direction, e.g. &#x60;name asc&#x60;. Sortable fields: &#x60;id&#x60;, &#x60;name&#x60;, &#x60;categoryId&#x60;, &#x60;type&#x60;, &#x60;createdAt&#x60;, &#x60;updatedAt&#x60;. | [optional] 
 **page** | **int**| The page number to retrieve. | [optional] [default to 1]
 **page_size** | **int**| The number of items to return per page. | [optional] [default to 50]

### Return type

[**TimeOffPolicyListResponseV1**](TimeOffPolicyListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A paginated list of time off policies. |  -  |
**422** | Invalid query parameters (e.g. invalid page, pageSize, orderBy, or an unsupported filter field or value). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_time_off_policy_versions**
> TimeOffPolicyVersionListResponseV1 list_time_off_policy_versions(id, filter=filter, page=page, page_size=page_size)

List Time Off Policy Versions

Lists a time off policy's rate-table versions, with each version's milestones inlined. Ordered by effective date descending, most recent first, with a secondary ordering by version id so paging stays stable when two versions share an effective date. Both currently effective and superseded (archived) versions are returned; versions the server discarded when a schedule was re-saved are not. Unlimited and manual policies have no accrual schedule, so they return an empty list.

OAuth Scopes: time_off:policies

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_policy_version_list_response_v1 import TimeOffPolicyVersionListResponseV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off policy ID.
    filter = 'filter_example' # str | OData filter expression applied to the policy's versions. Supported operators: `eq` (equals, use `eq null` to match NULL), `ne` (not equals, use `ne null` to match NOT NULL), `lt` (less than), `le` (less than or equal), `gt` (greater than), `ge` (greater than or equal), `in` (value in list), `and` (combine clauses). Not supported: `or`, `not`, parenthesized grouping. Filterable fields: `versionId` (matches the version `id`), `effectiveDate`, `status`. Examples: `status eq 'ARCHIVED'`, `effectiveDate ge '2026-01-01'`, `versionId in (10, 11)`. Note that a version with no effective date stores a zero date rather than NULL, so `effectiveDate eq null` never matches. (optional)
    page = 1 # int | The page number to retrieve. Rejected when the resulting offset would exceed the largest supported integer. (optional) (default to 1)
    page_size = 50 # int | The number of items to return per page. (optional) (default to 50)

    try:
        # List Time Off Policy Versions
        api_response = api_instance.list_time_off_policy_versions(id, filter=filter, page=page, page_size=page_size)
        print("The response of TimeOffApi->list_time_off_policy_versions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_time_off_policy_versions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off policy ID. | 
 **filter** | **str**| OData filter expression applied to the policy&#39;s versions. Supported operators: &#x60;eq&#x60; (equals, use &#x60;eq null&#x60; to match NULL), &#x60;ne&#x60; (not equals, use &#x60;ne null&#x60; to match NOT NULL), &#x60;lt&#x60; (less than), &#x60;le&#x60; (less than or equal), &#x60;gt&#x60; (greater than), &#x60;ge&#x60; (greater than or equal), &#x60;in&#x60; (value in list), &#x60;and&#x60; (combine clauses). Not supported: &#x60;or&#x60;, &#x60;not&#x60;, parenthesized grouping. Filterable fields: &#x60;versionId&#x60; (matches the version &#x60;id&#x60;), &#x60;effectiveDate&#x60;, &#x60;status&#x60;. Examples: &#x60;status eq &#39;ARCHIVED&#39;&#x60;, &#x60;effectiveDate ge &#39;2026-01-01&#39;&#x60;, &#x60;versionId in (10, 11)&#x60;. Note that a version with no effective date stores a zero date rather than NULL, so &#x60;effectiveDate eq null&#x60; never matches. | [optional] 
 **page** | **int**| The page number to retrieve. Rejected when the resulting offset would exceed the largest supported integer. | [optional] [default to 1]
 **page_size** | **int**| The number of items to return per page. | [optional] [default to 50]

### Return type

[**TimeOffPolicyVersionListResponseV1**](TimeOffPolicyVersionListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A paginated list of the policy&#39;s versions. |  -  |
**401** | Unauthorized. The credentials are missing or invalid. |  -  |
**403** | Forbidden. The authenticated user may not view this time off policy. |  -  |
**404** | The time off policy does not exist. |  -  |
**422** | Invalid query parameters (e.g. invalid page, pageSize, or an unsupported filter field). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_time_off_request_comments**
> TimeOffRequestCommentListResponseV1 list_time_off_request_comments(id)

List Time Off Request Comments

Lists the comments on a time off request.

OAuth Scopes: time_off:requests

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_request_comment_list_response_v1 import TimeOffRequestCommentListResponseV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off request ID.

    try:
        # List Time Off Request Comments
        api_response = api_instance.list_time_off_request_comments(id)
        print("The response of TimeOffApi->list_time_off_request_comments:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_time_off_request_comments: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off request ID. | 

### Return type

[**TimeOffRequestCommentListResponseV1**](TimeOffRequestCommentListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The comments on the time off request, oldest first. An empty thread returns an empty array. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller does not have access to this time off request. |  -  |
**404** | The time off request does not exist. |  -  |
**422** | The provided time off request id is not a valid positive integer. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_time_off_requests**
> List[TimeOffRequest1] list_time_off_requests(accept_header_parameter=accept_header_parameter, id=id, action=action, employee_id=employee_id, start=start, end=end, updated_since=updated_since, type=type, status=status, exclude_note=exclude_note)

List Time Off Requests

Returns time off requests whose date range overlaps the `start`/`end` window, requests whose `updated` timestamp is on or after `updatedSince`, or, when all three are supplied, requests matching either one. Supply `start` and `end` together (YYYY-MM-DD), `updatedSince`, or all three. The date search is inclusive: requests whose date range overlaps the query window are returned. Results can be further filtered by status, employee, time off type, or limited to requests the caller can approve.

**Do not pass `employeeId=0` expecting the caller's own requests.** Unlike Get Employee (`get-employee`), the `0` self sentinel is not supported here and returns an empty array with HTTP `200` rather than an error, which is easily misread as the caller having no requests. Use `action=myRequests` for the authenticated caller's own requests, or resolve their internal employee ID with `get-employee` using the id `0` and pass that value.

**An empty result does not mean the employee has no requests.** A caller who lacks permission to view another employee's time off receives an empty array with HTTP `200`, indistinguishable from an employee with no requests in the window. Before concluding that someone has no time off requests, confirm that the window is wide enough and that the caller can actually view that employee. This endpoint and Get Time Off Balance (`get-time-off-balance`) are gated independently, so neither one's outcome predicts the other's. A caller can receive `403` from the balance endpoint for an employee while still receiving that same employee's requests here, which has been observed for a manager viewing a direct report. Do not infer access to one endpoint from access to the other, and do not treat a result from one as evidence about the other.

OAuth Scopes: private.mobile, time_off

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_request1 import TimeOffRequest1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    accept_header_parameter = 'accept_header_parameter_example' # str | This endpoint can produce either JSON or XML. (optional)
    id = 'id_example' # str | A particular request ID to limit the response to. (optional)
    action = view # str | Limit to requests the caller can `view`, requests they can `approve`, or only their own requests via `myRequests`. Defaults to `view`. (optional) (default to view)
    employee_id = 'employee_id_example' # str | A particular internal employee ID to limit the response to. (optional)
    start = '2013-10-20' # date | The left boundary of the search window, in YYYY-MM-DD format. Required unless `updatedSince` is supplied, and always required together with `end`. Returns any request whose end date falls on or after this date — i.e., requests that are still active at the start of your window. To find all requests overlapping a date range, pass your range start here. Note: this parameter filters on each request's *end* date, not its start date. (optional)
    end = '2013-10-20' # date | The right boundary of the search window, in YYYY-MM-DD format. Required unless `updatedSince` is supplied, and always required together with `start`. Returns any request whose start date falls on or before this date — i.e., requests that have begun by the end of your window. To find all requests overlapping a date range, pass your range end here. Note: this parameter filters on each request's *start* date, not its end date. (optional)
    updated_since = '2026-01-05T13:45:00Z' # datetime | An inclusive lower bound on each request's `updated` timestamp, as an ISO 8601 date-time with a `Z` or numeric offset and no fractional seconds, for example `2026-01-05T13:45:00Z`. URL-encode a `+` offset as `%2B`. Use this to pick up retroactive changes that a `start`/`end` window alone cannot surface. `updated` is set when a request is created and moves when it is approved, denied, canceled, superseded, or edited. Editing a pending request supersedes it with a new request that has a new `id`. Changes to related data do not move `updated`: the employee's name, the time off type's name, icon, or unit, comments, and the caller's permissions. Requests that stop being returned, such as those that are deleted or belong to a deleted employee or time off type, are not reported. Poll with an overlap rather than from the exact last `updated` value, because a change can commit shortly after the time it records. When this parameter is supplied `start` and `end` become optional; when all three are supplied, requests matching either the window or this bound are returned. Results are then ordered by `updated` ascending, then `id` ascending; no ordering is guaranteed otherwise. (optional)
    type = 'type_example' # str | A comma-separated list of time off type IDs to filter by. If omitted, requests of all types are included. (optional)
    status = 'status_example' # str | A comma-separated list of request status values to filter by. Accepted values are approved, denied, superceded, requested, and canceled. If omitted, requests of all statuses are included. (optional)
    exclude_note = 'exclude_note_example' # str | When set to any truthy value, omits the `notes` object from each request in the response. (optional)

    try:
        # List Time Off Requests
        api_response = api_instance.list_time_off_requests(accept_header_parameter=accept_header_parameter, id=id, action=action, employee_id=employee_id, start=start, end=end, updated_since=updated_since, type=type, status=status, exclude_note=exclude_note)
        print("The response of TimeOffApi->list_time_off_requests:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_time_off_requests: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **accept_header_parameter** | **str**| This endpoint can produce either JSON or XML. | [optional] 
 **id** | **str**| A particular request ID to limit the response to. | [optional] 
 **action** | **str**| Limit to requests the caller can &#x60;view&#x60;, requests they can &#x60;approve&#x60;, or only their own requests via &#x60;myRequests&#x60;. Defaults to &#x60;view&#x60;. | [optional] [default to view]
 **employee_id** | **str**| A particular internal employee ID to limit the response to. | [optional] 
 **start** | **date**| The left boundary of the search window, in YYYY-MM-DD format. Required unless &#x60;updatedSince&#x60; is supplied, and always required together with &#x60;end&#x60;. Returns any request whose end date falls on or after this date — i.e., requests that are still active at the start of your window. To find all requests overlapping a date range, pass your range start here. Note: this parameter filters on each request&#39;s *end* date, not its start date. | [optional] 
 **end** | **date**| The right boundary of the search window, in YYYY-MM-DD format. Required unless &#x60;updatedSince&#x60; is supplied, and always required together with &#x60;start&#x60;. Returns any request whose start date falls on or before this date — i.e., requests that have begun by the end of your window. To find all requests overlapping a date range, pass your range end here. Note: this parameter filters on each request&#39;s *start* date, not its end date. | [optional] 
 **updated_since** | **datetime**| An inclusive lower bound on each request&#39;s &#x60;updated&#x60; timestamp, as an ISO 8601 date-time with a &#x60;Z&#x60; or numeric offset and no fractional seconds, for example &#x60;2026-01-05T13:45:00Z&#x60;. URL-encode a &#x60;+&#x60; offset as &#x60;%2B&#x60;. Use this to pick up retroactive changes that a &#x60;start&#x60;/&#x60;end&#x60; window alone cannot surface. &#x60;updated&#x60; is set when a request is created and moves when it is approved, denied, canceled, superseded, or edited. Editing a pending request supersedes it with a new request that has a new &#x60;id&#x60;. Changes to related data do not move &#x60;updated&#x60;: the employee&#39;s name, the time off type&#39;s name, icon, or unit, comments, and the caller&#39;s permissions. Requests that stop being returned, such as those that are deleted or belong to a deleted employee or time off type, are not reported. Poll with an overlap rather than from the exact last &#x60;updated&#x60; value, because a change can commit shortly after the time it records. When this parameter is supplied &#x60;start&#x60; and &#x60;end&#x60; become optional; when all three are supplied, requests matching either the window or this bound are returned. Results are then ordered by &#x60;updated&#x60; ascending, then &#x60;id&#x60; ascending; no ordering is guaranteed otherwise. | [optional] 
 **type** | **str**| A comma-separated list of time off type IDs to filter by. If omitted, requests of all types are included. | [optional] 
 **status** | **str**| A comma-separated list of request status values to filter by. Accepted values are approved, denied, superceded, requested, and canceled. If omitted, requests of all statuses are included. | [optional] 
 **exclude_note** | **str**| When set to any truthy value, omits the &#x60;notes&#x60; object from each request in the response. | [optional] 

### Return type

[**List[TimeOffRequest1]**](TimeOffRequest1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of time off requests matching the specified filters. |  -  |
**400** | Invalid or missing start/end date, or an invalid &#x60;updatedSince&#x60; value. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_time_off_requests_v1**
> TimeOffRequestListResponseV1 list_time_off_requests_v1(filter=filter, order_by=order_by, page=page, page_size=page_size, return_actions=return_actions)

List Time Off Requests

Lists time off requests, with support for filtering, sorting, and pagination.

OAuth Scopes: time_off:requests

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_request_list_response_v1 import TimeOffRequestListResponseV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    filter = 'filter_example' # str | OData filter expression applied to time off requests. Supported operators: `eq` (equals, use `eq null` to match NULL), `ne` (not equals, use `ne null` to match NOT NULL), `lt` (less than), `le` (less than or equal), `gt` (greater than), `ge` (greater than or equal), `in` (value in list), `and` (combine clauses). Not supported: `or`, `not`, parenthesized grouping. Filterable fields: `id`, `employeeId`, `categoryId`, `startDate`, `endDate`, `amount`, `unit`, `status`, `requestedAt`. `status` accepts the four values of the response enum. A request that a later edit replaced is never returned by this endpoint, so no filter can select one. Examples: `status eq 'approved'`, `employeeId in (614, 615, 616)`, `status eq 'approved' and startDate ge '2026-04-01' and endDate le '2026-05-01'`. (optional)
    order_by = 'order_by_example' # str | Sort the results by a property and direction, e.g. `requestedAt desc`. Defaults to `requestedAt desc`. (optional)
    page = 1 # int | The page number to retrieve. (optional) (default to 1)
    page_size = 100 # int | The number of items to return per page. (optional) (default to 100)
    return_actions = False # bool | Set to `true` to include the `_links` block naming the state transitions available to the caller for this time off request. Also accepts `1`, `yes` and `on`. Omitted from the response by default. (optional) (default to False)

    try:
        # List Time Off Requests
        api_response = api_instance.list_time_off_requests_v1(filter=filter, order_by=order_by, page=page, page_size=page_size, return_actions=return_actions)
        print("The response of TimeOffApi->list_time_off_requests_v1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_time_off_requests_v1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **filter** | **str**| OData filter expression applied to time off requests. Supported operators: &#x60;eq&#x60; (equals, use &#x60;eq null&#x60; to match NULL), &#x60;ne&#x60; (not equals, use &#x60;ne null&#x60; to match NOT NULL), &#x60;lt&#x60; (less than), &#x60;le&#x60; (less than or equal), &#x60;gt&#x60; (greater than), &#x60;ge&#x60; (greater than or equal), &#x60;in&#x60; (value in list), &#x60;and&#x60; (combine clauses). Not supported: &#x60;or&#x60;, &#x60;not&#x60;, parenthesized grouping. Filterable fields: &#x60;id&#x60;, &#x60;employeeId&#x60;, &#x60;categoryId&#x60;, &#x60;startDate&#x60;, &#x60;endDate&#x60;, &#x60;amount&#x60;, &#x60;unit&#x60;, &#x60;status&#x60;, &#x60;requestedAt&#x60;. &#x60;status&#x60; accepts the four values of the response enum. A request that a later edit replaced is never returned by this endpoint, so no filter can select one. Examples: &#x60;status eq &#39;approved&#39;&#x60;, &#x60;employeeId in (614, 615, 616)&#x60;, &#x60;status eq &#39;approved&#39; and startDate ge &#39;2026-04-01&#39; and endDate le &#39;2026-05-01&#39;&#x60;. | [optional] 
 **order_by** | **str**| Sort the results by a property and direction, e.g. &#x60;requestedAt desc&#x60;. Defaults to &#x60;requestedAt desc&#x60;. | [optional] 
 **page** | **int**| The page number to retrieve. | [optional] [default to 1]
 **page_size** | **int**| The number of items to return per page. | [optional] [default to 100]
 **return_actions** | **bool**| Set to &#x60;true&#x60; to include the &#x60;_links&#x60; block naming the state transitions available to the caller for this time off request. Also accepts &#x60;1&#x60;, &#x60;yes&#x60; and &#x60;on&#x60;. Omitted from the response by default. | [optional] [default to False]

### Return type

[**TimeOffRequestListResponseV1**](TimeOffRequestListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A paginated list of time off requests. |  -  |
**422** | Invalid query parameters (e.g. invalid page, pageSize, orderBy, or an unsupported filter field). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_time_off_types**
> TimeOffTypesAndDefaultHours list_time_off_types(accept_header_parameter=accept_header_parameter, mode=mode)

List Time Off Types

Lists the company's active time off types — PTO options, vacation, sick leave, and other time off categories — along with the company's default hours-per-day schedule. Pass `mode=request` to filter to only types the authenticated employee has permission to request. Time off type names are company-configured labels; common terms like "PTO" may not appear verbatim and may be expressed as "Vacation" or another company-specific name. The returned list is also permission-filtered: an admin caller may see types (e.g., "Sick") that a non-admin caller does not, so the set available for a given user depends on the caller's role. If a user's term does not exactly match a returned type name, present the available types as options rather than choosing one heuristically.

OAuth Scopes: private.mobile, time_off

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_types_and_default_hours import TimeOffTypesAndDefaultHours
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    accept_header_parameter = 'accept_header_parameter_example' # str | This endpoint can produce either JSON or XML. (optional)
    mode = 'mode_example' # str | Set to `request` to limit the results to time off types the authenticated employee can request. (optional)

    try:
        # List Time Off Types
        api_response = api_instance.list_time_off_types(accept_header_parameter=accept_header_parameter, mode=mode)
        print("The response of TimeOffApi->list_time_off_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_time_off_types: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **accept_header_parameter** | **str**| This endpoint can produce either JSON or XML. | [optional] 
 **mode** | **str**| Set to &#x60;request&#x60; to limit the results to time off types the authenticated employee can request. | [optional] 

### Return type

[**TimeOffTypesAndDefaultHours**](TimeOffTypesAndDefaultHours.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Active time off types and the company&#39;s default hours-per-day schedule. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_whos_out**
> List[WhosOutEntry] list_whos_out(accept_header_parameter=accept_header_parameter, start=start, end=end, filter=filter)

List Who’s Out

Returns a date-sorted list of employees who are out and company holidays for the specified period. Defaults to today through 14 days out when dates are omitted. Results include both `timeOff` entries (employee requests) and `holiday` entries, each identified by `type`. An empty array may mean no one is out, or that no holidays have been configured in the BambooHR company calendar — holidays must be set up there before they appear here. The `filter: off` parameter applies only to employee time-off entries; holidays are independently filtered per-employee based on holiday visibility settings, and that filter is not disabled by `filter: off`.

OAuth Scopes: private.mobile, time_off

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.whos_out_entry import WhosOutEntry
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    accept_header_parameter = 'accept_header_parameter_example' # str | This endpoint can produce either JSON or XML. (optional)
    start = '2013-10-20' # date | Start date in YYYY-MM-DD format. Defaults to today. (optional)
    end = '2013-10-20' # date | End date in YYYY-MM-DD format. Defaults to 14 days after the start date. (optional)
    filter = 'filter_example' # str | Controls the Who's Out calendar filter. By default (parameter omitted), results are limited to the set of employees defined by the authenticated user's saved Who's Out calendar filter (the same filter applied to their in-app Who's Out view). A user with no filter configured sees all employees; a user with a saved filter (e.g. by department, location, division) sees only the configured subset. Set to `off` to ignore the saved filter and return employee time-off entries for everyone — useful for admins or integrations that need the complete company-wide view, or to diagnose whether incomplete results are caused by the saved filter. Note: this parameter applies to employee `timeOff` entries only. `holiday` entries are filtered separately on a per-employee basis (holidays can be configured as visible to specific employees) and that filter is not affected by `filter: off`. (optional)

    try:
        # List Who’s Out
        api_response = api_instance.list_whos_out(accept_header_parameter=accept_header_parameter, start=start, end=end, filter=filter)
        print("The response of TimeOffApi->list_whos_out:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_whos_out: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **accept_header_parameter** | **str**| This endpoint can produce either JSON or XML. | [optional] 
 **start** | **date**| Start date in YYYY-MM-DD format. Defaults to today. | [optional] 
 **end** | **date**| End date in YYYY-MM-DD format. Defaults to 14 days after the start date. | [optional] 
 **filter** | **str**| Controls the Who&#39;s Out calendar filter. By default (parameter omitted), results are limited to the set of employees defined by the authenticated user&#39;s saved Who&#39;s Out calendar filter (the same filter applied to their in-app Who&#39;s Out view). A user with no filter configured sees all employees; a user with a saved filter (e.g. by department, location, division) sees only the configured subset. Set to &#x60;off&#x60; to ignore the saved filter and return employee time-off entries for everyone — useful for admins or integrations that need the complete company-wide view, or to diagnose whether incomplete results are caused by the saved filter. Note: this parameter applies to employee &#x60;timeOff&#x60; entries only. &#x60;holiday&#x60; entries are filtered separately on a per-employee basis (holidays can be configured as visible to specific employees) and that filter is not affected by &#x60;filter: off&#x60;. | [optional] 

### Return type

[**List[WhosOutEntry]**](WhosOutEntry.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A date-sorted list of employees who are out and company holidays. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |
**403** | The Who&#39;s Out feature is disabled for this account. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_whos_out_v1**
> WhosOutListResponseV1 list_whos_out_v1(start, end, filter=filter, direct_reports_only=direct_reports_only, include_persons=include_persons, page=page, page_size=page_size)

List Who's Out

Lists approved time off occurrences overlapping the requested date range, scoped to employees the caller can see. Results the caller lacks permission to view are silently excluded. Dates are interpreted in the company timezone. Results are sorted by start date ascending, then id ascending.

OAuth Scopes: time_off

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.whos_out_list_response_v1 import WhosOutListResponseV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    start = '2013-10-20' # date | Inclusive start date (YYYY-MM-DD). Interpreted in the company timezone.
    end = '2013-10-20' # date | Inclusive end date (YYYY-MM-DD). Must be on or after start; the range may not exceed 366 days.
    filter = 'filter_example' # str | OData filter expression applied to who's out results. Supported operators: `eq` (equals), `in` (value in list), `and` (combine clauses). Filterable fields: `employeeId` (int), `department` (int), `division` (int), `location` (int). Examples: `employeeId eq 42`, `department in (10, 20) and location eq 5`. (optional)
    direct_reports_only = False # bool | When true, restrict to time off for the caller's direct reports. Callers with no direct reports receive an empty result. (optional) (default to False)
    include_persons = False # bool | When true, embed a persons map of employee display data alongside results. (optional) (default to False)
    page = 1 # int | The page number to retrieve. (optional) (default to 1)
    page_size = 100 # int | The number of items to return per page. (optional) (default to 100)

    try:
        # List Who's Out
        api_response = api_instance.list_whos_out_v1(start, end, filter=filter, direct_reports_only=direct_reports_only, include_persons=include_persons, page=page, page_size=page_size)
        print("The response of TimeOffApi->list_whos_out_v1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->list_whos_out_v1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **start** | **date**| Inclusive start date (YYYY-MM-DD). Interpreted in the company timezone. | 
 **end** | **date**| Inclusive end date (YYYY-MM-DD). Must be on or after start; the range may not exceed 366 days. | 
 **filter** | **str**| OData filter expression applied to who&#39;s out results. Supported operators: &#x60;eq&#x60; (equals), &#x60;in&#x60; (value in list), &#x60;and&#x60; (combine clauses). Filterable fields: &#x60;employeeId&#x60; (int), &#x60;department&#x60; (int), &#x60;division&#x60; (int), &#x60;location&#x60; (int). Examples: &#x60;employeeId eq 42&#x60;, &#x60;department in (10, 20) and location eq 5&#x60;. | [optional] 
 **direct_reports_only** | **bool**| When true, restrict to time off for the caller&#39;s direct reports. Callers with no direct reports receive an empty result. | [optional] [default to False]
 **include_persons** | **bool**| When true, embed a persons map of employee display data alongside results. | [optional] [default to False]
 **page** | **int**| The page number to retrieve. | [optional] [default to 1]
 **page_size** | **int**| The number of items to return per page. | [optional] [default to 100]

### Return type

[**WhosOutListResponseV1**](WhosOutListResponseV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A paginated list of approved time off occurrences. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. Missing the time_off scope. |  -  |
**422** | Invalid query parameters (e.g. missing or malformed start/end, end before start, range over 366 days, pageSize outside 10-100, or an unsupported filter field). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **unassign_employee_time_off_policy**
> unassign_employee_time_off_policy(employee_id, assignment_id)

Unassign Employee Time Off Policy

Unassigns a time off policy from an employee. The assignment stops being current as of today; nothing is deleted, and the employee's historical balances and time off requests are preserved. Because the assignment is end-dated rather than removed, a subsequent `GET` of the employee's policies still returns it, under a new ID and carrying the past `endDate`. A future-dated assignment is unassigned as of its own effective date, and because it was never in force it leaves no historical record. Unassigning also ends any other assignment the employee holds in the same time off category that is scheduled to start after the unassignment date, so that they are not re-enrolled in that category later. An assignment whose `endDate` has already passed is left unchanged: it was only ever in force up to that date, and it still contributes to historical accrual. This operation is idempotent: it returns `204` whether or not an assignment was changed, including when no assignment carries the given ID, when the ID belongs to a different employee, and when the assignment is no longer live.

OAuth Scopes: time_off:policies.write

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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 56 # int | The employee ID.
    assignment_id = 56 # int | The policy assignment ID.

    try:
        # Unassign Employee Time Off Policy
        api_instance.unassign_employee_time_off_policy(employee_id, assignment_id)
    except Exception as e:
        print("Exception when calling TimeOffApi->unassign_employee_time_off_policy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **int**| The employee ID. | 
 **assignment_id** | **int**| The policy assignment ID. | 

### Return type

void (empty response body)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | The assignment was unassigned, or it was already not something that could be unassigned. No response body either way. |  -  |
**401** | Unauthorized. The credentials are missing or invalid. |  -  |
**403** | Forbidden. The authenticated user may not manage this employee&#39;s time off policy assignments. |  -  |
**404** | Employee not found. Note that an unknown assignment ID is a 204, not a 404 — only the employee in the path is checked for existence. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_employee_time_off_policy_assignment**
> EmployeeTimeOffPolicyAssignmentWithSupersededV1 update_employee_time_off_policy_assignment(employee_id, assignment_id, employee_time_off_update_policy_assignment_v1)

Update Employee Time Off Policy Assignment

Updates one of an employee's time off policy assignments using JSON Merge Patch semantics: a field left out of the body keeps its current value, and at least one of `policyId` and `effectiveDate` must be present. `policyId` reassigns the employee to another policy in the same time off category; reassigning to a policy in a different category is rejected, since that is an assignment for the other category and is created with `POST`. `effectiveDate` moves the date the assignment takes effect (the accrual basis date for accruing policies); it must not precede the employee's hire date, and on an assignment that has already ended it must not pass the end date. `endDate` is server managed and not accepted. The change is recorded the way the admin UI records it: the addressed assignment is kept as an audit copy with status `SUPERSEDED` and a new assignment carrying the requested policy and effective date takes its place, so the response's `id` differs from `assignmentId` whenever something changed. The superseded assignment keeps its own dates; it is an audit copy. The employee holds at most one assignment per category at any point in time and this call keeps that true: an assignment in the category that starts on or after the new effective date and no later than this assignment's end date is archived (no longer in effect, kept as history, whether or not it had already taken effect), and the assignment that preceded this one is re-ended at the day before the new effective date. Assignments that start after this one ends are not affected. Everything the call changed, the superseded assignment included, is returned in `supersededAssignments` in its post-write state; archived assignments are not listed anywhere else. Accruals for the category are recalculated from the earliest date the change affects. A body whose values equal the assignment's current values would change nothing and is refused with `409`, as on assign. Accepts both `application/merge-patch+json` and `application/json`.

OAuth Scopes: time_off:policies.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.employee_time_off_policy_assignment_with_superseded_v1 import EmployeeTimeOffPolicyAssignmentWithSupersededV1
from bamboohr_sdk.models.employee_time_off_update_policy_assignment_v1 import EmployeeTimeOffUpdatePolicyAssignmentV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    employee_id = 56 # int | The employee ID.
    assignment_id = 56 # int | The ID of the active policy assignment to update, as returned by the list endpoint.
    employee_time_off_update_policy_assignment_v1 = bamboohr_sdk.EmployeeTimeOffUpdatePolicyAssignmentV1() # EmployeeTimeOffUpdatePolicyAssignmentV1 | 

    try:
        # Update Employee Time Off Policy Assignment
        api_response = api_instance.update_employee_time_off_policy_assignment(employee_id, assignment_id, employee_time_off_update_policy_assignment_v1)
        print("The response of TimeOffApi->update_employee_time_off_policy_assignment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->update_employee_time_off_policy_assignment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **employee_id** | **int**| The employee ID. | 
 **assignment_id** | **int**| The ID of the active policy assignment to update, as returned by the list endpoint. | 
 **employee_time_off_update_policy_assignment_v1** | [**EmployeeTimeOffUpdatePolicyAssignmentV1**](EmployeeTimeOffUpdatePolicyAssignmentV1.md)|  | 

### Return type

[**EmployeeTimeOffPolicyAssignmentWithSupersededV1**](EmployeeTimeOffPolicyAssignmentWithSupersededV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/merge-patch+json, application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The assignment as it is after the update, under a new &#x60;id&#x60;, with &#x60;supersededAssignments&#x60; listing every assignment in the same category the write changed: the addressed assignment with status &#x60;SUPERSEDED&#x60; and its original dates, any re-ended preceding assignment with status &#x60;ACTIVE&#x60; and its new &#x60;endDate&#x60;, and any archived scheduled assignment with status &#x60;ARCHIVED&#x60;. Never empty: it always carries at least the superseded addressed assignment. |  -  |
**400** | Malformed request body. |  -  |
**401** | Unauthorized. The credentials are missing or invalid. |  -  |
**403** | Forbidden. The authenticated user may not manage this employee&#39;s time off policy assignments. |  -  |
**404** | Employee, assignment or replacement policy not found. An assignment id that belongs to another employee is reported as not found, as is a deleted replacement policy. Keeping the current policy never fails this way, even if that policy has since been deleted. |  -  |
**409** | The requested policy and effective date equal the assignment&#39;s current ones, so there is nothing to change. |  -  |
**422** | Invalid request data. &#x60;fields&#x60; names the offending property: an archived or superseded &#x60;assignmentId&#x60; (such assignments must stay as they are), neither &#x60;policyId&#x60; nor &#x60;effectiveDate&#x60; supplied (reported on &#x60;body&#x60;), a non-integer, non-positive or null &#x60;policyId&#x60;, a &#x60;policyId&#x60; in a different time off category, a malformed or null &#x60;effectiveDate&#x60;, an &#x60;effectiveDate&#x60; before the employee&#39;s hire date or after an ended assignment&#39;s end date, an employee with no hire date (reported on &#x60;effectiveDate&#x60;), an &#x60;endDate&#x60; in the body, or a category managed by an employer of record (reported on &#x60;policyId&#x60;). |  -  |
**500** | The update was written but could not be read back. The change exists and a &#x60;GET&#x60; of the employee&#39;s policies shows it; the original &#x60;assignmentId&#x60; is now superseded, so retrying the same request returns &#x60;422&#x60;. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_time_off_category**
> TimeOffCategoryV1 update_time_off_category(id, time_off_update_category_v1)

Update Time Off Category

Partially updates a time off category using JSON Merge Patch semantics. Only fields present in the request body are changed. Setting `enabled` to false disables the category and removes it from payroll; disabling an already disabled category is a no-op. Changing `unit` converts every existing balance, request, and history amount for the category and requires `hoursPerDay`. Category names are unique among all of the company's categories, including disabled and deleted ones, so renaming onto a name already in use returns a 409 identifying the category that holds it. Accepts both `application/merge-patch+json` and `application/json`.

OAuth Scopes: time_off:categories.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_category_v1 import TimeOffCategoryV1
from bamboohr_sdk.models.time_off_update_category_v1 import TimeOffUpdateCategoryV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off category ID.
    time_off_update_category_v1 = bamboohr_sdk.TimeOffUpdateCategoryV1() # TimeOffUpdateCategoryV1 | 

    try:
        # Update Time Off Category
        api_response = api_instance.update_time_off_category(id, time_off_update_category_v1)
        print("The response of TimeOffApi->update_time_off_category:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->update_time_off_category: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off category ID. | 
 **time_off_update_category_v1** | [**TimeOffUpdateCategoryV1**](TimeOffUpdateCategoryV1.md)|  | 

### Return type

[**TimeOffCategoryV1**](TimeOffCategoryV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/merge-patch+json, application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The updated time off category. |  -  |
**400** | Malformed request body. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller may not manage time off categories. |  -  |
**404** | The time off category does not exist. |  -  |
**409** | A time off category (possibly disabled or deleted) already uses the requested name. The &#x60;conflictingCategory&#x60; member identifies the category holding it so the caller can resolve the conflict. Nothing is changed. |  -  |
**422** | The request body failed validation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_time_off_policy**
> TimeOffPolicyV1 update_time_off_policy(id, time_off_update_policy_v1)

Update Time Off Policy

Partially updates a time off policy using JSON Merge Patch semantics. A supplied version replaces the complete accrual schedule by archiving overlapping versions and creating a new version, matching admin Edit Schedule.

OAuth Scopes: time_off:policies.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_policy_v1 import TimeOffPolicyV1
from bamboohr_sdk.models.time_off_update_policy_v1 import TimeOffUpdatePolicyV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off policy ID.
    time_off_update_policy_v1 = bamboohr_sdk.TimeOffUpdatePolicyV1() # TimeOffUpdatePolicyV1 | 

    try:
        # Update Time Off Policy
        api_response = api_instance.update_time_off_policy(id, time_off_update_policy_v1)
        print("The response of TimeOffApi->update_time_off_policy:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->update_time_off_policy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off policy ID. | 
 **time_off_update_policy_v1** | [**TimeOffUpdatePolicyV1**](TimeOffUpdatePolicyV1.md)|  | 

### Return type

[**TimeOffPolicyV1**](TimeOffPolicyV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/merge-patch+json, application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The updated time off policy. |  -  |
**400** | Malformed request body. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller may not manage time off policies. |  -  |
**404** | The time off policy does not exist. |  -  |
**409** | Another active policy in this category already uses the requested name. |  -  |
**422** | The request body failed validation, or attempted to change type or categoryId. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_time_off_request**
> TimeOffRequestV1 update_time_off_request(id, time_off_update_request_v1, return_actions=return_actions)

Update Time Off Request

Updates an existing time off request using JSON Merge Patch semantics: only the fields present in the body are changed, and `employeeNote` may be set to null to clear it. Accepts both `application/merge-patch+json` and `application/json`. 

Editing a request whose status is REQUESTED replaces the stored request and restarts its approval workflow, so the `id` in the response differs from the id in the path. That `id` is authoritative and should replace any id the client is holding; the id that was replaced returns 410 from then on. `requestedAt` is carried over from the replaced request, and editing a request whose status is APPROVED updates it in place, so `id` and `requestedAt` are both unchanged in that case.

Changing `startDate` or `endDate` requires sending `dailyAmounts` in the same request, so the per-day breakdown always covers the stored range. Omitting it returns 422; the server does not redistribute amounts on the caller's behalf.

OAuth Scopes: time_off:requests.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.time_off_request_v1 import TimeOffRequestV1
from bamboohr_sdk.models.time_off_update_request_v1 import TimeOffUpdateRequestV1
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    id = 56 # int | The time off request ID.
    time_off_update_request_v1 = bamboohr_sdk.TimeOffUpdateRequestV1() # TimeOffUpdateRequestV1 | 
    return_actions = False # bool | Set to `true` to include the `_links` block naming the state transitions available to the caller for this time off request. Also accepts `1`, `yes` and `on`. Omitted from the response by default. (optional) (default to False)

    try:
        # Update Time Off Request
        api_response = api_instance.update_time_off_request(id, time_off_update_request_v1, return_actions=return_actions)
        print("The response of TimeOffApi->update_time_off_request:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->update_time_off_request: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The time off request ID. | 
 **time_off_update_request_v1** | [**TimeOffUpdateRequestV1**](TimeOffUpdateRequestV1.md)|  | 
 **return_actions** | **bool**| Set to &#x60;true&#x60; to include the &#x60;_links&#x60; block naming the state transitions available to the caller for this time off request. Also accepts &#x60;1&#x60;, &#x60;yes&#x60; and &#x60;on&#x60;. Omitted from the response by default. | [optional] [default to False]

### Return type

[**TimeOffRequestV1**](TimeOffRequestV1.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/merge-patch+json, application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The updated time off request. Its &#x60;id&#x60; may differ from the id in the path. |  -  |
**400** | Malformed request body. |  -  |
**401** | Unauthorized. Missing or invalid authentication. |  -  |
**403** | Forbidden. The caller cannot edit time off for this employee. |  -  |
**404** | The time off request, or a newly supplied category, does not exist. |  -  |
**409** | The request is DENIED or CANCELED, or is APPROVED with a past start date and the caller lacks the edit-past-requests permission. |  -  |
**410** | The id refers to a request that a later edit replaced. Use the id returned by that edit. |  -  |
**422** | Invalid request data (e.g. invalid dates, an end date before the start date, or daily amounts outside the range). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_time_off_request_status**
> object update_time_off_request_status(request_id, request)

Update Time Off Request Status

Updates the status of an existing time off request. Valid statuses are `approved`, `denied` (or `declined`), and `canceled`. Owner/admins can approve out of turn by completing all workflow steps at once; other approvers complete only their current step. Deprecated: use the approvals, denials, or cancellations process resources under /api/v1/time-off/requests/{id} instead.

OAuth Scopes: private.mobile, time_off.write

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.request import Request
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
    api_instance = bamboohr_sdk.TimeOffApi(api_client)
    request_id = 'request_id_example' # str | The ID of the time off request to update.
    request = bamboohr_sdk.Request() # Request | 

    try:
        # Update Time Off Request Status
        api_response = api_instance.update_time_off_request_status(request_id, request)
        print("The response of TimeOffApi->update_time_off_request_status:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimeOffApi->update_time_off_request_status: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_id** | **str**| The ID of the time off request to update. | 
 **request** | [**Request**](Request.md)|  | 

### Return type

**object**

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json, application/xml
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The status has been updated successfully. The response body is an empty JSON object (&#x60;{}&#x60;) with &#x60;Content-Type: application/json&#x60;. |  -  |
**400** | If the posted XML is invalid or the status is not \&quot;approved\&quot;, \&quot;denied\&quot;, \&quot;canceled\&quot;, or \&quot;declined\&quot;. |  -  |
**401** | Unauthorized. Invalid API credentials. |  -  |
**403** | If the current user doesn\\&#39;t have access to change the status in this way. |  -  |
**404** | If the time off request ID doesn\\&#39;t exist. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

