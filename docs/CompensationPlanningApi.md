# bamboohr_sdk.CompensationPlanningApi

All URIs are relative to *https://companySubDomain.bamboohr.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**assign_compensation_planning_cycle_admins**](CompensationPlanningApi.md#assign_compensation_planning_cycle_admins) | **POST** /api/v1/compensation/planning_cycles/{id}/admins | Assign Cycle Admins
[**assign_compensation_planning_cycle_employees**](CompensationPlanningApi.md#assign_compensation_planning_cycle_employees) | **POST** /api/v1/compensation/planning_cycles/{id}/employees | Assign Employees to Cycle
[**complete_compensation_planning_cycle**](CompensationPlanningApi.md#complete_compensation_planning_cycle) | **PUT** /api/v1/compensation/planning_cycles/{id}/complete | Complete Compensation Planning Cycle
[**create_compensation_planning_cycle**](CompensationPlanningApi.md#create_compensation_planning_cycle) | **POST** /api/v1/compensation/planning_cycles | Create Compensation Planning Cycle
[**delete_compensation_planning_cycle**](CompensationPlanningApi.md#delete_compensation_planning_cycle) | **DELETE** /api/v1/compensation/planning_cycles/{id} | Delete Compensation Planning Cycle
[**export_compensation_planning_cycle_worksheet**](CompensationPlanningApi.md#export_compensation_planning_cycle_worksheet) | **GET** /api/v1/compensation/planning_cycles/{id}/worksheet/export | Export Compensation Planning Cycle Worksheet to CSV
[**get_compensation_planning_cycle**](CompensationPlanningApi.md#get_compensation_planning_cycle) | **GET** /api/v1/compensation/planning_cycles/{id} | Get Compensation Planning Cycle Details
[**get_compensation_planning_cycle_approvals**](CompensationPlanningApi.md#get_compensation_planning_cycle_approvals) | **GET** /api/v1/compensation/planning_cycles/{id}/approvals | Get Compensation Planning Approval Flows
[**get_compensation_planning_cycle_budgets**](CompensationPlanningApi.md#get_compensation_planning_cycle_budgets) | **GET** /api/v1/compensation/planning_cycles/{id}/budgets | Get Compensation Planning Cycle Budgets
[**get_compensation_planning_cycle_change_comm**](CompensationPlanningApi.md#get_compensation_planning_cycle_change_comm) | **GET** /api/v1/compensation/planning_cycles/{id}/change_comm | Get Change Communication Letter Details
[**get_compensation_planning_cycle_summary**](CompensationPlanningApi.md#get_compensation_planning_cycle_summary) | **GET** /api/v1/compensation/planning_cycles/{id}/summary | Get Compensation Planning Cycle Summary
[**get_compensation_planning_cycle_worksheet**](CompensationPlanningApi.md#get_compensation_planning_cycle_worksheet) | **GET** /api/v1/compensation/planning_cycles/{id}/worksheet | Get Compensation Planning Cycle Worksheet
[**import_compensation_planning_cycle_budget_breakdown**](CompensationPlanningApi.md#import_compensation_planning_cycle_budget_breakdown) | **POST** /api/v1/compensation/planning_cycles/{id}/budgets/import | Import Budget Breakdown
[**launch_compensation_planning_cycle**](CompensationPlanningApi.md#launch_compensation_planning_cycle) | **PUT** /api/v1/compensation/planning_cycles/{id}/launch | Launch Compensation Planning Cycle
[**list_compensation_planning_cycle_admins**](CompensationPlanningApi.md#list_compensation_planning_cycle_admins) | **GET** /api/v1/compensation/planning_cycles/{id}/admins | List Compensation Planning Cycle Admins
[**list_compensation_planning_cycle_employees**](CompensationPlanningApi.md#list_compensation_planning_cycle_employees) | **GET** /api/v1/compensation/planning_cycles/{id}/employees | List Employees in Compensation Planning Cycle
[**list_compensation_planning_cycles**](CompensationPlanningApi.md#list_compensation_planning_cycles) | **GET** /api/v1/compensation/planning_cycles | List Compensation Planning Cycles
[**send_compensation_planning_cycle_recommendations**](CompensationPlanningApi.md#send_compensation_planning_cycle_recommendations) | **POST** /api/v1/compensation/planning_cycles/{id}/recommendations/send | Send Recommendations to Next Stage
[**unassign_compensation_planning_cycle_admin**](CompensationPlanningApi.md#unassign_compensation_planning_cycle_admin) | **DELETE** /api/v1/compensation/planning_cycles/{id}/admins/{employeeId} | Unassign Cycle Admin
[**unassign_compensation_planning_cycle_approval_employee**](CompensationPlanningApi.md#unassign_compensation_planning_cycle_approval_employee) | **DELETE** /api/v1/compensation/planning_cycles/{id}/approvals/employee/{employeeId} | Unassign from Approval Flow
[**unassign_compensation_planning_cycle_employees**](CompensationPlanningApi.md#unassign_compensation_planning_cycle_employees) | **DELETE** /api/v1/compensation/planning_cycles/{id}/employees | Unassign Employees from Cycle
[**update_compensation_planning_cycle**](CompensationPlanningApi.md#update_compensation_planning_cycle) | **PUT** /api/v1/compensation/planning_cycles/{id} | Update Compensation Planning Cycle
[**update_compensation_planning_cycle_approval_flow**](CompensationPlanningApi.md#update_compensation_planning_cycle_approval_flow) | **PUT** /api/v1/compensation/planning_cycles/{id}/approvals/{templateId} | Update Approval Flow
[**update_compensation_planning_cycle_budget_breakdown**](CompensationPlanningApi.md#update_compensation_planning_cycle_budget_breakdown) | **PUT** /api/v1/compensation/planning_cycles/{id}/budgets/breakdown | Update Budget Breakdown
[**update_compensation_planning_cycle_budget_guidelines**](CompensationPlanningApi.md#update_compensation_planning_cycle_budget_guidelines) | **PUT** /api/v1/compensation/planning_cycles/{id}/budgets/guidelines | Update Budget Guidelines
[**update_compensation_planning_cycle_change_comm_template**](CompensationPlanningApi.md#update_compensation_planning_cycle_change_comm_template) | **PUT** /api/v1/compensation/planning_cycles/{id}/change_comm/template | Update Change Comm Template
[**update_compensation_planning_cycle_final_approver**](CompensationPlanningApi.md#update_compensation_planning_cycle_final_approver) | **POST** /api/v1/compensation/planning_cycles/{id}/approvals/final_approver/{employeeId} | Update Final Approver
[**update_compensation_planning_cycle_recommendations**](CompensationPlanningApi.md#update_compensation_planning_cycle_recommendations) | **POST** /api/v1/compensation/planning_cycles/{id}/recommendations | Update Recommendations


# **assign_compensation_planning_cycle_admins**
> AddCycleAdminsResponse assign_compensation_planning_cycle_admins(id, assign_compensation_planning_cycle_admins_request)

Assign Cycle Admins

Add one or more cycle admins by internal employee IDs.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.add_cycle_admins_response import AddCycleAdminsResponse
from bamboohr_sdk.models.assign_compensation_planning_cycle_admins_request import AssignCompensationPlanningCycleAdminsRequest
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    assign_compensation_planning_cycle_admins_request = bamboohr_sdk.AssignCompensationPlanningCycleAdminsRequest() # AssignCompensationPlanningCycleAdminsRequest | 

    try:
        # Assign Cycle Admins
        api_response = api_instance.assign_compensation_planning_cycle_admins(id, assign_compensation_planning_cycle_admins_request)
        print("The response of CompensationPlanningApi->assign_compensation_planning_cycle_admins:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->assign_compensation_planning_cycle_admins: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **assign_compensation_planning_cycle_admins_request** | [**AssignCompensationPlanningCycleAdminsRequest**](AssignCompensationPlanningCycleAdminsRequest.md)|  | 

### Return type

[**AddCycleAdminsResponse**](AddCycleAdminsResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Result of adding cycle admins |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **assign_compensation_planning_cycle_employees**
> assign_compensation_planning_cycle_employees(id, assign_compensation_planning_cycle_employees_request)

Assign Employees to Cycle

Add employees to a compensation planning cycle.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.assign_compensation_planning_cycle_employees_request import AssignCompensationPlanningCycleEmployeesRequest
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    assign_compensation_planning_cycle_employees_request = bamboohr_sdk.AssignCompensationPlanningCycleEmployeesRequest() # AssignCompensationPlanningCycleEmployeesRequest | Internal employee IDs to add

    try:
        # Assign Employees to Cycle
        api_instance.assign_compensation_planning_cycle_employees(id, assign_compensation_planning_cycle_employees_request)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->assign_compensation_planning_cycle_employees: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **assign_compensation_planning_cycle_employees_request** | [**AssignCompensationPlanningCycleEmployeesRequest**](AssignCompensationPlanningCycleEmployeesRequest.md)| Internal employee IDs to add | 

### Return type

void (empty response body)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Employees added successfully |  -  |
**400** | Invalid request data |  -  |
**403** | Insufficient permissions |  -  |
**404** | Resource not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **complete_compensation_planning_cycle**
> CompensationPlanningCycleCompleteResponse complete_compensation_planning_cycle(id)

Complete Compensation Planning Cycle

Complete a compensation planning cycle and finalize employee compensation records.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.compensation_planning_cycle_complete_response import CompensationPlanningCycleCompleteResponse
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 

    try:
        # Complete Compensation Planning Cycle
        api_response = api_instance.complete_compensation_planning_cycle(id)
        print("The response of CompensationPlanningApi->complete_compensation_planning_cycle:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->complete_compensation_planning_cycle: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**CompensationPlanningCycleCompleteResponse**](CompensationPlanningCycleCompleteResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Cycle completed successfully |  -  |
**403** | Insufficient permissions |  -  |
**404** | Resource not found |  -  |
**409** | Cycle cannot be completed |  -  |
**422** | Employees with pay rate errors |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_compensation_planning_cycle**
> CompensationPlanningCycleCreateResponse create_compensation_planning_cycle()

Create Compensation Planning Cycle

Create a new compensation planning cycle with default settings.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.compensation_planning_cycle_create_response import CompensationPlanningCycleCreateResponse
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)

    try:
        # Create Compensation Planning Cycle
        api_response = api_instance.create_compensation_planning_cycle()
        print("The response of CompensationPlanningApi->create_compensation_planning_cycle:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->create_compensation_planning_cycle: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**CompensationPlanningCycleCreateResponse**](CompensationPlanningCycleCreateResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Cycle created successfully |  -  |
**400** | Invalid request data |  -  |
**403** | Insufficient permissions |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_compensation_planning_cycle**
> delete_compensation_planning_cycle(id)

Delete Compensation Planning Cycle

Delete a compensation planning cycle.

OAuth Scopes: planning_cycles.write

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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 

    try:
        # Delete Compensation Planning Cycle
        api_instance.delete_compensation_planning_cycle(id)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->delete_compensation_planning_cycle: %s\n" % e)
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
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Cycle deleted successfully |  -  |
**403** | Insufficient permissions |  -  |
**404** | Resource not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **export_compensation_planning_cycle_worksheet**
> bytearray export_compensation_planning_cycle_worksheet(id, type=type)

Export Compensation Planning Cycle Worksheet to CSV

Download compensation planning worksheet data as a UTF-8 CSV (Excel-friendly BOM). Same row scope as GET worksheet; omit `type` for the default view. Columns stay the fixed legacy set, with Employee ID first, including when compensation planning v2 is on.

OAuth Scopes: planning_cycles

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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    type = 'type_example' # str | Worksheet context: recommendations, approvals, or overview (overview requires cycle admin). (optional)

    try:
        # Export Compensation Planning Cycle Worksheet to CSV
        api_response = api_instance.export_compensation_planning_cycle_worksheet(id, type=type)
        print("The response of CompensationPlanningApi->export_compensation_planning_cycle_worksheet:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->export_compensation_planning_cycle_worksheet: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **type** | **str**| Worksheet context: recommendations, approvals, or overview (overview requires cycle admin). | [optional] 

### Return type

**bytearray**

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | CSV file download |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**404** | Worksheet not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_compensation_planning_cycle**
> DetailsAndCurrencyResponseDataObject get_compensation_planning_cycle(id)

Get Compensation Planning Cycle Details

Get compensation planning cycle details and currency settings for a cycle.

OAuth Scopes: planning_cycles

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.details_and_currency_response_data_object import DetailsAndCurrencyResponseDataObject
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 

    try:
        # Get Compensation Planning Cycle Details
        api_response = api_instance.get_compensation_planning_cycle(id)
        print("The response of CompensationPlanningApi->get_compensation_planning_cycle:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->get_compensation_planning_cycle: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**DetailsAndCurrencyResponseDataObject**](DetailsAndCurrencyResponseDataObject.md)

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

# **get_compensation_planning_cycle_approvals**
> GroupedApprovalFlowsViewObject get_compensation_planning_cycle_approvals(id, group_by=group_by)

Get Compensation Planning Approval Flows

Get approval flows for the compensation planning cycle (grouped by department by default).

OAuth Scopes: planning_cycles

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.grouped_approval_flows_view_object import GroupedApprovalFlowsViewObject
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    group_by = 'group_by_example' # str | Optional grouping for flows (e.g. department) (optional)

    try:
        # Get Compensation Planning Approval Flows
        api_response = api_instance.get_compensation_planning_cycle_approvals(id, group_by=group_by)
        print("The response of CompensationPlanningApi->get_compensation_planning_cycle_approvals:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->get_compensation_planning_cycle_approvals: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **group_by** | **str**| Optional grouping for flows (e.g. department) | [optional] 

### Return type

[**GroupedApprovalFlowsViewObject**](GroupedApprovalFlowsViewObject.md)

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
**404** | Cycle not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_compensation_planning_cycle_budgets**
> CompensationPlanningBudgetsView get_compensation_planning_cycle_budgets(id)

Get Compensation Planning Cycle Budgets

Get budget guidelines and breakdown for the compensation planning cycle.

OAuth Scopes: planning_cycles

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.compensation_planning_budgets_view import CompensationPlanningBudgetsView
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 

    try:
        # Get Compensation Planning Cycle Budgets
        api_response = api_instance.get_compensation_planning_cycle_budgets(id)
        print("The response of CompensationPlanningApi->get_compensation_planning_cycle_budgets:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->get_compensation_planning_cycle_budgets: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**CompensationPlanningBudgetsView**](CompensationPlanningBudgetsView.md)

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

# **get_compensation_planning_cycle_change_comm**
> CompensationPlanningCycleChangeCommResponse get_compensation_planning_cycle_change_comm(id)

Get Change Communication Letter Details

Get change communication letter details for the compensation planning cycle.

A cycle's letter is either a single message or assembled from ordered sections, and `hasSections` says which. When `hasSections` is false, `changeCommunicationMessageText` is the stored single message. When it is true, that field is the assembled letter instead: the bodies of the sections this cycle can use, joined in stored order. Sections describing a compensation type the cycle does not run are left out, as are sections with no visible content. It is neither everything stored nor any one employee's letter. A section for a compensation type this cycle does not run reaches nobody, so it is excluded; but a recipient also reads only the sections their own award qualifies them for, so a cycle running more than one compensation type assembles more than any single employee is sent. `sections` reports every stored section regardless, with `isActive` marking the ones that reach anyone, and is the precise read. `sections` is read-only; the PUT to `change_comm/template` cannot write it and returns 409 on a cycle that has sections.

OAuth Scopes: planning_cycles

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.compensation_planning_cycle_change_comm_response import CompensationPlanningCycleChangeCommResponse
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 

    try:
        # Get Change Communication Letter Details
        api_response = api_instance.get_compensation_planning_cycle_change_comm(id)
        print("The response of CompensationPlanningApi->get_compensation_planning_cycle_change_comm:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->get_compensation_planning_cycle_change_comm: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**CompensationPlanningCycleChangeCommResponse**](CompensationPlanningCycleChangeCommResponse.md)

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

# **get_compensation_planning_cycle_summary**
> CompensationPlanningSummaryResponseDataObject get_compensation_planning_cycle_summary(id)

Get Compensation Planning Cycle Summary

Get compensation planning cycle summary (progress, stats).

OAuth Scopes: planning_cycles

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.compensation_planning_summary_response_data_object import CompensationPlanningSummaryResponseDataObject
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 

    try:
        # Get Compensation Planning Cycle Summary
        api_response = api_instance.get_compensation_planning_cycle_summary(id)
        print("The response of CompensationPlanningApi->get_compensation_planning_cycle_summary:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->get_compensation_planning_cycle_summary: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**CompensationPlanningSummaryResponseDataObject**](CompensationPlanningSummaryResponseDataObject.md)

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
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_compensation_planning_cycle_worksheet**
> WorksheetDetailsDataObject get_compensation_planning_cycle_worksheet(id, type=type)

Get Compensation Planning Cycle Worksheet

Get compensation planning worksheet details for the cycle (recommendations, approvals, or overview context). Omit `type` to use the default view for the current user.

OAuth Scopes: planning_cycles

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.worksheet_details_data_object import WorksheetDetailsDataObject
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    type = 'type_example' # str | Worksheet context: recommendations, approvals, or overview (overview requires cycle admin). (optional)

    try:
        # Get Compensation Planning Cycle Worksheet
        api_response = api_instance.get_compensation_planning_cycle_worksheet(id, type=type)
        print("The response of CompensationPlanningApi->get_compensation_planning_cycle_worksheet:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->get_compensation_planning_cycle_worksheet: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **type** | **str**| Worksheet context: recommendations, approvals, or overview (overview requires cycle admin). | [optional] 

### Return type

[**WorksheetDetailsDataObject**](WorksheetDetailsDataObject.md)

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

# **import_compensation_planning_cycle_budget_breakdown**
> BudgetBreakdownImportResponse import_compensation_planning_cycle_budget_breakdown(id, import_compensation_planning_cycle_budget_breakdown_request)

Import Budget Breakdown

Import budget breakdown from structured data and apply to allocations.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.budget_breakdown_import_response import BudgetBreakdownImportResponse
from bamboohr_sdk.models.import_compensation_planning_cycle_budget_breakdown_request import ImportCompensationPlanningCycleBudgetBreakdownRequest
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    import_compensation_planning_cycle_budget_breakdown_request = bamboohr_sdk.ImportCompensationPlanningCycleBudgetBreakdownRequest() # ImportCompensationPlanningCycleBudgetBreakdownRequest | Budget breakdown import data

    try:
        # Import Budget Breakdown
        api_response = api_instance.import_compensation_planning_cycle_budget_breakdown(id, import_compensation_planning_cycle_budget_breakdown_request)
        print("The response of CompensationPlanningApi->import_compensation_planning_cycle_budget_breakdown:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->import_compensation_planning_cycle_budget_breakdown: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **import_compensation_planning_cycle_budget_breakdown_request** | [**ImportCompensationPlanningCycleBudgetBreakdownRequest**](ImportCompensationPlanningCycleBudgetBreakdownRequest.md)| Budget breakdown import data | 

### Return type

[**BudgetBreakdownImportResponse**](BudgetBreakdownImportResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Budget breakdown imported successfully |  -  |
**400** | Invalid request data |  -  |
**403** | Insufficient permissions |  -  |
**404** | Resource not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **launch_compensation_planning_cycle**
> launch_compensation_planning_cycle(id)

Launch Compensation Planning Cycle

Launch a compensation planning cycle. Validates all cycle data and sets status to Live.

OAuth Scopes: planning_cycles.write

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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 

    try:
        # Launch Compensation Planning Cycle
        api_instance.launch_compensation_planning_cycle(id)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->launch_compensation_planning_cycle: %s\n" % e)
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
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Cycle launched successfully |  -  |
**400** | Invalid request data |  -  |
**403** | The caller cannot launch this cycle, or the cycle is no longer a draft because it has already been launched. &#x60;detail&#x60; says which, localized to the caller; a launch that has already happened is not worth retrying. |  -  |
**404** | Resource not found |  -  |
**409** | Cycle is not ready to launch. &#x60;stringErrorCode&#x60; is &#x60;CYCLE_NOT_READY&#x60; and &#x60;detail&#x60; carries the specific blocking reason: it names the first unmet launch requirement and counts any others, for example \&quot;Letter requires review. And 2 more.\&quot;. The text is localized to the caller and is meant to be shown to an admin, so branch on &#x60;stringErrorCode&#x60; rather than on &#x60;detail&#x60;. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_compensation_planning_cycle_admins**
> CompensationPlanningCycleAdminsResponse list_compensation_planning_cycle_admins(id)

List Compensation Planning Cycle Admins

List compensation planning cycle admins.

OAuth Scopes: planning_cycles

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.compensation_planning_cycle_admins_response import CompensationPlanningCycleAdminsResponse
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 

    try:
        # List Compensation Planning Cycle Admins
        api_response = api_instance.list_compensation_planning_cycle_admins(id)
        print("The response of CompensationPlanningApi->list_compensation_planning_cycle_admins:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->list_compensation_planning_cycle_admins: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**CompensationPlanningCycleAdminsResponse**](CompensationPlanningCycleAdminsResponse.md)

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

# **list_compensation_planning_cycle_employees**
> EmployeePickerResponseDataObject list_compensation_planning_cycle_employees(id)

List Employees in Compensation Planning Cycle

List employees in the compensation planning cycle (picker data: company roster and membership).

OAuth Scopes: planning_cycles

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.employee_picker_response_data_object import EmployeePickerResponseDataObject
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 

    try:
        # List Employees in Compensation Planning Cycle
        api_response = api_instance.list_compensation_planning_cycle_employees(id)
        print("The response of CompensationPlanningApi->list_compensation_planning_cycle_employees:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->list_compensation_planning_cycle_employees: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

### Return type

[**EmployeePickerResponseDataObject**](EmployeePickerResponseDataObject.md)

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

# **list_compensation_planning_cycles**
> CompensationPlanningCyclesListResponse list_compensation_planning_cycles()

List Compensation Planning Cycles

List all compensation planning cycles for the company, including status and employee counts.

OAuth Scopes: planning_cycles

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.compensation_planning_cycles_list_response import CompensationPlanningCyclesListResponse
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)

    try:
        # List Compensation Planning Cycles
        api_response = api_instance.list_compensation_planning_cycles()
        print("The response of CompensationPlanningApi->list_compensation_planning_cycles:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->list_compensation_planning_cycles: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**CompensationPlanningCyclesListResponse**](CompensationPlanningCyclesListResponse.md)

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

# **send_compensation_planning_cycle_recommendations**
> SendRecommendationsResponse send_compensation_planning_cycle_recommendations(id, send_compensation_planning_cycle_recommendations_request)

Send Recommendations to Next Stage

Send recommendations to the next approval stage for a specific approval flow template.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.send_compensation_planning_cycle_recommendations_request import SendCompensationPlanningCycleRecommendationsRequest
from bamboohr_sdk.models.send_recommendations_response import SendRecommendationsResponse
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    send_compensation_planning_cycle_recommendations_request = bamboohr_sdk.SendCompensationPlanningCycleRecommendationsRequest() # SendCompensationPlanningCycleRecommendationsRequest | 

    try:
        # Send Recommendations to Next Stage
        api_response = api_instance.send_compensation_planning_cycle_recommendations(id, send_compensation_planning_cycle_recommendations_request)
        print("The response of CompensationPlanningApi->send_compensation_planning_cycle_recommendations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->send_compensation_planning_cycle_recommendations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **send_compensation_planning_cycle_recommendations_request** | [**SendCompensationPlanningCycleRecommendationsRequest**](SendCompensationPlanningCycleRecommendationsRequest.md)|  | 

### Return type

[**SendRecommendationsResponse**](SendRecommendationsResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Recommendations sent successfully |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**409** | Conflict |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **unassign_compensation_planning_cycle_admin**
> RemoveCycleAdminSelfResponse unassign_compensation_planning_cycle_admin(id, employee_id)

Unassign Cycle Admin

Remove a cycle admin by internal employee ID. Full account admins cannot be removed.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.remove_cycle_admin_self_response import RemoveCycleAdminSelfResponse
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    employee_id = 'employee_id_example' # str | The internal employee ID of the cycle admin to remove.

    try:
        # Unassign Cycle Admin
        api_response = api_instance.unassign_compensation_planning_cycle_admin(id, employee_id)
        print("The response of CompensationPlanningApi->unassign_compensation_planning_cycle_admin:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->unassign_compensation_planning_cycle_admin: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **employee_id** | **str**| The internal employee ID of the cycle admin to remove. | 

### Return type

[**RemoveCycleAdminSelfResponse**](RemoveCycleAdminSelfResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Admin removed - current user removed themselves |  -  |
**204** | Cycle admin successfully removed |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **unassign_compensation_planning_cycle_approval_employee**
> GroupedApprovalFlowsViewObject unassign_compensation_planning_cycle_approval_employee(id, employee_id, group_by=group_by)

Unassign from Approval Flow

Remove an employee from all approval chains for a specific cycle.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.grouped_approval_flows_view_object import GroupedApprovalFlowsViewObject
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    employee_id = 'employee_id_example' # str | The internal employee ID of the employee to remove from the approval flow.
    group_by = 'group_by_example' # str | Optional grouping for returned flows (e.g. department) (optional)

    try:
        # Unassign from Approval Flow
        api_response = api_instance.unassign_compensation_planning_cycle_approval_employee(id, employee_id, group_by=group_by)
        print("The response of CompensationPlanningApi->unassign_compensation_planning_cycle_approval_employee:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->unassign_compensation_planning_cycle_approval_employee: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **employee_id** | **str**| The internal employee ID of the employee to remove from the approval flow. | 
 **group_by** | **str**| Optional grouping for returned flows (e.g. department) | [optional] 

### Return type

[**GroupedApprovalFlowsViewObject**](GroupedApprovalFlowsViewObject.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Updated approval flows after removal |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **unassign_compensation_planning_cycle_employees**
> unassign_compensation_planning_cycle_employees(id, unassign_compensation_planning_cycle_employees_request)

Unassign Employees from Cycle

Remove employees from a compensation planning cycle.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.unassign_compensation_planning_cycle_employees_request import UnassignCompensationPlanningCycleEmployeesRequest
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    unassign_compensation_planning_cycle_employees_request = bamboohr_sdk.UnassignCompensationPlanningCycleEmployeesRequest() # UnassignCompensationPlanningCycleEmployeesRequest | Internal employee IDs to remove

    try:
        # Unassign Employees from Cycle
        api_instance.unassign_compensation_planning_cycle_employees(id, unassign_compensation_planning_cycle_employees_request)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->unassign_compensation_planning_cycle_employees: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **unassign_compensation_planning_cycle_employees_request** | [**UnassignCompensationPlanningCycleEmployeesRequest**](UnassignCompensationPlanningCycleEmployeesRequest.md)| Internal employee IDs to remove | 

### Return type

void (empty response body)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Employees removed successfully |  -  |
**400** | Invalid request data |  -  |
**403** | Insufficient permissions |  -  |
**404** | Resource not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_compensation_planning_cycle**
> DetailsAndCurrencyResponseDataObject update_compensation_planning_cycle(id, details_and_currency_request_data_object)

Update Compensation Planning Cycle

Update compensation planning cycle details and currency settings.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.details_and_currency_request_data_object import DetailsAndCurrencyRequestDataObject
from bamboohr_sdk.models.details_and_currency_response_data_object import DetailsAndCurrencyResponseDataObject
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    details_and_currency_request_data_object = bamboohr_sdk.DetailsAndCurrencyRequestDataObject() # DetailsAndCurrencyRequestDataObject | Cycle details and currency settings to update

    try:
        # Update Compensation Planning Cycle
        api_response = api_instance.update_compensation_planning_cycle(id, details_and_currency_request_data_object)
        print("The response of CompensationPlanningApi->update_compensation_planning_cycle:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->update_compensation_planning_cycle: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **details_and_currency_request_data_object** | [**DetailsAndCurrencyRequestDataObject**](DetailsAndCurrencyRequestDataObject.md)| Cycle details and currency settings to update | 

### Return type

[**DetailsAndCurrencyResponseDataObject**](DetailsAndCurrencyResponseDataObject.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Cycle updated successfully |  -  |
**400** | Invalid request data |  -  |
**403** | Insufficient permissions |  -  |
**404** | Resource not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_compensation_planning_cycle_approval_flow**
> GroupedApprovalFlowsViewObject update_compensation_planning_cycle_approval_flow(id, template_id, update_compensation_planning_cycle_approval_flow_request, group_by=group_by)

Update Approval Flow

Update an approval flow for a compensation planning cycle. Allows modifying recommenders and approvers for a specific approval flow template.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.grouped_approval_flows_view_object import GroupedApprovalFlowsViewObject
from bamboohr_sdk.models.update_compensation_planning_cycle_approval_flow_request import UpdateCompensationPlanningCycleApprovalFlowRequest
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    template_id = 'template_id_example' # str | 
    update_compensation_planning_cycle_approval_flow_request = bamboohr_sdk.UpdateCompensationPlanningCycleApprovalFlowRequest() # UpdateCompensationPlanningCycleApprovalFlowRequest | 
    group_by = 'group_by_example' # str | Optional grouping for returned flows (e.g. department) (optional)

    try:
        # Update Approval Flow
        api_response = api_instance.update_compensation_planning_cycle_approval_flow(id, template_id, update_compensation_planning_cycle_approval_flow_request, group_by=group_by)
        print("The response of CompensationPlanningApi->update_compensation_planning_cycle_approval_flow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->update_compensation_planning_cycle_approval_flow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **template_id** | **str**|  | 
 **update_compensation_planning_cycle_approval_flow_request** | [**UpdateCompensationPlanningCycleApprovalFlowRequest**](UpdateCompensationPlanningCycleApprovalFlowRequest.md)|  | 
 **group_by** | **str**| Optional grouping for returned flows (e.g. department) | [optional] 

### Return type

[**GroupedApprovalFlowsViewObject**](GroupedApprovalFlowsViewObject.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Updated approval flows for the cycle |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_compensation_planning_cycle_budget_breakdown**
> update_compensation_planning_cycle_budget_breakdown(id, update_compensation_planning_cycle_budget_breakdown_request_inner)

Update Budget Breakdown

Save budget breakdown for a compensation planning cycle.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.update_compensation_planning_cycle_budget_breakdown_request_inner import UpdateCompensationPlanningCycleBudgetBreakdownRequestInner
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    update_compensation_planning_cycle_budget_breakdown_request_inner = [bamboohr_sdk.UpdateCompensationPlanningCycleBudgetBreakdownRequestInner()] # List[UpdateCompensationPlanningCycleBudgetBreakdownRequestInner] | Budget breakdown data

    try:
        # Update Budget Breakdown
        api_instance.update_compensation_planning_cycle_budget_breakdown(id, update_compensation_planning_cycle_budget_breakdown_request_inner)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->update_compensation_planning_cycle_budget_breakdown: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **update_compensation_planning_cycle_budget_breakdown_request_inner** | [**List[UpdateCompensationPlanningCycleBudgetBreakdownRequestInner]**](UpdateCompensationPlanningCycleBudgetBreakdownRequestInner.md)| Budget breakdown data | 

### Return type

void (empty response body)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Budget breakdown saved successfully |  -  |
**400** | Invalid request data |  -  |
**403** | Insufficient permissions |  -  |
**404** | Resource not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_compensation_planning_cycle_budget_guidelines**
> BudgetGuidelinesView update_compensation_planning_cycle_budget_guidelines(id, update_compensation_planning_cycle_budget_guidelines_request)

Update Budget Guidelines

Save budget guidelines for a compensation planning cycle.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.budget_guidelines_view import BudgetGuidelinesView
from bamboohr_sdk.models.update_compensation_planning_cycle_budget_guidelines_request import UpdateCompensationPlanningCycleBudgetGuidelinesRequest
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    update_compensation_planning_cycle_budget_guidelines_request = bamboohr_sdk.UpdateCompensationPlanningCycleBudgetGuidelinesRequest() # UpdateCompensationPlanningCycleBudgetGuidelinesRequest | Budget guideline settings

    try:
        # Update Budget Guidelines
        api_response = api_instance.update_compensation_planning_cycle_budget_guidelines(id, update_compensation_planning_cycle_budget_guidelines_request)
        print("The response of CompensationPlanningApi->update_compensation_planning_cycle_budget_guidelines:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->update_compensation_planning_cycle_budget_guidelines: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **update_compensation_planning_cycle_budget_guidelines_request** | [**UpdateCompensationPlanningCycleBudgetGuidelinesRequest**](UpdateCompensationPlanningCycleBudgetGuidelinesRequest.md)| Budget guideline settings | 

### Return type

[**BudgetGuidelinesView**](BudgetGuidelinesView.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Guidelines saved successfully |  -  |
**400** | Invalid request data |  -  |
**403** | Insufficient permissions |  -  |
**404** | Resource not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_compensation_planning_cycle_change_comm_template**
> SaveChangeCommTemplateResponse update_compensation_planning_cycle_change_comm_template(id, update_compensation_planning_cycle_change_comm_template_request)

Update Change Comm Template

Save the change communication email template for a compensation planning cycle.

Only applies to a cycle whose letter is a single message. On a cycle assembled from sections the letter body lives in those section rows, so this route returns 409 with `stringErrorCode` `CHANGE_COMM_SECTIONS_OWN_LETTER` and writes nothing at all, including the subject. Check `hasSections` on the `change_comm` GET to tell the two apart before writing.

A successful save also marks the cycle's change communications reviewed, which the launch route requires before it will move a cycle to Live. Supplying the letter body counts as having read it, so a cycle created and authored entirely through this API can be launched without a visit to the web UI. Only a save that succeeds and supplies something to read does this: a 409, a rejected request, a failed write, or a save whose subject and body are both empty leaves the cycle unreviewed. Clearing a letter is still allowed and still returns 200, but it cannot stand in for having read one, so a cycle cleared this way will refuse to launch until a real letter is saved. Re-saving is harmless and keeps the original review time. The response is unchanged either way.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.save_change_comm_template_response import SaveChangeCommTemplateResponse
from bamboohr_sdk.models.update_compensation_planning_cycle_change_comm_template_request import UpdateCompensationPlanningCycleChangeCommTemplateRequest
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    update_compensation_planning_cycle_change_comm_template_request = bamboohr_sdk.UpdateCompensationPlanningCycleChangeCommTemplateRequest() # UpdateCompensationPlanningCycleChangeCommTemplateRequest | 

    try:
        # Update Change Comm Template
        api_response = api_instance.update_compensation_planning_cycle_change_comm_template(id, update_compensation_planning_cycle_change_comm_template_request)
        print("The response of CompensationPlanningApi->update_compensation_planning_cycle_change_comm_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->update_compensation_planning_cycle_change_comm_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **update_compensation_planning_cycle_change_comm_template_request** | [**UpdateCompensationPlanningCycleChangeCommTemplateRequest**](UpdateCompensationPlanningCycleChangeCommTemplateRequest.md)|  | 

### Return type

[**SaveChangeCommTemplateResponse**](SaveChangeCommTemplateResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Template saved successfully |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**404** | No cycle with this id exists. |  -  |
**409** | This cycle&#39;s letter is assembled from sections, which this route cannot write. Nothing was written. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_compensation_planning_cycle_final_approver**
> GroupedApprovalFlowsViewObject update_compensation_planning_cycle_final_approver(id, employee_id, group_by=group_by)

Update Final Approver

Set or update the final approver for all approval flows in a cycle.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.grouped_approval_flows_view_object import GroupedApprovalFlowsViewObject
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    employee_id = 'employee_id_example' # str | The internal employee ID of the employee to set as final approver.
    group_by = 'group_by_example' # str | Optional grouping for returned flows (e.g. department) (optional)

    try:
        # Update Final Approver
        api_response = api_instance.update_compensation_planning_cycle_final_approver(id, employee_id, group_by=group_by)
        print("The response of CompensationPlanningApi->update_compensation_planning_cycle_final_approver:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->update_compensation_planning_cycle_final_approver: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **employee_id** | **str**| The internal employee ID of the employee to set as final approver. | 
 **group_by** | **str**| Optional grouping for returned flows (e.g. department) | [optional] 

### Return type

[**GroupedApprovalFlowsViewObject**](GroupedApprovalFlowsViewObject.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Updated approval flows for the cycle |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_compensation_planning_cycle_recommendations**
> SaveRecommendationResponse update_compensation_planning_cycle_recommendations(id, update_compensation_planning_cycle_recommendations_request)

Update Recommendations

Save compensation recommendations for an employee in a cycle.

OAuth Scopes: planning_cycles.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.save_recommendation_response import SaveRecommendationResponse
from bamboohr_sdk.models.update_compensation_planning_cycle_recommendations_request import UpdateCompensationPlanningCycleRecommendationsRequest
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
    api_instance = bamboohr_sdk.CompensationPlanningApi(api_client)
    id = 56 # int | 
    update_compensation_planning_cycle_recommendations_request = bamboohr_sdk.UpdateCompensationPlanningCycleRecommendationsRequest() # UpdateCompensationPlanningCycleRecommendationsRequest | 

    try:
        # Update Recommendations
        api_response = api_instance.update_compensation_planning_cycle_recommendations(id, update_compensation_planning_cycle_recommendations_request)
        print("The response of CompensationPlanningApi->update_compensation_planning_cycle_recommendations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationPlanningApi->update_compensation_planning_cycle_recommendations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **update_compensation_planning_cycle_recommendations_request** | [**UpdateCompensationPlanningCycleRecommendationsRequest**](UpdateCompensationPlanningCycleRecommendationsRequest.md)|  | 

### Return type

[**SaveRecommendationResponse**](SaveRecommendationResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Saved recommendation |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**409** | Conflict |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

