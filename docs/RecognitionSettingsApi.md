# bamboohr_sdk.RecognitionSettingsApi

All URIs are relative to *https://companySubDomain.bamboohr.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_celebration_template_image_download_url**](RecognitionSettingsApi.md#get_celebration_template_image_download_url) | **GET** /api/v1/community/recognition/settings/celebrations/{celebrationType}/template-images/{fileId}/download-url | Get a Celebration Template Image Download URL


# **get_celebration_template_image_download_url**
> RewardsAndRecognitionCelebrationTemplateImageDownloadUrlResponseV1 get_celebration_template_image_download_url(celebration_type, file_id)

Get a Celebration Template Image Download URL

Resolves a short-lived signed URL for an image referenced by the selected persisted celebration template. The fileId must appear on an image node in that template; arbitrary Files API identifiers are rejected.

OAuth Scopes: recognitions:manage

### Example

* OAuth Authentication (oauth):

```python
import bamboohr_sdk
from bamboohr_sdk.models.rewards_and_recognition_celebration_template_image_download_url_response_v1 import RewardsAndRecognitionCelebrationTemplateImageDownloadUrlResponseV1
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
    api_instance = bamboohr_sdk.RecognitionSettingsApi(api_client)
    celebration_type = 'celebration_type_example' # str | The celebration template containing the image
    file_id = 'file_id_example' # str | The Files API V2 fileId on an image node in the selected template

    try:
        # Get a Celebration Template Image Download URL
        api_response = api_instance.get_celebration_template_image_download_url(celebration_type, file_id)
        print("The response of RecognitionSettingsApi->get_celebration_template_image_download_url:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecognitionSettingsApi->get_celebration_template_image_download_url: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **celebration_type** | **str**| The celebration template containing the image | 
 **file_id** | **str**| The Files API V2 fileId on an image node in the selected template | 

### Return type

[**RewardsAndRecognitionCelebrationTemplateImageDownloadUrlResponseV1**](RewardsAndRecognitionCelebrationTemplateImageDownloadUrlResponseV1.md)

### Authorization

[oauth](../README.md#oauth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Signed download URL |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden — settings access denied or file not embedded in the selected template |  -  |
**404** | Unsupported celebration type |  -  |
**429** | Too many requests |  * Retry-After - Seconds to wait before retrying. <br>  |
**500** | Internal Server Error |  -  |
**503** | Files API unavailable — retriable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

