# bamboohr_sdk.ChangeTrackingApi

All URIs are relative to *https://companySubDomain.bamboohr.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_changed_employee_ids**](ChangeTrackingApi.md#get_changed_employee_ids) | **GET** /api/v1/employees/changed | Get Changed Employee IDs
[**get_changed_employee_table_data**](ChangeTrackingApi.md#get_changed_employee_table_data) | **GET** /api/v1/employees/changed/tables/{table} | Get Changed Employee Table Data


# **get_changed_employee_ids**
> ChangedEmployeeIdsResponse get_changed_employee_ids(since, type=type)

Get Changed Employee IDs

Returns the IDs of employees whose data has changed since the given timestamp, so you can sync only those employees instead of downloading everyone. Each entry includes the employee ID, the type of change (Inserted, Updated, or Deleted), and the last-changed timestamp. Inserted and Deleted mean the employee was added or deleted; any other change, including adding or deleting a row in one of the employee's tables, is reported as Updated.

The last-changed timestamp moves on most changes to data stored for the employee, no matter who or what made the change. That includes changes made in BambooHR by users and through the API, and changes BambooHR makes automatically. For example:

- A future-dated job information, employment status, or compensation row taking effect. The timestamp moves on the effective date, not on the date the row was entered, even when the new row has the same values as the previous one. The employee's status (for example, Active to Inactive) can also change on that date.
- Imports, integrations, and payroll processing writing to the employee's record.
- Changes to employee data outside the standard fields and tables, such as time off policies and balance history, timesheet entries, pay stubs, tax and deduction settings, benefits, files, notes, goals, performance reviews, and approval requests. A pending approval request moves the timestamp before the requested change is applied.

Because of this, an employee can be returned when none of the fields you sync have changed. To find out what changed, compare the returned employee's data with your stored copy.

OAuth Scopes: public.integration, public.user

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.changed_employee_ids_response import ChangedEmployeeIdsResponse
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
    api_instance = bamboohr_sdk.ChangeTrackingApi(api_client)
    since = '2013-10-20T19:20:30+01:00' # datetime | ISO 8601 timestamp (URL-encoded). Only employees changed since this timestamp will be returned.
    type = 'type_example' # str | Filter by change type. If omitted, all change types are returned. (optional)

    try:
        # Get Changed Employee IDs
        api_response = api_instance.get_changed_employee_ids(since, type=type)
        print("The response of ChangeTrackingApi->get_changed_employee_ids:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChangeTrackingApi->get_changed_employee_ids: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **since** | **datetime**| ISO 8601 timestamp (URL-encoded). Only employees changed since this timestamp will be returned. | 
 **type** | **str**| Filter by change type. If omitted, all change types are returned. | [optional] 

### Return type

[**ChangedEmployeeIdsResponse**](ChangedEmployeeIdsResponse.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The latest change timestamp in the result set and a map of employees changed since the given timestamp. |  -  |
**400** | The since parameter is missing, is not a valid ISO 8601 date, or the type parameter is invalid. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_changed_employee_table_data**
> ChangedEmployeeTableDataResponse get_changed_employee_table_data(table, since)

Get Changed Employee Table Data

Returns table data for employees that have changed since the given timestamp. This is an optimization to avoid downloading all table data for all employees. It uses the same employee last-changed timestamp as Get Changed Employee IDs, so any change that moves that timestamp, including changes BambooHR makes automatically (such as a future-dated row taking effect), returns ALL of that employee's rows for the requested table, even if nothing in that table changed. Employees with no rows in the requested table are not returned. The response includes the table rows grouped by employee ID with their last-changed timestamps.

OAuth Scopes: employee, employee:assets, employee:compensation, employee:custom_fields, employee:custom_fields_encrypted, employee:education, employee:emergency_contacts, employee:job, sensitive_employee:creditcards

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.changed_employee_table_data_response import ChangedEmployeeTableDataResponse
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
    api_instance = bamboohr_sdk.ChangeTrackingApi(api_client)
    table = 'table_example' # str | The API name of the table to retrieve changed data for. See the TableName schema for valid standard values; custom tables use a `custom` prefix. Use GET /api/v1/meta/tables to discover the complete list.
    since = '2013-10-20T19:20:30+01:00' # datetime | ISO 8601 timestamp (URL-encoded). Only employees changed since this timestamp will be returned.

    try:
        # Get Changed Employee Table Data
        api_response = api_instance.get_changed_employee_table_data(table, since)
        print("The response of ChangeTrackingApi->get_changed_employee_table_data:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChangeTrackingApi->get_changed_employee_table_data: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **table** | **str**| The API name of the table to retrieve changed data for. See the TableName schema for valid standard values; custom tables use a &#x60;custom&#x60; prefix. Use GET /api/v1/meta/tables to discover the complete list. | 
 **since** | **datetime**| ISO 8601 timestamp (URL-encoded). Only employees changed since this timestamp will be returned. | 

### Return type

[**ChangedEmployeeTableDataResponse**](ChangedEmployeeTableDataResponse.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Changed table data for the specified table, grouped by employee ID. |  -  |
**400** | The since parameter is missing or is not a valid ISO 8601 date. |  -  |
**404** | The specified table does not exist. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

