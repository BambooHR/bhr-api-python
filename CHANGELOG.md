# Changelog

All notable changes to the BambooHR Python SDK are documented here.

This project follows [Semantic Versioning](https://semver.org/).

---

## [2.0.0] — Unreleased

Regenerated from the BambooHR OpenAPI spec published 2026-12-22.

### Breaking changes

- **Two methods kept their names but now call different endpoints.** Existing calls may fail or behave differently. To keep the old behavior, call the replacement:
  - `TimeTrackingApi.create_time_tracking_project`: use `create_time_tracking_project_legacy`
  - `TimeOffApi.list_employee_time_off_policies`: use `list_employee_time_off_policies_v1`
- **`TabularDataApi` and `LastChangeInformationApi` were removed.** Their methods moved to `EmployeeTablesApi` and `ChangeTrackingApi`.
- **All 19 break and break-policy methods** moved from `TimeTrackingApi` to `MealRestBreaksApi` with the same names.
- **49 other methods** moved or were renamed; see the table below.
- Some model classes, parameters and field types changed to match the new spec.

| 1.0.0 | 2.0.0 |
|---|---|
| `AccountInformationApi.call_5c5fb0f1211ae1c9451753f92f1053b6` | `AccountInformationApi.list_timezones` |
| `AccountInformationApi.list_fields` | `FieldMetadataApi.list_fields` |
| `AccountInformationApi.list_list_fields` | `FieldMetadataApi.list_list_fields` |
| `AccountInformationApi.list_tabular_fields` | `FieldMetadataApi.list_tabular_fields` |
| `AccountInformationApi.update_list_field_values` | `FieldMetadataApi.update_list_field_values` |
| `ApplicantTrackingApi.get_company_locations` | `ApplicantTrackingApi.list_company_locations` |
| `BenefitsApi.get_member_benefits` | `BenefitsApi.list_member_benefits` |
| `CompanyFilesApi.add_company_file_category` | `CompanyFilesApi.create_company_file_category` |
| `CustomReportsApi.get_by_report_id` | `CustomReportsApi.get_report_by_id` |
| `DatasetsApi.get_data_from_dataset` | `DatasetsApi.get_data_from_dataset_v1` |
| `DatasetsApi.get_datasets` | `DatasetsApi.list_datasets_v1` |
| `DatasetsApi.get_datasets_v12` | `DatasetsApi.list_datasets_v12` |
| `DatasetsApi.get_field_options` | `DatasetsApi.get_field_options_v1` |
| `DatasetsApi.get_fields_from_dataset` | `DatasetsApi.get_fields_from_dataset_v1` |
| `EmployeeFilesApi.add_employee_file_category` | `EmployeeFilesApi.create_employee_file_category` |
| `GoalsApi.get_can_create_goal` | `GoalsApi.get_goal_creation_permission` |
| `GoalsApi.get_goal_comments` | `GoalsApi.list_goal_comments` |
| `GoalsApi.get_goals` | `GoalsApi.list_goals` |
| `GoalsApi.get_goals_aggregate_v1_1` | `GoalsApi.get_goals_aggregate_v11` |
| `GoalsApi.get_goals_aggregate_v1_2` | `GoalsApi.get_goals_aggregate_v12` |
| `GoalsApi.get_goals_alignment_options` | `GoalsApi.get_alignable_goal_options` |
| `GoalsApi.get_goals_filters_v1_1` | `GoalsApi.get_goals_filters_v11` |
| `GoalsApi.get_goals_filters_v1_2` | `GoalsApi.get_goals_filters_v12` |
| `GoalsApi.get_goals_share_options` | `GoalsApi.list_goal_share_options` |
| `GoalsApi.post_close_goal` | `GoalsApi.close_goal` |
| `GoalsApi.post_goal` | `GoalsApi.create_goal` |
| `GoalsApi.post_goal_comment` | `GoalsApi.create_goal_comment` |
| `GoalsApi.post_reopen_goal` | `GoalsApi.reopen_goal` |
| `GoalsApi.put_goal_comment` | `GoalsApi.update_goal_comment` |
| `GoalsApi.put_goal_milestone_progress` | `GoalsApi.update_goal_milestone_progress` |
| `GoalsApi.put_goal_progress` | `GoalsApi.update_goal_progress` |
| `GoalsApi.put_goal_shared_with` | `GoalsApi.update_goal_sharing` |
| `GoalsApi.put_goal_v1` | `GoalsApi.update_goal_v1` |
| `GoalsApi.put_goal_v1_1` | `GoalsApi.update_goal_v11` |
| `LastChangeInformationApi.get_changed_employee_ids` | `ChangeTrackingApi.get_changed_employee_ids` |
| `TabularDataApi.create_table_row` | `EmployeeTablesApi.create_table_row_v1` |
| `TabularDataApi.create_table_row_v11` | `EmployeeTablesApi.create_table_row_v11` |
| `TabularDataApi.delete_employee_table_row` | `EmployeeTablesApi.delete_employee_table_row` |
| `TabularDataApi.get_changed_employee_table_data` | `ChangeTrackingApi.get_changed_employee_table_data` |
| `TabularDataApi.get_employee_table_data` | `EmployeeTablesApi.get_employee_table_data` |
| `TabularDataApi.update_table_row` | `EmployeeTablesApi.update_table_row_v1` |
| `TabularDataApi.update_table_row_v11` | `EmployeeTablesApi.update_table_row_v11` |
| `TimeOffApi.assign_time_off_policies` | `TimeOffApi.assign_time_off_policies_v1` |
| `TimeOffApi.assign_time_off_policies_v1_1` | `TimeOffApi.assign_time_off_policies_v11` |
| `TimeOffApi.list_employee_time_off_policies` | `TimeOffApi.list_employee_time_off_policies_v1` |
| `TimeOffApi.list_employee_time_off_policies_v1_1` | `TimeOffApi.list_employee_time_off_policies_v11` |
| `TimeTrackingApi.create_time_tracking_project` | `TimeTrackingApi.create_time_tracking_project_legacy` |
| `WebhooksApi.get_monitor_fields` | `WebhooksApi.list_monitor_fields` |
| `WebhooksApi.get_webhook_logs` | `WebhooksApi.list_webhook_logs` |

### Added

- New API classes: `AlertsApi`, `CalendarEventsApi`, `ChangeTrackingApi`, `CompanyApi`, `CompensationApi`, `CompensationBenchmarkingApi`, `CompensationPlanningApi`, `CustomFieldsApi`, `CustomTablesApi`, `EmployeeTablesApi`, `EmployeeVerificationApi`, `FieldMetadataApi`, `HolidaysApi`, `LocationsApi`, `MealRestBreaksApi`, `OnboardingApi`, `PayGradesBandsApi`, `RecognitionSettingsApi`, `SchedulingApi`, `TotalRewardsApi`

### Changed

- When an endpoint documents only an authentication scheme that the client has not configured, the SDK now sends the credentials it does have. API-key clients can call endpoints that the spec lists as OAuth-only, where the server allows it.

### Fixed

- Date-times in query strings no longer include fractional seconds, which the API rejected with a 400. This affected `get_changed_employee_ids` and `get_changed_employee_table_data`.
- Responses that differ from the spec in known ways (integers sent as strings, `[]` for empty or unset values, lists missing their wrapper object) are now converted instead of raising.

---

## [1.0.0] — Initial Release

### Added

#### Client & Authentication
- `BambooHRClient` — fluent builder for configuring authentication, company domain, retries, timeouts, and logging
- `AuthBuilder` — dedicated authentication builder supporting three modes:
  - API key (HTTP Basic Auth)
  - OAuth 2.0 bearer token
  - OAuth 2.0 with automatic token refresh
- `on_token_refresh` callback — notifies the application when OAuth tokens are refreshed so they can be persisted; the SDK itself does not store tokens
- `TokenManager` — tracks token expiration and triggers proactive refresh 5 minutes before expiry
- `BambooHRTokenRefreshProvider` — handles the token refresh HTTP request against the BambooHR token endpoint
- `OAuth2Middleware` — transparently injects refreshed tokens into outgoing requests

#### API Coverage
Auto-generated API classes covering all public BambooHR endpoints:
- `AccountInformationApi`
- `ApplicantTrackingApi`
- `BenefitsApi`
- `CompanyFilesApi`
- `CustomReportsApi`
- `DatasetsApi`
- `EmployeeFilesApi`
- `EmployeesApi`
- `GoalsApi`
- `HoursApi`
- `LastChangeInformationApi`
- `LoginApi`
- `PhotosApi`
- `ReportsApi`
- `TabularDataApi`
- `TimeOffApi`
- `TimeTrackingApi`
- `TrainingApi`
- `WebhookEventsApi`
- `WebhooksApi`
- `ManualApi` — hand-written client for making arbitrary HTTP requests while using the SDK's built-in authentication, error handling, retry logic, and logging

#### Reliability
- Automatic retry with exponential backoff (100 ms, 200 ms, 400 ms, …) on HTTP 408, 429, 504, and 598 responses; configurable via `with_retries()` (0–5, default 1)
- HTTPS enforcement — host URLs are automatically upgraded from `http://` to `https://`
- Custom `User-Agent` header (`BHR-SDK/{version}/Python`) on all requests
- Request ID extraction — `ApiException.request_id` is automatically populated from `x-request-id`, `x-bamboohr-request-id`, or `request-id` response headers

#### Error Handling
Typed exception hierarchy mapped to HTTP status codes:
- `ApiException` — base class for all API errors
- `ClientException` — base class for 4xx errors
- `ServerException` — base class for 5xx errors
- `BadRequestException` (400)
- `AuthenticationFailedException` (401)
- `PermissionDeniedException` (403)
- `ResourceNotFoundException` (404)
- `MethodNotAllowedException` (405)
- `RequestTimeoutException` (408)
- `ConflictException` (409)
- `PayloadTooLargeException` (413)
- `UnsupportedMediaTypeException` (415)
- `UnprocessableEntityException` (422)
- `RateLimitExceededException` (429)
- `InternalServerErrorException` (500)
- `NotImplementedException` (501)
- `BadGatewayException` (502)
- `ServiceUnavailableException` (503)
- `GatewayTimeoutException` (504)
- `InsufficientStorageException` (507)
- `NetworkReadTimeoutException` (598)

Each exception class includes `potential_causes()` and `debugging_tips()` static methods via `api_error_helper`.

#### Logging
- `SecureLogFilter` — automatically redacts sensitive headers (Authorization, API keys, cookies) and URL query parameters from log output
- SDK logs under the `bamboohr_sdk` logger name using Python's standard `logging` module
- `with_logging()` builder method for convenient log level and filter configuration

#### Models
- Auto-generated Pydantic v2 model classes for all API request and response types

#### Raw Responses
- Endpoints without a defined return type return `ApiResponse` instead of `None`, providing access to status code, headers, and raw response body

#### Documentation
- `README.md` — SDK overview, quick start, features, project structure, development setup
- `GETTING_STARTED.md` — installation, authentication setup, first API call, configuration options
- `AUTHENTICATION.md` — API key, OAuth 2.0, automatic token refresh, token storage callback, security best practices
- `docs/` — per-endpoint API reference for all generated API classes
- `examples/` — runnable examples:
  - `01_first_api_call.py` — API key authentication and basic API calls
  - `02_oauth_with_auto_refresh.py` — OAuth with automatic token refresh and persistent storage
  - `03_oauth_complete_flow.py` — full OAuth 2.0 authorization code flow
  - `04_error_handling.py` — exception types, retry configuration, error catalog
  - `05_common_api_patterns.py` — CRUD patterns across multiple APIs
  - `06_complete_application.py` — production-style application structure
  - `07_testing_patterns.py` — patterns for unit-testing code that uses the SDK
