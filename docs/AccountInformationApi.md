# bamboohr_sdk.AccountInformationApi

All URIs are relative to *https://companySubDomain.bamboohr.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_all_currency_types**](AccountInformationApi.md#get_all_currency_types) | **GET** /api/v1/meta/currency/types | Get All Currency Types
[**get_all_provinces**](AccountInformationApi.md#get_all_provinces) | **GET** /api/v1/meta/provinces | Get All Provinces
[**get_countries_options**](AccountInformationApi.md#get_countries_options) | **GET** /api/v1/meta/countries/options | Get Countries
[**get_country_by_id**](AccountInformationApi.md#get_country_by_id) | **GET** /api/v1/meta/countries/{id} | Get Country by ID
[**get_currency_conversions**](AccountInformationApi.md#get_currency_conversions) | **GET** /api/v1/meta/currency-conversions | Get Currency Conversion Rates
[**get_meta_company**](AccountInformationApi.md#get_meta_company) | **GET** /api/v1/meta/company | Get Company Properties
[**get_states_by_country_id**](AccountInformationApi.md#get_states_by_country_id) | **GET** /api/v1/meta/provinces/{countryId} | List States and Provinces for a Country by Country ID
[**get_timezone_by_id**](AccountInformationApi.md#get_timezone_by_id) | **GET** /api/v1/meta/timezones/{id} | Get Timezone by ID
[**get_timezone_by_zip**](AccountInformationApi.md#get_timezone_by_zip) | **GET** /api/v1/meta/timezones/by-zip/{zip} | Get Timezone by ZIP Code
[**list_bank_holidays**](AccountInformationApi.md#list_bank_holidays) | **GET** /api/v1/meta/bank-holidays | List Bank Holidays
[**list_industries**](AccountInformationApi.md#list_industries) | **GET** /api/v1/meta/industries | List Industries
[**list_timezones**](AccountInformationApi.md#list_timezones) | **GET** /api/v1/meta/timezones | List Timezones
[**list_users**](AccountInformationApi.md#list_users) | **GET** /api/v1/meta/users | List Users


# **get_all_currency_types**
> List[MetaCurrencyTypeItem] get_all_currency_types()

Get All Currency Types

Returns a JSON array of supported currency catalog entries. Each object includes `id`, `code`, `name`, `symbol` (display symbol), and `symbolPosition`—an integer discriminator: `0` = symbol before the amount (prefix) and `1` = after the amount (postfix), matching the values returned in the JSON body.

### Example

* Basic Authentication (basic):

```python
import bamboohr_sdk
from bamboohr_sdk.models.meta_currency_type_item import MetaCurrencyTypeItem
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

# Enter a context with an instance of the API client
with bamboohr_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)

    try:
        # Get All Currency Types
        api_response = api_instance.get_all_currency_types()
        print("The response of AccountInformationApi->get_all_currency_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->get_all_currency_types: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[MetaCurrencyTypeItem]**](MetaCurrencyTypeItem.md)

### Authorization

[basic](../README.md#basic)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 200 OK with a JSON array of currency objects, each with &#x60;id&#x60;, &#x60;code&#x60;, &#x60;name&#x60;, &#x60;symbol&#x60;, and &#x60;symbolPosition&#x60;. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_all_provinces**
> List[ProvinceItem] get_all_provinces()

Get All Provinces

Returns a flat list of all states and provinces across every country. Each entry includes a numeric ID, the countryId it belongs to, an abbreviation label (e.g. "UT"), an ISO 3166-2 code (e.g. "US-UT"), and a full name. Use the countryId field to filter client-side.

OAuth Scopes: meta

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.province_item import ProvinceItem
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)

    try:
        # Get All Provinces
        api_response = api_instance.get_all_provinces()
        print("The response of AccountInformationApi->get_all_provinces:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->get_all_provinces: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[ProvinceItem]**](ProvinceItem.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Flat array of all states/provinces across all countries. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_countries_options**
> CountriesOptionsResponse get_countries_options(iso_code=iso_code)

Get Countries

Returns a JSON array of every country in the catalog, or a single country object when `isoCode` is supplied. Each element has `id` (Country ID), `name` (Country Name), and `isoCode` (ISO 3166-1 alpha-2 code or null when unset).

OAuth Scopes: field, meta

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.countries_options_response import CountriesOptionsResponse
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)
    iso_code = 'iso_code_example' # str | ISO 3166-1 alpha-2 country code (exactly two letters). When present, returns the matching country as a single object instead of the full array. (optional)

    try:
        # Get Countries
        api_response = api_instance.get_countries_options(iso_code=iso_code)
        print("The response of AccountInformationApi->get_countries_options:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->get_countries_options: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **iso_code** | **str**| ISO 3166-1 alpha-2 country code (exactly two letters). When present, returns the matching country as a single object instead of the full array. | [optional] 

### Return type

[**CountriesOptionsResponse**](CountriesOptionsResponse.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | When &#x60;isoCode&#x60; is omitted: a JSON array of all country objects. When &#x60;isoCode&#x60; is provided: the matching country as a single object. |  -  |
**404** | No country found for the given &#x60;isoCode&#x60;. |  -  |
**422** | &#x60;isoCode&#x60; is present but malformed (not exactly two alpha characters). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_country_by_id**
> CountrySchema get_country_by_id(id)

Get Country by ID

Returns a single country from the catalog as a JSON object, identified by its numeric id. Each field matches the corresponding element returned by Get Countries (`get-countries-options`). Use this for a single country lookup by id. For ISO 3166-1 code lookup or the full country list, use Get Countries (`get-countries-options`) instead.

OAuth Scopes: meta

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.country_schema import CountrySchema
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)
    id = 'id_example' # str | Country id, as a numeric string. Obtain valid ids from the `id` field of Get Countries (`get-countries-options`).

    try:
        # Get Country by ID
        api_response = api_instance.get_country_by_id(id)
        print("The response of AccountInformationApi->get_country_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->get_country_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| Country id, as a numeric string. Obtain valid ids from the &#x60;id&#x60; field of Get Countries (&#x60;get-countries-options&#x60;). | 

### Return type

[**CountrySchema**](CountrySchema.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The requested country as a single JSON object. |  -  |
**422** | Invalid path id (not a positive integer). |  -  |
**404** | No country exists for the given id. |  -  |
**401** | Unauthorized. |  -  |
**403** | Forbidden. |  -  |
**500** | Internal server error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_currency_conversions**
> CurrencyConversionsResponse get_currency_conversions(base_currency=base_currency)

Get Currency Conversion Rates

Returns the latest currency conversion rate snapshot for a single base currency. The response is a single JSON object whose `rates` field is a map of ISO 4217 currency codes to conversion rates relative to the base currency; the base currency itself maps to `1`. The rate-map keys match the `code` values from **Get All Currency Types** (`get-all-currency-types`). A well-formed base currency code that has no stored snapshot returns 404 rather than an empty object.

OAuth Scopes: meta

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.currency_conversions_response import CurrencyConversionsResponse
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)
    base_currency = 'USD' # str | ISO 4217 alphabetic base currency code (for example USD or EUR). Case-insensitive; values are normalized to uppercase. Defaults to USD when omitted. A well-formed code with no stored rate snapshot returns 404. (optional) (default to 'USD')

    try:
        # Get Currency Conversion Rates
        api_response = api_instance.get_currency_conversions(base_currency=base_currency)
        print("The response of AccountInformationApi->get_currency_conversions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->get_currency_conversions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **base_currency** | **str**| ISO 4217 alphabetic base currency code (for example USD or EUR). Case-insensitive; values are normalized to uppercase. Defaults to USD when omitted. A well-formed code with no stored rate snapshot returns 404. | [optional] [default to &#39;USD&#39;]

### Return type

[**CurrencyConversionsResponse**](CurrencyConversionsResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Currency conversion rate snapshot retrieved successfully. Returns a single JSON object. |  -  |
**400** | The baseCurrency parameter was not a scalar string (for example an array was supplied). |  -  |
**422** | The baseCurrency parameter is not a valid 3-letter ISO 4217 alphabetic code. |  -  |
**404** | No conversion rate snapshot exists for the requested base currency. |  -  |
**401** | Unauthorized. |  -  |
**403** | Forbidden. |  -  |
**503** | The currency conversion rate store is temporarily unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_meta_company**
> MetaCompanyPropertiesResponse get_meta_company()

Get Company Properties

Get company properties including ID, name, domain, and base API URL. Provides essential company metadata for API access.

OAuth Scopes: company:info

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.meta_company_properties_response import MetaCompanyPropertiesResponse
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)

    try:
        # Get Company Properties
        api_response = api_instance.get_meta_company()
        print("The response of AccountInformationApi->get_meta_company:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->get_meta_company: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**MetaCompanyPropertiesResponse**](MetaCompanyPropertiesResponse.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Company id, name, domain, and baseApiUrl gateway URL. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_states_by_country_id**
> StateProvinceResponseSchema get_states_by_country_id(country_id)

List States and Provinces for a Country by Country ID

Returns the list of states or provinces for the specified country, sorted alphabetically by abbreviation (`options[].label`). Each item follows StateProvinceSchema: `label` is the subdivision abbreviation (e.g. "UT"), not the full name; `name` is the full subdivision name; `iso` is the ISO 3166-2 code (e.g. "US-UT"). Use a `countryId` from `GET /api/v1/meta/countries/options` (the `id` field on the row for the country) so it matches the countries list.

OAuth Scopes: field

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.state_province_response_schema import StateProvinceResponseSchema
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)
    country_id = 56 # int | Numeric id of the country, taken from the countries options list. Use the `id` of the target country from `GET /api/v1/meta/countries/options`.

    try:
        # List States and Provinces for a Country by Country ID
        api_response = api_instance.get_states_by_country_id(country_id)
        print("The response of AccountInformationApi->get_states_by_country_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->get_states_by_country_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **country_id** | **int**| Numeric id of the country, taken from the countries options list. Use the &#x60;id&#x60; of the target country from &#x60;GET /api/v1/meta/countries/options&#x60;. | 

### Return type

[**StateProvinceResponseSchema**](StateProvinceResponseSchema.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | List of states/provinces. The &#x60;options&#x60; array items match StateProvinceSchema; &#x60;label&#x60; is always the subdivision abbreviation used for sorting. |  -  |
**400** | The provided country ID is invalid. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_timezone_by_id**
> TimezoneResource get_timezone_by_id(id)

Get Timezone by ID

Retrieves a single timezone by its numeric ID. Returns the same timezone resource shape used by the list endpoint.

OAuth Scopes: meta

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.timezone_resource import TimezoneResource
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)
    id = 56 # int | The numeric ID of the timezone to retrieve.

    try:
        # Get Timezone by ID
        api_response = api_instance.get_timezone_by_id(id)
        print("The response of AccountInformationApi->get_timezone_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->get_timezone_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| The numeric ID of the timezone to retrieve. | 

### Return type

[**TimezoneResource**](TimezoneResource.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The timezone resource |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Timezone not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_timezone_by_zip**
> TimezoneResource get_timezone_by_zip(zip)

Get Timezone by ZIP Code

Retrieves the timezone for a US ZIP code. Returns the same timezone resource shape used by the list endpoint. Only US ZIP codes are supported; valid 5-digit ZIPs that are not present in our reference data return a 404.

OAuth Scopes: meta

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.timezone_resource import TimezoneResource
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)
    zip = '84604' # str | A 5-digit US ZIP code.

    try:
        # Get Timezone by ZIP Code
        api_response = api_instance.get_timezone_by_zip(zip)
        print("The response of AccountInformationApi->get_timezone_by_zip:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->get_timezone_by_zip: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **zip** | **str**| A 5-digit US ZIP code. | 

### Return type

[**TimezoneResource**](TimezoneResource.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The timezone resource |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | No timezone found for the provided ZIP code |  -  |
**422** | Invalid ZIP format |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_bank_holidays**
> List[BankHoliday] list_bank_holidays(year=year)

List Bank Holidays

Returns global bank holiday reference dates (US federal and related bank holidays maintained by BambooHR), not company-configured holidays. The response is a JSON array of holiday objects sorted by date in ascending order. Provide `year` to return only holidays whose dates fall within that calendar year; omit it to return the full multi-year reference set.

OAuth Scopes: meta

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.bank_holiday import BankHoliday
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)
    year = 56 # int | When set, only holidays whose dates fall in this calendar year are returned. When omitted, all bank holidays are returned. Values outside 1-9999 return 422. (optional)

    try:
        # List Bank Holidays
        api_response = api_instance.list_bank_holidays(year=year)
        print("The response of AccountInformationApi->list_bank_holidays:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->list_bank_holidays: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **year** | **int**| When set, only holidays whose dates fall in this calendar year are returned. When omitted, all bank holidays are returned. Values outside 1-9999 return 422. | [optional] 

### Return type

[**List[BankHoliday]**](BankHoliday.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Bank holidays retrieved successfully. Returns a JSON array of holiday objects sorted by date ascending; an empty array when no holidays match. |  -  |
**422** | Invalid query parameters. |  -  |
**401** | Unauthorized. |  -  |
**403** | Forbidden. |  -  |
**500** | Internal server error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_industries**
> List[Industry] list_industries()

List Industries

Returns every industry in BambooHR's reference data as a JSON array. To set a company's industry, pass a returned entry's `id` to Update Company Industry Codes (`put-company-industry-codes`).

OAuth Scopes: meta

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.industry import Industry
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)

    try:
        # List Industries
        api_response = api_instance.list_industries()
        print("The response of AccountInformationApi->list_industries:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->list_industries: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[Industry]**](Industry.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A JSON array of industry objects. |  -  |
**401** | Unauthorized. |  -  |
**403** | Forbidden. |  -  |
**500** | Internal server error. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_timezones**
> TimezoneListResponse list_timezones(page_size=page_size, page=page, sort=sort, select=select, filter=filter)

List Timezones

Retrieves a paginated list of timezones. Supports pagination, filtering, sorting, and field projection via OData query parameters.

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.timezone_list_response import TimezoneListResponse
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)
    page_size = 500 # int | The number of items to return per page. (optional) (default to 500)
    page = 1 # int | The page number to retrieve. (optional) (default to 1)
    sort = '' # str | Ordering by OData (Open Data Protocol) v4 specification (optional) (default to '')
    select = '' # str | Projection (field selection) by OData specification (optional) (default to '')
    filter = '' # str | Filter by an OData (Open Data Protocol) v4 specification (optional) (default to '')

    try:
        # List Timezones
        api_response = api_instance.list_timezones(page_size=page_size, page=page, sort=sort, select=select, filter=filter)
        print("The response of AccountInformationApi->list_timezones:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->list_timezones: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_size** | **int**| The number of items to return per page. | [optional] [default to 500]
 **page** | **int**| The page number to retrieve. | [optional] [default to 1]
 **sort** | **str**| Ordering by OData (Open Data Protocol) v4 specification | [optional] [default to &#39;&#39;]
 **select** | **str**| Projection (field selection) by OData specification | [optional] [default to &#39;&#39;]
 **filter** | **str**| Filter by an OData (Open Data Protocol) v4 specification | [optional] [default to &#39;&#39;]

### Return type

[**TimezoneListResponse**](TimezoneListResponse.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A paginated list of timezones |  -  |
**400** | Invalid query parameters |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_users**
> Dict[str, ListUsersResponseValue] list_users(accept_header_parameter=accept_header_parameter, status=status)

List Users

Returns all users for the company, optionally filtered by status. Each user entry includes a user ID, associated employee ID, name, email address (resolved in priority order: work, home, account), account status, and last login time when available.

Pass a comma-separated list of status values via the `status` query parameter to filter results. Valid values are `enabled` and `disabled`. If the parameter is omitted or contains only unrecognized values, users of all statuses are returned. Support admin accounts are always excluded from the response.

The response format is determined by the `Accept` request header. Send `Accept: application/json` to receive JSON; omit the header or send any other value to receive XML.

OAuth Scopes: user, user:management

### Example

* Basic Authentication (basic):
* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.list_users_response_value import ListUsersResponseValue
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
    api_instance = bamboohr_sdk.AccountInformationApi(api_client)
    accept_header_parameter = 'accept_header_parameter_example' # str | This endpoint can produce either JSON or XML. (optional)
    status = 'enabled' # str | Comma-separated list of statuses to filter by. Valid values: `enabled`, `disabled`. Defaults to returning users of all statuses when omitted or when no recognized value is provided. (optional)

    try:
        # List Users
        api_response = api_instance.list_users(accept_header_parameter=accept_header_parameter, status=status)
        print("The response of AccountInformationApi->list_users:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountInformationApi->list_users: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **accept_header_parameter** | **str**| This endpoint can produce either JSON or XML. | [optional] 
 **status** | **str**| Comma-separated list of statuses to filter by. Valid values: &#x60;enabled&#x60;, &#x60;disabled&#x60;. Defaults to returning users of all statuses when omitted or when no recognized value is provided. | [optional] 

### Return type

[**Dict[str, ListUsersResponseValue]**](ListUsersResponseValue.md)

### Authorization

[basic](../README.md#basic), [oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/xml

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | An object whose keys are user IDs (as strings) and whose values are user objects. When the Accept header requests XML, a &#x60;&lt;users&gt;&#x60; document is returned instead. |  -  |
**401** | Unauthorized. The API key is missing or invalid. |  -  |
**403** | Forbidden. The caller does not have permission to access this endpoint. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

