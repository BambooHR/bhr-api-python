# bamboohr_sdk.CompensationApi

All URIs are relative to *https://companySubDomain.bamboohr.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_equity_settings**](CompensationApi.md#get_equity_settings) | **GET** /api/v1/compensation/equity/settings | Get Company Equity Settings
[**list_compensation_tools**](CompensationApi.md#list_compensation_tools) | **GET** /api/v1/compensation/tools | List Available Compensation Tools
[**update_equity_settings**](CompensationApi.md#update_equity_settings) | **PUT** /api/v1/compensation/equity/settings | Update Company Equity Settings


# **get_equity_settings**
> CompensationEquitySettingsResponse get_equity_settings()

Get Company Equity Settings

Retrieves company-level equity settings including calculation type, valuation, shares, pricing, and vesting-related configuration.

OAuth Scopes: equity

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.compensation_equity_settings_response import CompensationEquitySettingsResponse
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
    api_instance = bamboohr_sdk.CompensationApi(api_client)

    try:
        # Get Company Equity Settings
        api_response = api_instance.get_equity_settings()
        print("The response of CompensationApi->get_equity_settings:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationApi->get_equity_settings: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**CompensationEquitySettingsResponse**](CompensationEquitySettingsResponse.md)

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

# **list_compensation_tools**
> CompensationToolsResponse list_compensation_tools()

List Available Compensation Tools

Returns the list of available compensation tools/settings for the company, including Levels & Bands, Compensation Benchmarking, Compensation Planning, and Total Rewards. Also returns upsell information if applicable.

OAuth Scopes: compensation_tools

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.compensation_tools_response import CompensationToolsResponse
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
    api_instance = bamboohr_sdk.CompensationApi(api_client)

    try:
        # List Available Compensation Tools
        api_response = api_instance.list_compensation_tools()
        print("The response of CompensationApi->list_compensation_tools:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationApi->list_compensation_tools: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**CompensationToolsResponse**](CompensationToolsResponse.md)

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

# **update_equity_settings**
> CompensationEquitySettingsResponse update_equity_settings(compensation_equity_settings_update_request)

Update Company Equity Settings

Updates company-level equity settings including calculation type, valuation, shares, pricing, and vesting-related configuration.

OAuth Scopes: equity.write

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.compensation_equity_settings_response import CompensationEquitySettingsResponse
from bamboohr_sdk.models.compensation_equity_settings_update_request import CompensationEquitySettingsUpdateRequest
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
    api_instance = bamboohr_sdk.CompensationApi(api_client)
    compensation_equity_settings_update_request = bamboohr_sdk.CompensationEquitySettingsUpdateRequest() # CompensationEquitySettingsUpdateRequest | 

    try:
        # Update Company Equity Settings
        api_response = api_instance.update_equity_settings(compensation_equity_settings_update_request)
        print("The response of CompensationApi->update_equity_settings:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompensationApi->update_equity_settings: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **compensation_equity_settings_update_request** | [**CompensationEquitySettingsUpdateRequest**](CompensationEquitySettingsUpdateRequest.md)|  | 

### Return type

[**CompensationEquitySettingsResponse**](CompensationEquitySettingsResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Settings updated successfully |  -  |
**400** | Bad request |  -  |
**403** | Forbidden |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

