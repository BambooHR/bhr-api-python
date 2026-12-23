# bamboohr_sdk.CustomTablesApi

All URIs are relative to *https://companySubDomain.bamboohr.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_public_custom_table**](CustomTablesApi.md#create_public_custom_table) | **POST** /api/v1/hris/custom-tables | Create Custom Table
[**create_public_custom_table_field**](CustomTablesApi.md#create_public_custom_table_field) | **POST** /api/v1/hris/custom-tables/{customTableId}/fields | Create Custom Table Field
[**delete_public_custom_table_field**](CustomTablesApi.md#delete_public_custom_table_field) | **DELETE** /api/v1/hris/custom-tables/{customTableId}/fields/{fieldId} | Delete Custom Table Field
[**get_custom_table**](CustomTablesApi.md#get_custom_table) | **GET** /api/v1/hris/custom-tables/{customTableId} | Get Custom Table
[**list_custom_tables**](CustomTablesApi.md#list_custom_tables) | **GET** /api/v1/hris/custom-tables | List Custom Tables
[**reorder_public_custom_table_fields**](CustomTablesApi.md#reorder_public_custom_table_fields) | **PATCH** /api/v1/hris/custom-tables/{customTableId}/fields/reorder | Reorder Custom Table Fields
[**update_public_custom_table**](CustomTablesApi.md#update_public_custom_table) | **PUT** /api/v1/hris/custom-tables/{customTableId} | Update Custom Table


# **create_public_custom_table**
> CustomTableViewObject create_public_custom_table(custom_table_request)

Create Custom Table

Creates a new custom table together with its columns in a single request. The `tab` value is the target tab's page ID; use Custom Fields > List Custom Fields (`list-custom-fields`) to find the `pageId` of an existing field on the desired tab. Use this to create a table backed by multiple columns. For adding a column to a table that already exists, use Create Custom Table Field (`create-public-custom-table-field`) instead. For a single standalone field not backed by a table, use Custom Fields > Create Custom Field (`create-public-custom-field`) instead.

OAuth Scopes: employee:custom_fields.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.custom_table_request import CustomTableRequest
from bamboohr_sdk.models.custom_table_view_object import CustomTableViewObject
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
    api_instance = bamboohr_sdk.CustomTablesApi(api_client)
    custom_table_request = bamboohr_sdk.CustomTableRequest() # CustomTableRequest | 

    try:
        # Create Custom Table
        api_response = api_instance.create_public_custom_table(custom_table_request)
        print("The response of CustomTablesApi->create_public_custom_table:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTablesApi->create_public_custom_table: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_table_request** | [**CustomTableRequest**](CustomTableRequest.md)|  | 

### Return type

[**CustomTableViewObject**](CustomTableViewObject.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Custom table created. |  -  |
**401** | Unauthorized. |  -  |
**403** | Forbidden. |  -  |
**422** | Validation failed. |  -  |
**500** | Internal server error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_public_custom_table_field**
> CustomTableFieldViewObject create_public_custom_table_field(custom_table_id, custom_table_field_request)

Create Custom Table Field

Add a new column to an existing custom table; the new column is appended after the table's current columns. Requires the acting user to be an owner-admin. To create a table together with its initial columns, use Create Custom Table (`create-public-custom-table`) instead. To edit an existing column or replace the table's full column set, use Update Custom Table (`update-public-custom-table`) instead. For a single standalone field not backed by a table, use Custom Fields > Create Custom Field (`create-public-custom-field`) instead.

OAuth Scopes: employee:custom_fields.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.custom_table_field_request import CustomTableFieldRequest
from bamboohr_sdk.models.custom_table_field_view_object import CustomTableFieldViewObject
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
    api_instance = bamboohr_sdk.CustomTablesApi(api_client)
    custom_table_id = '123' # str | The ID of the custom table to add a field to.
    custom_table_field_request = bamboohr_sdk.CustomTableFieldRequest() # CustomTableFieldRequest | 

    try:
        # Create Custom Table Field
        api_response = api_instance.create_public_custom_table_field(custom_table_id, custom_table_field_request)
        print("The response of CustomTablesApi->create_public_custom_table_field:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTablesApi->create_public_custom_table_field: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_table_id** | **str**| The ID of the custom table to add a field to. | 
 **custom_table_field_request** | [**CustomTableFieldRequest**](CustomTableFieldRequest.md)|  | 

### Return type

[**CustomTableFieldViewObject**](CustomTableFieldViewObject.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Custom table field added. |  -  |
**401** | Unauthorized. |  -  |
**403** | Forbidden. |  -  |
**404** | Not found. |  -  |
**422** | Validation failed. |  -  |
**500** | Internal server error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_public_custom_table_field**
> delete_public_custom_table_field(custom_table_id, field_id)

Delete Custom Table Field

Deletes a single column from a custom table, including all data stored in it, and removes the field from any custom reports that reference it. This cannot be undone. Requires the acting user to be an owner-admin. Use this to remove one column; a 404 is returned when the table does not exist, when the field does not exist, or when the field exists but belongs to a different table, so repeating a delete returns 404 rather than succeeding. To replace the table's entire column set in a single request, use Update Custom Table (`update-public-custom-table`) instead. For a standalone field not backed by a table, use Custom Fields > Archive Custom Field (`archive-public-custom-field`) instead, which soft-archives the field rather than permanently deleting it.

OAuth Scopes: employee:custom_fields.write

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
    api_instance = bamboohr_sdk.CustomTablesApi(api_client)
    custom_table_id = '123' # str | The ID of the custom table to delete a field from.
    field_id = '456' # str | The ID of the custom table field to delete.

    try:
        # Delete Custom Table Field
        api_instance.delete_public_custom_table_field(custom_table_id, field_id)
    except Exception as e:
        print("Exception when calling CustomTablesApi->delete_public_custom_table_field: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_table_id** | **str**| The ID of the custom table to delete a field from. | 
 **field_id** | **str**| The ID of the custom table field to delete. | 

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
**204** | Custom table field deleted. |  -  |
**401** | Unauthorized. |  -  |
**403** | Forbidden. |  -  |
**404** | Not found. |  -  |
**422** | Validation failed. |  -  |
**500** | Internal server error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_custom_table**
> CustomFieldDefinitionResponseObject get_custom_table(custom_table_id)

Get Custom Table

Returns one custom table definition with its fields. IDs are strings and each has a numeric `legacyId` companion for legacy integrations. Use this for a known custom table ID. For browsing active custom tables, use List Custom Tables (`list-custom-tables`) instead.

OAuth Scopes: employee:custom_fields

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.custom_field_definition_response_object import CustomFieldDefinitionResponseObject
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
    api_instance = bamboohr_sdk.CustomTablesApi(api_client)
    custom_table_id = '123' # str | The ID of the custom table to retrieve

    try:
        # Get Custom Table
        api_response = api_instance.get_custom_table(custom_table_id)
        print("The response of CustomTablesApi->get_custom_table:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTablesApi->get_custom_table: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_table_id** | **str**| The ID of the custom table to retrieve | 

### Return type

[**CustomFieldDefinitionResponseObject**](CustomFieldDefinitionResponseObject.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Custom table definition. |  -  |
**401** | Unauthorized. |  -  |
**403** | Forbidden. |  -  |
**404** | Not found. |  -  |
**422** | Invalid argument. |  -  |
**500** | Internal server error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_custom_tables**
> CustomTablesListResponse list_custom_tables(page=page, page_size=page_size)

List Custom Tables

Returns a paginated list of active custom tables with their fields. IDs are strings and each has a numeric `legacyId` companion for legacy integrations. Use this for browsing active custom tables. For a known custom table ID, use Get Custom Table (`get-custom-table`) instead.

OAuth Scopes: employee:custom_fields

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.custom_tables_list_response import CustomTablesListResponse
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
    api_instance = bamboohr_sdk.CustomTablesApi(api_client)
    page = 1 # int | Page number to retrieve. Must be greater than or equal to 1. (optional) (default to 1)
    page_size = 100 # int | Maximum number of custom tables to return per page. (optional) (default to 100)

    try:
        # List Custom Tables
        api_response = api_instance.list_custom_tables(page=page, page_size=page_size)
        print("The response of CustomTablesApi->list_custom_tables:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTablesApi->list_custom_tables: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| Page number to retrieve. Must be greater than or equal to 1. | [optional] [default to 1]
 **page_size** | **int**| Maximum number of custom tables to return per page. | [optional] [default to 100]

### Return type

[**CustomTablesListResponse**](CustomTablesListResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Paginated list of active custom tables. |  -  |
**401** | Unauthorized. |  -  |
**403** | Forbidden. |  -  |
**422** | Invalid query parameters. |  -  |
**500** | Internal server error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **reorder_public_custom_table_fields**
> CustomTableViewObject reorder_public_custom_table_fields(custom_table_id, reorder_custom_table_fields_request)

Reorder Custom Table Fields

Reorder a custom table's columns. Requires the acting user to be an owner-admin. The `columns` array must include the ID of every field currently in the table; a partial list or an ID that does not belong to this table is rejected with a `422`. Any `id` in the request body is ignored; the table reordered is always the one identified by the path. Returns the full updated custom table, including all fields in their new order. Use this for a lightweight pure-reorder without resending field definitions; to add, remove, or edit fields while also reordering, use Update Custom Table (`update-public-custom-table`) instead.

OAuth Scopes: employee:custom_fields.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.custom_table_view_object import CustomTableViewObject
from bamboohr_sdk.models.reorder_custom_table_fields_request import ReorderCustomTableFieldsRequest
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
    api_instance = bamboohr_sdk.CustomTablesApi(api_client)
    custom_table_id = '123' # str | The ID of the custom table to reorder fields in.
    reorder_custom_table_fields_request = bamboohr_sdk.ReorderCustomTableFieldsRequest() # ReorderCustomTableFieldsRequest | 

    try:
        # Reorder Custom Table Fields
        api_response = api_instance.reorder_public_custom_table_fields(custom_table_id, reorder_custom_table_fields_request)
        print("The response of CustomTablesApi->reorder_public_custom_table_fields:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTablesApi->reorder_public_custom_table_fields: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_table_id** | **str**| The ID of the custom table to reorder fields in. | 
 **reorder_custom_table_fields_request** | [**ReorderCustomTableFieldsRequest**](ReorderCustomTableFieldsRequest.md)|  | 

### Return type

[**CustomTableViewObject**](CustomTableViewObject.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The reordered custom table object. |  -  |
**401** | Unauthorized. |  -  |
**403** | Forbidden. |  -  |
**404** | Not found. |  -  |
**422** | Validation failed. |  -  |
**500** | Internal server error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_public_custom_table**
> CustomTableViewObject update_public_custom_table(custom_table_id, custom_table_request)

Update Custom Table

Updates an existing custom table's metadata and, optionally, replaces its full set of columns. Requires the acting user to be an owner-admin. The `tab` value is the target tab's page ID; use Custom Fields > List Custom Fields (`list-custom-fields`) to find the `pageId` of an existing field on the desired tab — changing `tab` moves the table to that page. Any `id` in the request body is ignored; the table edited is always the one identified by the path. Omitted optional fields reset rather than persist: leaving out `allowEdits` resets it to `true`, and leaving out `sortOrderDirection` resets it to `desc`. Omitting `columns` leaves existing columns unchanged; including `columns` replaces the entire column set, deleting any existing column whose `id` is not present in the array — include a column's `id` to update it in place, or omit `id` to add a new column. To add a single column without resending the rest, use Create Custom Table Field (`create-public-custom-table-field`) instead; to delete a single column without resending the rest, use Delete Custom Table Field (`delete-public-custom-table-field`) instead; to reorder columns without resending field definitions, use Reorder Custom Table Fields (`reorder-public-custom-table-fields`) instead. A request that changes nothing returns the table unchanged rather than an error.

OAuth Scopes: employee:custom_fields.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.custom_table_request import CustomTableRequest
from bamboohr_sdk.models.custom_table_view_object import CustomTableViewObject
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
    api_instance = bamboohr_sdk.CustomTablesApi(api_client)
    custom_table_id = '123' # str | The ID of the custom table to edit.
    custom_table_request = bamboohr_sdk.CustomTableRequest() # CustomTableRequest | 

    try:
        # Update Custom Table
        api_response = api_instance.update_public_custom_table(custom_table_id, custom_table_request)
        print("The response of CustomTablesApi->update_public_custom_table:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTablesApi->update_public_custom_table: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_table_id** | **str**| The ID of the custom table to edit. | 
 **custom_table_request** | [**CustomTableRequest**](CustomTableRequest.md)|  | 

### Return type

[**CustomTableViewObject**](CustomTableViewObject.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The updated custom table object. |  -  |
**401** | Unauthorized. |  -  |
**403** | Forbidden. |  -  |
**404** | Not found. |  -  |
**422** | Validation failed. |  -  |
**500** | Internal server error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

