# BambooHR Python SDK

Official Python SDK for the [BambooHR API](https://documentation.bamboohr.com).

## Overview

The BambooHR Python SDK provides a type-safe, Pythonic interface to the BambooHR REST API. It includes auto-generated client classes covering all public API endpoints, a fluent builder for authentication and configuration, and production-ready features such as automatic token refresh, retry with exponential backoff, and secure logging.

## Requirements

- Python 3.10+

## Installation

```bash
pip install bamboohr-sdk
```

## Quick Start

```python
from bamboohr_sdk.client import BambooHRClient
from bamboohr_sdk.exceptions import ApiException

client = (
    BambooHRClient()
    .with_oauth("your-access-token")
    .for_company("your-company-subdomain")
    .build()
)

try:
    directory = client.employees().get_employees_directory()
    for emp in directory.employees or []:
        print(emp.get("displayName"))
except ApiException as e:
    print(f"API error ({e.status}): {e.reason}")
```

See [GETTING_STARTED.md](GETTING_STARTED.md) for a full walkthrough and [AUTHENTICATION.md](AUTHENTICATION.md) for all authentication options. **OAuth 2.0 is recommended for all partner integrations** — see the authentication guide for setup.

## Documentation

- [Getting Started Guide](GETTING_STARTED.md) — installation, first API call, configuration options
- [Authentication Guide](AUTHENTICATION.md) — OAuth 2.0 (recommended), API key, automatic token refresh
- [API Reference](docs/) — per-endpoint documentation for all API classes
- [Examples](examples/) — runnable examples covering common patterns
- [BambooHR API Docs](https://documentation.bamboohr.com/docs/getting-started)
- [Changelog](CHANGELOG.md)

## SDK Features

### Retry with Exponential Backoff

All API requests are automatically retried on transient failures (HTTP 408, 429, 504, 598). Configure via `BambooHRClient`:

```python
client = (
    BambooHRClient()
    .with_oauth("your-access-token")
    .for_company("your-company")
    .with_retries(3)  # 0–5, default 1
    .build()
)
```

### HTTPS Enforcement

All host URLs are automatically upgraded to HTTPS. Setting `host="http://..."` or `host="example.com"` will both resolve to `https://...`.

### Custom User-Agent

All requests include the header `User-Agent: BHR-SDK/{version}/Python`.

### Request ID Support

Exceptions automatically extract the request ID from response headers (`x-request-id`, `x-bamboohr-request-id`, or `request-id`) for easier debugging:

```python
try:
    api.some_endpoint()
except ApiException as e:
    print(e.request_id)  # Extracted from response headers
```

### Secure Logging

The SDK uses Python's `logging` module under the `bamboohr_sdk` logger name. Sensitive headers (Authorization, API keys, cookies) and URL query parameters are automatically redacted in log output.

```python
import logging
logging.getLogger("bamboohr_sdk").setLevel(logging.DEBUG)
```

### Raw Response for Void Endpoints

Endpoints without a defined return type return an `ApiResponse` object instead of `None`, giving access to status code, headers, and raw response data.

## API Endpoints

All URIs are relative to *https://companySubDomain.bamboohr.com*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*AccountInformationApi* | [**get_all_currency_types**](docs/AccountInformationApi.md#get_all_currency_types) | **GET** /api/v1/meta/currency/types | Get All Currency Types
*AccountInformationApi* | [**get_all_provinces**](docs/AccountInformationApi.md#get_all_provinces) | **GET** /api/v1/meta/provinces | Get All Provinces
*AccountInformationApi* | [**get_countries_options**](docs/AccountInformationApi.md#get_countries_options) | **GET** /api/v1/meta/countries/options | Get Countries
*AccountInformationApi* | [**get_country_by_id**](docs/AccountInformationApi.md#get_country_by_id) | **GET** /api/v1/meta/countries/{id} | Get Country by ID
*AccountInformationApi* | [**get_currency_conversions**](docs/AccountInformationApi.md#get_currency_conversions) | **GET** /api/v1/meta/currency-conversions | Get Currency Conversion Rates
*AccountInformationApi* | [**get_meta_company**](docs/AccountInformationApi.md#get_meta_company) | **GET** /api/v1/meta/company | Get Company Properties
*AccountInformationApi* | [**get_states_by_country_id**](docs/AccountInformationApi.md#get_states_by_country_id) | **GET** /api/v1/meta/provinces/{countryId} | List States and Provinces for a Country by Country ID
*AccountInformationApi* | [**get_timezone_by_id**](docs/AccountInformationApi.md#get_timezone_by_id) | **GET** /api/v1/meta/timezones/{id} | Get Timezone by ID
*AccountInformationApi* | [**get_timezone_by_zip**](docs/AccountInformationApi.md#get_timezone_by_zip) | **GET** /api/v1/meta/timezones/by-zip/{zip} | Get Timezone by ZIP Code
*AccountInformationApi* | [**list_bank_holidays**](docs/AccountInformationApi.md#list_bank_holidays) | **GET** /api/v1/meta/bank-holidays | List Bank Holidays
*AccountInformationApi* | [**list_industries**](docs/AccountInformationApi.md#list_industries) | **GET** /api/v1/meta/industries | List Industries
*AccountInformationApi* | [**list_timezones**](docs/AccountInformationApi.md#list_timezones) | **GET** /api/v1/meta/timezones | List Timezones
*AccountInformationApi* | [**list_users**](docs/AccountInformationApi.md#list_users) | **GET** /api/v1/meta/users | List Users
*AlertsApi* | [**create_alert_configuration**](docs/AlertsApi.md#create_alert_configuration) | **POST** /api/v1/alert-configurations | Create Alert Configuration
*AlertsApi* | [**get_alert_configuration**](docs/AlertsApi.md#get_alert_configuration) | **GET** /api/v1/alert-configurations/{id} | Get Alert Configuration
*AlertsApi* | [**list_alert_configurations**](docs/AlertsApi.md#list_alert_configurations) | **GET** /api/v1/alert-configurations | List Alert Configurations
*AlertsApi* | [**list_alert_templates**](docs/AlertsApi.md#list_alert_templates) | **GET** /api/v1/alerts | List Alert Templates
*AlertsApi* | [**replace_alert_configuration**](docs/AlertsApi.md#replace_alert_configuration) | **PUT** /api/v1/alert-configurations/{id} | Replace Alert Configuration
*ApplicantTrackingApi* | [**create_application_comment**](docs/ApplicantTrackingApi.md#create_application_comment) | **POST** /api/v1/applicant_tracking/applications/{applicationId}/comments | Create Job Application Comment
*ApplicantTrackingApi* | [**create_candidate**](docs/ApplicantTrackingApi.md#create_candidate) | **POST** /api/v1/applicant_tracking/application | Create Candidate
*ApplicantTrackingApi* | [**create_job_opening**](docs/ApplicantTrackingApi.md#create_job_opening) | **POST** /api/v1/applicant_tracking/job_opening | Create Job Opening
*ApplicantTrackingApi* | [**get_application_details**](docs/ApplicantTrackingApi.md#get_application_details) | **GET** /api/v1/applicant_tracking/applications/{applicationId} | Get Job Application Details
*ApplicantTrackingApi* | [**get_applications**](docs/ApplicantTrackingApi.md#get_applications) | **GET** /api/v1/applicant_tracking/applications | Get Job Applications
*ApplicantTrackingApi* | [**get_hiring_leads**](docs/ApplicantTrackingApi.md#get_hiring_leads) | **GET** /api/v1/applicant_tracking/hiring_leads | Get Hiring Leads
*ApplicantTrackingApi* | [**get_job_summaries**](docs/ApplicantTrackingApi.md#get_job_summaries) | **GET** /api/v1/applicant_tracking/jobs | Get Job Summaries
*ApplicantTrackingApi* | [**get_statuses**](docs/ApplicantTrackingApi.md#get_statuses) | **GET** /api/v1/applicant_tracking/statuses | Get Applicant Statuses
*ApplicantTrackingApi* | [**list_company_locations**](docs/ApplicantTrackingApi.md#list_company_locations) | **GET** /api/v1/applicant_tracking/locations | List Company Locations
*ApplicantTrackingApi* | [**update_applicant_status**](docs/ApplicantTrackingApi.md#update_applicant_status) | **POST** /api/v1/applicant_tracking/applications/{applicationId}/status | Update Applicant Status
*BenefitsApi* | [**create_employee_dependent**](docs/BenefitsApi.md#create_employee_dependent) | **POST** /api/v1/employeedependents | Create Employee Dependent
*BenefitsApi* | [**get_employee_dependent**](docs/BenefitsApi.md#get_employee_dependent) | **GET** /api/v1/employeedependents/{id} | Get Employee Dependent
*BenefitsApi* | [**list_benefit_coverages**](docs/BenefitsApi.md#list_benefit_coverages) | **GET** /api/v1/benefitcoverages | List Benefit Coverages
*BenefitsApi* | [**list_benefit_deduction_types**](docs/BenefitsApi.md#list_benefit_deduction_types) | **GET** /api/v1/benefits/settings/deduction_types/all | List Benefit Deduction Types
*BenefitsApi* | [**list_company_benefits**](docs/BenefitsApi.md#list_company_benefits) | **GET** /api/v1/benefit/company_benefit | List Company Benefits
*BenefitsApi* | [**list_employee_benefits**](docs/BenefitsApi.md#list_employee_benefits) | **GET** /api/v1/benefit/employee_benefit | List Employee Benefits
*BenefitsApi* | [**list_employee_dependents**](docs/BenefitsApi.md#list_employee_dependents) | **GET** /api/v1/employeedependents | List Employee Dependents
*BenefitsApi* | [**list_member_benefit_events**](docs/BenefitsApi.md#list_member_benefit_events) | **GET** /api/v1/benefit/member_benefit | List Member Benefit Events
*BenefitsApi* | [**list_member_benefits**](docs/BenefitsApi.md#list_member_benefits) | **GET** /api/v1/benefits/member-benefits | List Member Benefits
*BenefitsApi* | [**update_employee_dependent**](docs/BenefitsApi.md#update_employee_dependent) | **PUT** /api/v1/employeedependents/{id} | Update Employee Dependent
*CalendarEventsApi* | [**list_calendar_events**](docs/CalendarEventsApi.md#list_calendar_events) | **GET** /api/v1/calendar-events | List Calendar Events
*ChangeTrackingApi* | [**get_changed_employee_ids**](docs/ChangeTrackingApi.md#get_changed_employee_ids) | **GET** /api/v1/employees/changed | Get Changed Employee IDs
*ChangeTrackingApi* | [**get_changed_employee_table_data**](docs/ChangeTrackingApi.md#get_changed_employee_table_data) | **GET** /api/v1/employees/changed/tables/{table} | Get Changed Employee Table Data
*CompanyApi* | [**put_company_industry_codes**](docs/CompanyApi.md#put_company_industry_codes) | **PUT** /api/v1/company-profile-data/industry-codes | Update Company Industry Codes
*CompanyFilesApi* | [**create_company_file_category**](docs/CompanyFilesApi.md#create_company_file_category) | **POST** /api/v1/files/categories | Create Company File Category
*CompanyFilesApi* | [**delete_company_file**](docs/CompanyFilesApi.md#delete_company_file) | **DELETE** /api/v1/files/{fileId} | Delete Company File
*CompanyFilesApi* | [**get_company_file**](docs/CompanyFilesApi.md#get_company_file) | **GET** /api/v1/files/{fileId} | Get Company File
*CompanyFilesApi* | [**list_company_files**](docs/CompanyFilesApi.md#list_company_files) | **GET** /api/v1/files/view | Get Company Files and Categories
*CompanyFilesApi* | [**update_company_file**](docs/CompanyFilesApi.md#update_company_file) | **POST** /api/v1/files/{fileId} | Update Company File
*CompanyFilesApi* | [**upload_company_file**](docs/CompanyFilesApi.md#upload_company_file) | **POST** /api/v1/files | Upload Company File
*CompanyProfileApi* | [**get_company_profile_integrations**](docs/CompanyProfileApi.md#get_company_profile_integrations) | **GET** /api/v1/company-profile-integrations | Get Company Profile Integrations
*CompanyProfileApi* | [**patch_company_profile_company_information**](docs/CompanyProfileApi.md#patch_company_profile_company_information) | **PATCH** /api/v1/company-profile-data/company-information | Update Company Information (Phone, Address, Legal Name)
*CompanyProfileApi* | [**put_company_profile_display_name**](docs/CompanyProfileApi.md#put_company_profile_display_name) | **PUT** /api/v1/company-profile-data/display-name | Update Company Display Name
*CompensationApi* | [**get_equity_settings**](docs/CompensationApi.md#get_equity_settings) | **GET** /api/v1/compensation/equity/settings | Get Company Equity Settings
*CompensationApi* | [**list_compensation_tools**](docs/CompensationApi.md#list_compensation_tools) | **GET** /api/v1/compensation/tools | List Available Compensation Tools
*CompensationApi* | [**update_equity_settings**](docs/CompensationApi.md#update_equity_settings) | **PUT** /api/v1/compensation/equity/settings | Update Company Equity Settings
*CompensationBenchmarkingApi* | [**create_compensation_benchmark**](docs/CompensationBenchmarkingApi.md#create_compensation_benchmark) | **POST** /api/v1/compensation/benchmarks | Create Compensation Benchmark
*CompensationBenchmarkingApi* | [**create_compensation_benchmark_source**](docs/CompensationBenchmarkingApi.md#create_compensation_benchmark_source) | **POST** /api/v1/compensation/benchmarks/sources | Create Compensation Benchmark Source
*CompensationBenchmarkingApi* | [**delete_compensation_benchmark**](docs/CompensationBenchmarkingApi.md#delete_compensation_benchmark) | **DELETE** /api/v1/compensation/benchmarks/{id} | Delete Compensation Benchmark
*CompensationBenchmarkingApi* | [**delete_compensation_benchmark_source**](docs/CompensationBenchmarkingApi.md#delete_compensation_benchmark_source) | **DELETE** /api/v1/compensation/benchmarks/sources | Delete Compensation Benchmark Source
*CompensationBenchmarkingApi* | [**export_compensation_benchmark_details**](docs/CompensationBenchmarkingApi.md#export_compensation_benchmark_details) | **GET** /api/v1/compensation/benchmarks/details/export | Export Compensation Benchmark Details
*CompensationBenchmarkingApi* | [**get_compensation_benchmark_details**](docs/CompensationBenchmarkingApi.md#get_compensation_benchmark_details) | **GET** /api/v1/compensation/benchmarks/details | Get Compensation Benchmark Details
*CompensationBenchmarkingApi* | [**import_compensation_benchmarks**](docs/CompensationBenchmarkingApi.md#import_compensation_benchmarks) | **POST** /api/v1/compensation/benchmarks/import | Import Compensation Benchmarks From CSV
*CompensationBenchmarkingApi* | [**list_compensation_benchmark_sources**](docs/CompensationBenchmarkingApi.md#list_compensation_benchmark_sources) | **GET** /api/v1/compensation/benchmarks/sources | List Compensation Benchmark Sources
*CompensationBenchmarkingApi* | [**list_compensation_benchmarks**](docs/CompensationBenchmarkingApi.md#list_compensation_benchmarks) | **GET** /api/v1/compensation/benchmarks | List Compensation Benchmarks
*CompensationBenchmarkingApi* | [**update_compensation_benchmark**](docs/CompensationBenchmarkingApi.md#update_compensation_benchmark) | **PUT** /api/v1/compensation/benchmarks | Update Compensation Benchmark
*CompensationBenchmarkingApi* | [**update_compensation_benchmark_sources**](docs/CompensationBenchmarkingApi.md#update_compensation_benchmark_sources) | **PUT** /api/v1/compensation/benchmarks/sources | Update Compensation Benchmark Sources
*CompensationPlanningApi* | [**assign_compensation_planning_cycle_admins**](docs/CompensationPlanningApi.md#assign_compensation_planning_cycle_admins) | **POST** /api/v1/compensation/planning_cycles/{id}/admins | Assign Cycle Admins
*CompensationPlanningApi* | [**assign_compensation_planning_cycle_employees**](docs/CompensationPlanningApi.md#assign_compensation_planning_cycle_employees) | **POST** /api/v1/compensation/planning_cycles/{id}/employees | Assign Employees to Cycle
*CompensationPlanningApi* | [**complete_compensation_planning_cycle**](docs/CompensationPlanningApi.md#complete_compensation_planning_cycle) | **PUT** /api/v1/compensation/planning_cycles/{id}/complete | Complete Compensation Planning Cycle
*CompensationPlanningApi* | [**create_compensation_planning_cycle**](docs/CompensationPlanningApi.md#create_compensation_planning_cycle) | **POST** /api/v1/compensation/planning_cycles | Create Compensation Planning Cycle
*CompensationPlanningApi* | [**delete_compensation_planning_cycle**](docs/CompensationPlanningApi.md#delete_compensation_planning_cycle) | **DELETE** /api/v1/compensation/planning_cycles/{id} | Delete Compensation Planning Cycle
*CompensationPlanningApi* | [**export_compensation_planning_cycle_worksheet**](docs/CompensationPlanningApi.md#export_compensation_planning_cycle_worksheet) | **GET** /api/v1/compensation/planning_cycles/{id}/worksheet/export | Export Compensation Planning Cycle Worksheet to CSV
*CompensationPlanningApi* | [**get_compensation_planning_cycle**](docs/CompensationPlanningApi.md#get_compensation_planning_cycle) | **GET** /api/v1/compensation/planning_cycles/{id} | Get Compensation Planning Cycle Details
*CompensationPlanningApi* | [**get_compensation_planning_cycle_approvals**](docs/CompensationPlanningApi.md#get_compensation_planning_cycle_approvals) | **GET** /api/v1/compensation/planning_cycles/{id}/approvals | Get Compensation Planning Approval Flows
*CompensationPlanningApi* | [**get_compensation_planning_cycle_budgets**](docs/CompensationPlanningApi.md#get_compensation_planning_cycle_budgets) | **GET** /api/v1/compensation/planning_cycles/{id}/budgets | Get Compensation Planning Cycle Budgets
*CompensationPlanningApi* | [**get_compensation_planning_cycle_change_comm**](docs/CompensationPlanningApi.md#get_compensation_planning_cycle_change_comm) | **GET** /api/v1/compensation/planning_cycles/{id}/change_comm | Get Change Communication Letter Details
*CompensationPlanningApi* | [**get_compensation_planning_cycle_summary**](docs/CompensationPlanningApi.md#get_compensation_planning_cycle_summary) | **GET** /api/v1/compensation/planning_cycles/{id}/summary | Get Compensation Planning Cycle Summary
*CompensationPlanningApi* | [**get_compensation_planning_cycle_worksheet**](docs/CompensationPlanningApi.md#get_compensation_planning_cycle_worksheet) | **GET** /api/v1/compensation/planning_cycles/{id}/worksheet | Get Compensation Planning Cycle Worksheet
*CompensationPlanningApi* | [**import_compensation_planning_cycle_budget_breakdown**](docs/CompensationPlanningApi.md#import_compensation_planning_cycle_budget_breakdown) | **POST** /api/v1/compensation/planning_cycles/{id}/budgets/import | Import Budget Breakdown
*CompensationPlanningApi* | [**launch_compensation_planning_cycle**](docs/CompensationPlanningApi.md#launch_compensation_planning_cycle) | **PUT** /api/v1/compensation/planning_cycles/{id}/launch | Launch Compensation Planning Cycle
*CompensationPlanningApi* | [**list_compensation_planning_cycle_admins**](docs/CompensationPlanningApi.md#list_compensation_planning_cycle_admins) | **GET** /api/v1/compensation/planning_cycles/{id}/admins | List Compensation Planning Cycle Admins
*CompensationPlanningApi* | [**list_compensation_planning_cycle_employees**](docs/CompensationPlanningApi.md#list_compensation_planning_cycle_employees) | **GET** /api/v1/compensation/planning_cycles/{id}/employees | List Employees in Compensation Planning Cycle
*CompensationPlanningApi* | [**list_compensation_planning_cycles**](docs/CompensationPlanningApi.md#list_compensation_planning_cycles) | **GET** /api/v1/compensation/planning_cycles | List Compensation Planning Cycles
*CompensationPlanningApi* | [**send_compensation_planning_cycle_recommendations**](docs/CompensationPlanningApi.md#send_compensation_planning_cycle_recommendations) | **POST** /api/v1/compensation/planning_cycles/{id}/recommendations/send | Send Recommendations to Next Stage
*CompensationPlanningApi* | [**unassign_compensation_planning_cycle_admin**](docs/CompensationPlanningApi.md#unassign_compensation_planning_cycle_admin) | **DELETE** /api/v1/compensation/planning_cycles/{id}/admins/{employeeId} | Unassign Cycle Admin
*CompensationPlanningApi* | [**unassign_compensation_planning_cycle_approval_employee**](docs/CompensationPlanningApi.md#unassign_compensation_planning_cycle_approval_employee) | **DELETE** /api/v1/compensation/planning_cycles/{id}/approvals/employee/{employeeId} | Unassign from Approval Flow
*CompensationPlanningApi* | [**unassign_compensation_planning_cycle_employees**](docs/CompensationPlanningApi.md#unassign_compensation_planning_cycle_employees) | **DELETE** /api/v1/compensation/planning_cycles/{id}/employees | Unassign Employees from Cycle
*CompensationPlanningApi* | [**update_compensation_planning_cycle**](docs/CompensationPlanningApi.md#update_compensation_planning_cycle) | **PUT** /api/v1/compensation/planning_cycles/{id} | Update Compensation Planning Cycle
*CompensationPlanningApi* | [**update_compensation_planning_cycle_approval_flow**](docs/CompensationPlanningApi.md#update_compensation_planning_cycle_approval_flow) | **PUT** /api/v1/compensation/planning_cycles/{id}/approvals/{templateId} | Update Approval Flow
*CompensationPlanningApi* | [**update_compensation_planning_cycle_budget_breakdown**](docs/CompensationPlanningApi.md#update_compensation_planning_cycle_budget_breakdown) | **PUT** /api/v1/compensation/planning_cycles/{id}/budgets/breakdown | Update Budget Breakdown
*CompensationPlanningApi* | [**update_compensation_planning_cycle_budget_guidelines**](docs/CompensationPlanningApi.md#update_compensation_planning_cycle_budget_guidelines) | **PUT** /api/v1/compensation/planning_cycles/{id}/budgets/guidelines | Update Budget Guidelines
*CompensationPlanningApi* | [**update_compensation_planning_cycle_change_comm_template**](docs/CompensationPlanningApi.md#update_compensation_planning_cycle_change_comm_template) | **PUT** /api/v1/compensation/planning_cycles/{id}/change_comm/template | Update Change Comm Template
*CompensationPlanningApi* | [**update_compensation_planning_cycle_final_approver**](docs/CompensationPlanningApi.md#update_compensation_planning_cycle_final_approver) | **POST** /api/v1/compensation/planning_cycles/{id}/approvals/final_approver/{employeeId} | Update Final Approver
*CompensationPlanningApi* | [**update_compensation_planning_cycle_recommendations**](docs/CompensationPlanningApi.md#update_compensation_planning_cycle_recommendations) | **POST** /api/v1/compensation/planning_cycles/{id}/recommendations | Update Recommendations
*CustomFieldsApi* | [**add_custom_field_list_value**](docs/CustomFieldsApi.md#add_custom_field_list_value) | **POST** /api/v1/hris/custom-fields/{customFieldId}/list-values | Add Custom Field List Value
*CustomFieldsApi* | [**archive_public_custom_field**](docs/CustomFieldsApi.md#archive_public_custom_field) | **DELETE** /api/v1/hris/custom-fields/{customFieldId} | Archive Custom Field
*CustomFieldsApi* | [**create_public_custom_field**](docs/CustomFieldsApi.md#create_public_custom_field) | **POST** /api/v1/hris/custom-fields | Create Custom Field
*CustomFieldsApi* | [**delete_custom_field_list_value**](docs/CustomFieldsApi.md#delete_custom_field_list_value) | **DELETE** /api/v1/hris/custom-fields/{customFieldId}/list-values/{listValueId} | Delete Custom Field List Value
*CustomFieldsApi* | [**edit_custom_field_list_value**](docs/CustomFieldsApi.md#edit_custom_field_list_value) | **PATCH** /api/v1/hris/custom-fields/{customFieldId}/list-values/{listValueId} | Edit Custom Field List Value
*CustomFieldsApi* | [**edit_public_custom_field**](docs/CustomFieldsApi.md#edit_public_custom_field) | **PUT** /api/v1/hris/custom-fields/{customFieldId} | Edit Custom Field
*CustomFieldsApi* | [**get_custom_field**](docs/CustomFieldsApi.md#get_custom_field) | **GET** /api/v1/hris/custom-fields/{customFieldId} | Get Custom Field
*CustomFieldsApi* | [**list_archived_custom_fields**](docs/CustomFieldsApi.md#list_archived_custom_fields) | **GET** /api/v1/hris/custom-fields/archived | List Archived Custom Fields
*CustomFieldsApi* | [**list_custom_field_list_values**](docs/CustomFieldsApi.md#list_custom_field_list_values) | **GET** /api/v1/hris/custom-fields/{customFieldId}/list-values | List Custom Field List Values
*CustomFieldsApi* | [**list_custom_field_types**](docs/CustomFieldsApi.md#list_custom_field_types) | **GET** /api/v1/hris/custom-fields/types | List Custom Field Types
*CustomFieldsApi* | [**list_custom_fields**](docs/CustomFieldsApi.md#list_custom_fields) | **GET** /api/v1/hris/custom-fields | List Custom Fields
*CustomFieldsApi* | [**unarchive_public_custom_fields**](docs/CustomFieldsApi.md#unarchive_public_custom_fields) | **POST** /api/v1/hris/custom-fields/unarchive | Unarchive Custom Fields
*CustomReportsApi* | [**get_legacy_report_field_map**](docs/CustomReportsApi.md#get_legacy_report_field_map) | **GET** /api/v1/custom-reports/legacy-field-map | Get Legacy Report Field Map
*CustomReportsApi* | [**get_legacy_report_id_map**](docs/CustomReportsApi.md#get_legacy_report_id_map) | **GET** /api/v1/custom-reports/legacy-id-map | Get Legacy Report ID Map
*CustomReportsApi* | [**get_report_by_id**](docs/CustomReportsApi.md#get_report_by_id) | **GET** /api/v1/custom-reports/{reportId} | Get Report by ID
*CustomReportsApi* | [**list_reports**](docs/CustomReportsApi.md#list_reports) | **GET** /api/v1/custom-reports | List Reports
*CustomTablesApi* | [**create_public_custom_table**](docs/CustomTablesApi.md#create_public_custom_table) | **POST** /api/v1/hris/custom-tables | Create Custom Table
*CustomTablesApi* | [**create_public_custom_table_field**](docs/CustomTablesApi.md#create_public_custom_table_field) | **POST** /api/v1/hris/custom-tables/{customTableId}/fields | Create Custom Table Field
*CustomTablesApi* | [**delete_public_custom_table_field**](docs/CustomTablesApi.md#delete_public_custom_table_field) | **DELETE** /api/v1/hris/custom-tables/{customTableId}/fields/{fieldId} | Delete Custom Table Field
*CustomTablesApi* | [**get_custom_table**](docs/CustomTablesApi.md#get_custom_table) | **GET** /api/v1/hris/custom-tables/{customTableId} | Get Custom Table
*CustomTablesApi* | [**list_custom_tables**](docs/CustomTablesApi.md#list_custom_tables) | **GET** /api/v1/hris/custom-tables | List Custom Tables
*CustomTablesApi* | [**reorder_public_custom_table_fields**](docs/CustomTablesApi.md#reorder_public_custom_table_fields) | **PATCH** /api/v1/hris/custom-tables/{customTableId}/fields/reorder | Reorder Custom Table Fields
*CustomTablesApi* | [**update_public_custom_table**](docs/CustomTablesApi.md#update_public_custom_table) | **PUT** /api/v1/hris/custom-tables/{customTableId} | Update Custom Table
*DatasetsApi* | [**get_data_from_dataset_v1**](docs/DatasetsApi.md#get_data_from_dataset_v1) | **POST** /api/v1/datasets/{datasetName} | Get Data from Dataset (v1)
*DatasetsApi* | [**get_data_from_dataset_v2**](docs/DatasetsApi.md#get_data_from_dataset_v2) | **POST** /api/v2/datasets/{datasetName}/data | Get Data from Dataset (v2)
*DatasetsApi* | [**get_field_options_v1**](docs/DatasetsApi.md#get_field_options_v1) | **POST** /api/v1/datasets/{datasetName}/field-options | Get Field Options (v1)
*DatasetsApi* | [**get_field_options_v12**](docs/DatasetsApi.md#get_field_options_v12) | **POST** /api/v1_2/datasets/{datasetName}/field-options | Get Field Options (v1.2)
*DatasetsApi* | [**get_fields_from_dataset_v1**](docs/DatasetsApi.md#get_fields_from_dataset_v1) | **GET** /api/v1/datasets/{datasetName}/fields | Get Fields from Dataset (v1)
*DatasetsApi* | [**get_fields_from_dataset_v12**](docs/DatasetsApi.md#get_fields_from_dataset_v12) | **GET** /api/v1_2/datasets/{datasetName}/fields | Get Fields from Dataset (v1.2)
*DatasetsApi* | [**list_datasets_v1**](docs/DatasetsApi.md#list_datasets_v1) | **GET** /api/v1/datasets | List Datasets (v1)
*DatasetsApi* | [**list_datasets_v12**](docs/DatasetsApi.md#list_datasets_v12) | **GET** /api/v1_2/datasets | List Datasets (v1.2)
*EmployeeFilesApi* | [**create_employee_file_category**](docs/EmployeeFilesApi.md#create_employee_file_category) | **POST** /api/v1/employees/files/categories | Create Employee File Category
*EmployeeFilesApi* | [**delete_employee_file**](docs/EmployeeFilesApi.md#delete_employee_file) | **DELETE** /api/v1/employees/{id}/files/{fileId} | Delete Employee File
*EmployeeFilesApi* | [**get_employee_file**](docs/EmployeeFilesApi.md#get_employee_file) | **GET** /api/v1/employees/{id}/files/{fileId} | Get Employee File
*EmployeeFilesApi* | [**list_employee_files**](docs/EmployeeFilesApi.md#list_employee_files) | **GET** /api/v1/employees/{id}/files/view | List Employee Files
*EmployeeFilesApi* | [**update_employee_file**](docs/EmployeeFilesApi.md#update_employee_file) | **POST** /api/v1/employees/{id}/files/{fileId} | Update Employee File
*EmployeeFilesApi* | [**upload_employee_file**](docs/EmployeeFilesApi.md#upload_employee_file) | **POST** /api/v1/employees/{id}/files | Upload Employee File
*EmployeeTablesApi* | [**create_table_row_v1**](docs/EmployeeTablesApi.md#create_table_row_v1) | **POST** /api/v1/employees/{id}/tables/{table} | Create Table Row (v1)
*EmployeeTablesApi* | [**create_table_row_v11**](docs/EmployeeTablesApi.md#create_table_row_v11) | **POST** /api/v1_1/employees/{id}/tables/{table} | Create Table Row (v1.1)
*EmployeeTablesApi* | [**delete_employee_table_row**](docs/EmployeeTablesApi.md#delete_employee_table_row) | **DELETE** /api/v1/employees/{id}/tables/{table}/{rowId} | Delete Employee Table Row
*EmployeeTablesApi* | [**get_employee_table_data**](docs/EmployeeTablesApi.md#get_employee_table_data) | **GET** /api/v1/employees/{id}/tables/{table} | Get Employee Table Data
*EmployeeTablesApi* | [**update_table_row_v1**](docs/EmployeeTablesApi.md#update_table_row_v1) | **POST** /api/v1/employees/{id}/tables/{table}/{rowId} | Update Table Row (v1)
*EmployeeTablesApi* | [**update_table_row_v11**](docs/EmployeeTablesApi.md#update_table_row_v11) | **POST** /api/v1_1/employees/{id}/tables/{table}/{rowId} | Update Table Row (v1.1)
*EmployeeVerificationApi* | [**get_employee_verification_integration**](docs/EmployeeVerificationApi.md#get_employee_verification_integration) | **GET** /api/v1/employee-verifications/integration | Get Employee Verification Integration Status
*EmployeeVerificationApi* | [**list_employee_verifications_by_employee**](docs/EmployeeVerificationApi.md#list_employee_verifications_by_employee) | **GET** /api/v1/employee-verifications/employees/{employeeId} | List Employee Verification Records for an Employee
*EmployeeVerificationApi* | [**send_employee_verification_lifecycle_email_by_user**](docs/EmployeeVerificationApi.md#send_employee_verification_lifecycle_email_by_user) | **POST** /api/v1/employee-verifications/users/{userId}/send-email | Send Employee Verification Lifecycle Email by User and Email Type
*EmployeeVerificationApi* | [**update_employee_verification**](docs/EmployeeVerificationApi.md#update_employee_verification) | **PUT** /api/v1/employee-verifications/employees/{employeeId}/{verificationId} | Update an Employee Verification Record
*EmployeeVerificationApi* | [**update_employee_verification_integration**](docs/EmployeeVerificationApi.md#update_employee_verification_integration) | **PUT** /api/v1/employee-verifications/integration | Enable or Disable the Employee Verification Integration
*EmployeesApi* | [**billed_standard_contractor_ids**](docs/EmployeesApi.md#billed_standard_contractor_ids) | **GET** /api/v1/employees/billed-standard-contractors | List Billed Standard Contractor Employee Ids
*EmployeesApi* | [**create_employee**](docs/EmployeesApi.md#create_employee) | **POST** /api/v1/employees | Create Employee
*EmployeesApi* | [**delete_employee**](docs/EmployeesApi.md#delete_employee) | **DELETE** /api/v1/employees/{id} | Delete Employee
*EmployeesApi* | [**get_company_information**](docs/EmployeesApi.md#get_company_information) | **GET** /api/v1/company_information | Get Company Information
*EmployeesApi* | [**get_employee**](docs/EmployeesApi.md#get_employee) | **GET** /api/v1/employees/{id} | Get Employee
*EmployeesApi* | [**get_employees_directory**](docs/EmployeesApi.md#get_employees_directory) | **GET** /api/v1/employees/directory | Get Employees Directory
*EmployeesApi* | [**list_employees**](docs/EmployeesApi.md#list_employees) | **GET** /api/v1/employees | List Employees
*EmployeesApi* | [**update_employee**](docs/EmployeesApi.md#update_employee) | **POST** /api/v1/employees/{id} | Update Employee
*FieldMetadataApi* | [**list_fields**](docs/FieldMetadataApi.md#list_fields) | **GET** /api/v1/meta/fields | List Fields
*FieldMetadataApi* | [**list_list_fields**](docs/FieldMetadataApi.md#list_list_fields) | **GET** /api/v1/meta/lists | List List Fields
*FieldMetadataApi* | [**list_tabular_fields**](docs/FieldMetadataApi.md#list_tabular_fields) | **GET** /api/v1/meta/tables | List Tabular Fields
*FieldMetadataApi* | [**update_list_field_values**](docs/FieldMetadataApi.md#update_list_field_values) | **PUT** /api/v1/meta/lists/{listFieldId} | Update List Field Values
*GoalsApi* | [**close_goal**](docs/GoalsApi.md#close_goal) | **POST** /api/v1/performance/employees/{employeeId}/goals/{goalId}/close | Close Goal
*GoalsApi* | [**create_goal**](docs/GoalsApi.md#create_goal) | **POST** /api/v1/performance/employees/{employeeId}/goals | Create Goal
*GoalsApi* | [**create_goal_comment**](docs/GoalsApi.md#create_goal_comment) | **POST** /api/v1/performance/employees/{employeeId}/goals/{goalId}/comments | Create Goal Comment
*GoalsApi* | [**delete_goal**](docs/GoalsApi.md#delete_goal) | **DELETE** /api/v1/performance/employees/{employeeId}/goals/{goalId} | Delete Goal
*GoalsApi* | [**delete_goal_comment**](docs/GoalsApi.md#delete_goal_comment) | **DELETE** /api/v1/performance/employees/{employeeId}/goals/{goalId}/comments/{commentId} | Delete Goal Comment
*GoalsApi* | [**get_alignable_goal_options**](docs/GoalsApi.md#get_alignable_goal_options) | **GET** /api/v1/performance/employees/{employeeId}/goals/alignmentOptions | Get Alignable Goal Options
*GoalsApi* | [**get_goal_aggregate**](docs/GoalsApi.md#get_goal_aggregate) | **GET** /api/v1/performance/employees/{employeeId}/goals/{goalId}/aggregate | Get Goal Aggregate
*GoalsApi* | [**get_goal_creation_permission**](docs/GoalsApi.md#get_goal_creation_permission) | **GET** /api/v1/performance/employees/{employeeId}/goals/canCreateGoals | Get Goal Creation Permission
*GoalsApi* | [**get_goals_aggregate_v1**](docs/GoalsApi.md#get_goals_aggregate_v1) | **GET** /api/v1/performance/employees/{employeeId}/goals/aggregate | Get Goals Aggregate (v1)
*GoalsApi* | [**get_goals_aggregate_v11**](docs/GoalsApi.md#get_goals_aggregate_v11) | **GET** /api/v1_1/performance/employees/{employeeId}/goals/aggregate | Get Goals Aggregate (v1.1)
*GoalsApi* | [**get_goals_aggregate_v12**](docs/GoalsApi.md#get_goals_aggregate_v12) | **GET** /api/v1_2/performance/employees/{employeeId}/goals/aggregate | Get Goals Aggregate (v1.2)
*GoalsApi* | [**get_goals_filters_v1**](docs/GoalsApi.md#get_goals_filters_v1) | **GET** /api/v1/performance/employees/{employeeId}/goals/filters | Get Goal Filters (v1)
*GoalsApi* | [**get_goals_filters_v11**](docs/GoalsApi.md#get_goals_filters_v11) | **GET** /api/v1_1/performance/employees/{employeeId}/goals/filters | Get Goal Filters (v1.1)
*GoalsApi* | [**get_goals_filters_v12**](docs/GoalsApi.md#get_goals_filters_v12) | **GET** /api/v1_2/performance/employees/{employeeId}/goals/filters | Get Goal Filters (v1.2)
*GoalsApi* | [**list_goal_comments**](docs/GoalsApi.md#list_goal_comments) | **GET** /api/v1/performance/employees/{employeeId}/goals/{goalId}/comments | List Goal Comments
*GoalsApi* | [**list_goal_share_options**](docs/GoalsApi.md#list_goal_share_options) | **GET** /api/v1/performance/employees/{employeeId}/goals/shareOptions | List Goal Sharing Options
*GoalsApi* | [**list_goals**](docs/GoalsApi.md#list_goals) | **GET** /api/v1/performance/employees/{employeeId}/goals | List Goals
*GoalsApi* | [**reopen_goal**](docs/GoalsApi.md#reopen_goal) | **POST** /api/v1/performance/employees/{employeeId}/goals/{goalId}/reopen | Reopen Goal
*GoalsApi* | [**update_goal_comment**](docs/GoalsApi.md#update_goal_comment) | **PUT** /api/v1/performance/employees/{employeeId}/goals/{goalId}/comments/{commentId} | Update Goal Comment
*GoalsApi* | [**update_goal_milestone_progress**](docs/GoalsApi.md#update_goal_milestone_progress) | **PUT** /api/v1/performance/employees/{employeeId}/goals/{goalId}/milestones/{milestoneId}/progress | Update Milestone Progress
*GoalsApi* | [**update_goal_progress**](docs/GoalsApi.md#update_goal_progress) | **PUT** /api/v1/performance/employees/{employeeId}/goals/{goalId}/progress | Update Goal Progress
*GoalsApi* | [**update_goal_sharing**](docs/GoalsApi.md#update_goal_sharing) | **PUT** /api/v1/performance/employees/{employeeId}/goals/{goalId}/sharedWith | Update Goal Sharing
*GoalsApi* | [**update_goal_v1**](docs/GoalsApi.md#update_goal_v1) | **PUT** /api/v1/performance/employees/{employeeId}/goals/{goalId} | Update Goal (v1)
*GoalsApi* | [**update_goal_v11**](docs/GoalsApi.md#update_goal_v11) | **PUT** /api/v1_1/performance/employees/{employeeId}/goals/{goalId} | Update Goal (v1.1)
*HolidaysApi* | [**bulk_insert_company_holidays**](docs/HolidaysApi.md#bulk_insert_company_holidays) | **POST** /api/v1/holidays/bulk-insert | Bulk Create Company Holidays
*HolidaysApi* | [**create_company_holiday**](docs/HolidaysApi.md#create_company_holiday) | **POST** /api/v1/holidays | Create Company Holiday
*HolidaysApi* | [**delete_company_holiday**](docs/HolidaysApi.md#delete_company_holiday) | **DELETE** /api/v1/holidays/{id} | Delete Company Holiday
*HolidaysApi* | [**get_catalog_holiday**](docs/HolidaysApi.md#get_catalog_holiday) | **GET** /api/v1/holidays/catalog/{uuid} | Get Catalog Holiday
*HolidaysApi* | [**get_company_holiday**](docs/HolidaysApi.md#get_company_holiday) | **GET** /api/v1/holidays/{id} | Get Company Holiday
*HolidaysApi* | [**list_catalog_holidays**](docs/HolidaysApi.md#list_catalog_holidays) | **GET** /api/v1/holidays/catalog | List Catalog Holidays
*HolidaysApi* | [**list_company_holidays**](docs/HolidaysApi.md#list_company_holidays) | **GET** /api/v1/holidays | List Company Holidays
*HolidaysApi* | [**update_company_holiday**](docs/HolidaysApi.md#update_company_holiday) | **PATCH** /api/v1/holidays/{id} | Update Company Holiday
*HoursApi* | [**create_or_update_time_tracking_hour_records**](docs/HoursApi.md#create_or_update_time_tracking_hour_records) | **POST** /api/v1/timetracking/record | Create or Update Hour Records
*HoursApi* | [**create_time_tracking_hour_record**](docs/HoursApi.md#create_time_tracking_hour_record) | **POST** /api/v1/timetracking/add | Create Hour Record
*HoursApi* | [**delete_time_tracking_hour_record**](docs/HoursApi.md#delete_time_tracking_hour_record) | **DELETE** /api/v1/timetracking/delete/{id} | Delete Hour Record
*HoursApi* | [**get_time_tracking_record**](docs/HoursApi.md#get_time_tracking_record) | **GET** /api/v1/timetracking/record/{id} | Get Time Tracking Record
*HoursApi* | [**update_time_tracking_record**](docs/HoursApi.md#update_time_tracking_record) | **PUT** /api/v1/timetracking/adjust | Update Hour Record
*LocationsApi* | [**create_location**](docs/LocationsApi.md#create_location) | **POST** /api/v1/hris/org/locations | Create a Job Location
*LocationsApi* | [**delete_location**](docs/LocationsApi.md#delete_location) | **DELETE** /api/v1/hris/org/locations/{id} | Delete a Job Location
*LocationsApi* | [**get_location**](docs/LocationsApi.md#get_location) | **GET** /api/v1/hris/org/locations/{id} | Get a Job Location
*LocationsApi* | [**get_locations**](docs/LocationsApi.md#get_locations) | **GET** /api/v1/hris/org/locations | List Job Locations
*LocationsApi* | [**update_location**](docs/LocationsApi.md#update_location) | **PUT** /api/v1/hris/org/locations/{id} | Update a Job Location
*LoginApi* | [**login**](docs/LoginApi.md#login) | **POST** /api/v1/login | Login
*MealRestBreaksApi* | [**assign_employees_to_break_policy**](docs/MealRestBreaksApi.md#assign_employees_to_break_policy) | **POST** /api/v1/time-tracking/break-policies/{id}/assign | Assign Employees to Break Policy
*MealRestBreaksApi* | [**create_break**](docs/MealRestBreaksApi.md#create_break) | **POST** /api/v1/time-tracking/break-policies/{id}/breaks | Create Break
*MealRestBreaksApi* | [**create_break_policy**](docs/MealRestBreaksApi.md#create_break_policy) | **POST** /api/v1/time-tracking/break-policies | Create Break Policy
*MealRestBreaksApi* | [**delete_break**](docs/MealRestBreaksApi.md#delete_break) | **DELETE** /api/v1/time-tracking/breaks/{id} | Delete Break
*MealRestBreaksApi* | [**delete_break_policy**](docs/MealRestBreaksApi.md#delete_break_policy) | **DELETE** /api/v1/time-tracking/break-policies/{id} | Delete Break Policy
*MealRestBreaksApi* | [**get_break**](docs/MealRestBreaksApi.md#get_break) | **GET** /api/v1/time-tracking/breaks/{id} | Get Break
*MealRestBreaksApi* | [**get_break_policy**](docs/MealRestBreaksApi.md#get_break_policy) | **GET** /api/v1/time-tracking/break-policies/{id} | Get Break Policy
*MealRestBreaksApi* | [**get_break_policy_suggestions**](docs/MealRestBreaksApi.md#get_break_policy_suggestions) | **POST** /api/v1/time-tracking/break-policies/suggestions | Get Break Policy Suggestions
*MealRestBreaksApi* | [**list_break_assessments**](docs/MealRestBreaksApi.md#list_break_assessments) | **GET** /api/v1/time-tracking/break-assessments | List Break Assessments
*MealRestBreaksApi* | [**list_break_policies**](docs/MealRestBreaksApi.md#list_break_policies) | **GET** /api/v1/time-tracking/break-policies | List Break Policies
*MealRestBreaksApi* | [**list_break_policy_breaks**](docs/MealRestBreaksApi.md#list_break_policy_breaks) | **GET** /api/v1/time-tracking/break-policies/{id}/breaks | List Breaks for Break Policy
*MealRestBreaksApi* | [**list_break_policy_employees**](docs/MealRestBreaksApi.md#list_break_policy_employees) | **GET** /api/v1/time-tracking/break-policies/{id}/employees | List Break Policy Employees
*MealRestBreaksApi* | [**list_employee_break_availabilities**](docs/MealRestBreaksApi.md#list_employee_break_availabilities) | **GET** /api/v1/time-tracking/employees/{id}/break-availabilities | List Employee Break Availabilities
*MealRestBreaksApi* | [**list_employee_break_policies**](docs/MealRestBreaksApi.md#list_employee_break_policies) | **GET** /api/v1/time-tracking/employees/{id}/break-policies | List Employee Break Policies
*MealRestBreaksApi* | [**replace_breaks_for_break_policy**](docs/MealRestBreaksApi.md#replace_breaks_for_break_policy) | **PUT** /api/v1/time-tracking/break-policies/{id}/breaks | Replace Breaks for Break Policy
*MealRestBreaksApi* | [**set_break_policy_employees**](docs/MealRestBreaksApi.md#set_break_policy_employees) | **PUT** /api/v1/time-tracking/break-policies/{id}/assign | Set Employees for Break Policy
*MealRestBreaksApi* | [**sync_break_policy**](docs/MealRestBreaksApi.md#sync_break_policy) | **PUT** /api/v1/time-tracking/break-policies/{id}/sync | Sync Break Policy
*MealRestBreaksApi* | [**unassign_employees_from_break_policy**](docs/MealRestBreaksApi.md#unassign_employees_from_break_policy) | **POST** /api/v1/time-tracking/break-policies/{id}/unassign | Unassign Employees from Break Policy
*MealRestBreaksApi* | [**update_break**](docs/MealRestBreaksApi.md#update_break) | **PATCH** /api/v1/time-tracking/breaks/{id} | Update Break
*MealRestBreaksApi* | [**update_break_policy**](docs/MealRestBreaksApi.md#update_break_policy) | **PATCH** /api/v1/time-tracking/break-policies/{id} | Update Break Policy
*OnboardingApi* | [**cancel_new_hire_packet**](docs/OnboardingApi.md#cancel_new_hire_packet) | **POST** /api/v1/new-hire-packets/{id}/cancel | Cancel New Hire Packet
*OnboardingApi* | [**create_employee_onboarding_experience**](docs/OnboardingApi.md#create_employee_onboarding_experience) | **POST** /api/v1/employees/{employeeId}/onboarding-experiences | Create Employee Onboarding Experience
*OnboardingApi* | [**create_new_hire_packet**](docs/OnboardingApi.md#create_new_hire_packet) | **POST** /api/v1/new-hire-packets | Create New Hire Packet
*OnboardingApi* | [**delete_new_hire_packet**](docs/OnboardingApi.md#delete_new_hire_packet) | **DELETE** /api/v1/new-hire-packets/{id} | Delete New Hire Packet
*OnboardingApi* | [**get_employee_onboarding_experience**](docs/OnboardingApi.md#get_employee_onboarding_experience) | **GET** /api/v1/employees/{employeeId}/onboarding-experiences/{onboardingExperienceId} | Get Employee Onboarding Experience by Id
*OnboardingApi* | [**get_new_hire_packet**](docs/OnboardingApi.md#get_new_hire_packet) | **GET** /api/v1/new-hire-packets/{id} | Get New Hire Packet by Id
*OnboardingApi* | [**get_welcome_new_hires_widget**](docs/OnboardingApi.md#get_welcome_new_hires_widget) | **GET** /api/v1/onboarding/new-hire-widget | Get Welcome New Hires Widget
*OnboardingApi* | [**list_employee_onboarding_experiences**](docs/OnboardingApi.md#list_employee_onboarding_experiences) | **GET** /api/v1/employees/{employeeId}/onboarding-experiences | List Employee Onboarding Experiences
*OnboardingApi* | [**list_new_hire_packets**](docs/OnboardingApi.md#list_new_hire_packets) | **GET** /api/v1/new-hire-packets | List New Hire Packets
*OnboardingApi* | [**send_new_hire_packet**](docs/OnboardingApi.md#send_new_hire_packet) | **POST** /api/v1/new-hire-packets/{id}/send | Send New Hire Packet
*OnboardingApi* | [**update_new_hire_packet**](docs/OnboardingApi.md#update_new_hire_packet) | **PUT** /api/v1/new-hire-packets/{id} | Update New Hire Packet
*OnboardingApi* | [**update_new_hire_packet_gtky_answer_visibility**](docs/OnboardingApi.md#update_new_hire_packet_gtky_answer_visibility) | **PUT** /api/v1/new-hire-packets/{id}/question-visibility | Update GTKY Answer Visibility for a New Hire Packet
*PayGradesBandsApi* | [**delete_compensation_level_groups_or_level**](docs/PayGradesBandsApi.md#delete_compensation_level_groups_or_level) | **DELETE** /api/v1/pay-grades-and-bands/levels/{segment} | Delete Compensation Level Groups or Level
*PayGradesBandsApi* | [**get_compensation_level_group_status_counts**](docs/PayGradesBandsApi.md#get_compensation_level_group_status_counts) | **GET** /api/v1/pay-grades-and-bands/status-counts | Get Compensation Level Group Status Counts
*PayGradesBandsApi* | [**get_job_title_level_assignments**](docs/PayGradesBandsApi.md#get_job_title_level_assignments) | **GET** /api/v1/pay-grades-and-bands/job-titles | Get Job Titles and Level Assignments
*PayGradesBandsApi* | [**get_levels_and_bands_review**](docs/PayGradesBandsApi.md#get_levels_and_bands_review) | **GET** /api/v1/pay-grades-and-bands/review | Get Levels and Bands Review
*PayGradesBandsApi* | [**get_levels_and_bands_status**](docs/PayGradesBandsApi.md#get_levels_and_bands_status) | **GET** /api/v1/pay-grades-and-bands/status | Get Levels and Bands Status
*PayGradesBandsApi* | [**get_pay_bands**](docs/PayGradesBandsApi.md#get_pay_bands) | **GET** /api/v1/pay-grades-and-bands/pay-bands | Get Pay Bands
*PayGradesBandsApi* | [**get_published_levels_and_bands**](docs/PayGradesBandsApi.md#get_published_levels_and_bands) | **GET** /api/v1/pay-grades-and-bands | Get Published Levels and Bands
*PayGradesBandsApi* | [**list_compensation_level_groups_and_levels**](docs/PayGradesBandsApi.md#list_compensation_level_groups_and_levels) | **GET** /api/v1/pay-grades-and-bands/levels | List Compensation Level Groups and Levels
*PayGradesBandsApi* | [**list_job_titles_with_employees**](docs/PayGradesBandsApi.md#list_job_titles_with_employees) | **GET** /api/v1/pay-grades-and-bands/job-titles-with-employees | List Job Titles with Employees
*PayGradesBandsApi* | [**publish_draft_compensation_level_groups**](docs/PayGradesBandsApi.md#publish_draft_compensation_level_groups) | **POST** /api/v1/pay-grades-and-bands/publish | Publish Draft Compensation Level Groups
*PayGradesBandsApi* | [**replace_job_title_level_assignments**](docs/PayGradesBandsApi.md#replace_job_title_level_assignments) | **PUT** /api/v1/pay-grades-and-bands/job-titles | Replace Job Title Level Assignments
*PayGradesBandsApi* | [**update_compensation_level_groups_and_levels**](docs/PayGradesBandsApi.md#update_compensation_level_groups_and_levels) | **PUT** /api/v1/pay-grades-and-bands/levels | Update Compensation Level Groups and Levels
*PayGradesBandsApi* | [**update_pay_bands**](docs/PayGradesBandsApi.md#update_pay_bands) | **PUT** /api/v1/pay-grades-and-bands/pay-bands | Update Pay Bands
*PayGradesBandsApi* | [**upload_levels_and_bands_csv**](docs/PayGradesBandsApi.md#upload_levels_and_bands_csv) | **POST** /api/v1/pay-grades-and-bands/import | Upload Levels and Bands CSV
*PhotosApi* | [**get_employee_photo**](docs/PhotosApi.md#get_employee_photo) | **GET** /api/v1/employees/{employeeId}/photo/{size} | Get Employee Photo
*PhotosApi* | [**upload_employee_photo**](docs/PhotosApi.md#upload_employee_photo) | **POST** /api/v1/employees/{employeeId}/photo | Upload Employee Photo
*RecognitionSettingsApi* | [**get_celebration_template_image_download_url**](docs/RecognitionSettingsApi.md#get_celebration_template_image_download_url) | **GET** /api/v1/community/recognition/settings/celebrations/{celebrationType}/template-images/{fileId}/download-url | Get a Celebration Template Image Download URL
*ReportsApi* | [**get_company_report**](docs/ReportsApi.md#get_company_report) | **GET** /api/v1/reports/{id} | Get Company Report
*ReportsApi* | [**request_custom_report**](docs/ReportsApi.md#request_custom_report) | **POST** /api/v1/reports/custom | Request Custom Report
*SchedulingApi* | [**scheduling_approve_shift_claim**](docs/SchedulingApi.md#scheduling_approve_shift_claim) | **POST** /api/v1/scheduling/shift-claims/{claimId}/approve | Approve a Shift Claim
*SchedulingApi* | [**scheduling_create_schedule**](docs/SchedulingApi.md#scheduling_create_schedule) | **POST** /api/v1/scheduling/schedules | Create Schedule
*SchedulingApi* | [**scheduling_create_shift**](docs/SchedulingApi.md#scheduling_create_shift) | **POST** /api/v1/scheduling/shifts | Create Shift
*SchedulingApi* | [**scheduling_create_shift_claim**](docs/SchedulingApi.md#scheduling_create_shift_claim) | **POST** /api/v1/scheduling/shift-claims | Claim a Shift
*SchedulingApi* | [**scheduling_decline_shift_claim**](docs/SchedulingApi.md#scheduling_decline_shift_claim) | **POST** /api/v1/scheduling/shift-claims/{claimId}/decline | Decline a Shift Claim
*SchedulingApi* | [**scheduling_delete_schedule**](docs/SchedulingApi.md#scheduling_delete_schedule) | **DELETE** /api/v1/scheduling/schedules/{id} | Delete Schedule
*SchedulingApi* | [**scheduling_delete_shift**](docs/SchedulingApi.md#scheduling_delete_shift) | **DELETE** /api/v1/scheduling/shifts/{id} | Delete Shift
*SchedulingApi* | [**scheduling_evaluate_shift_claims**](docs/SchedulingApi.md#scheduling_evaluate_shift_claims) | **POST** /api/v1/scheduling/shift-claims/evaluate | Evaluate Shift Claims
*SchedulingApi* | [**scheduling_get_schedule**](docs/SchedulingApi.md#scheduling_get_schedule) | **GET** /api/v1/scheduling/schedules/{id} | Get Schedule
*SchedulingApi* | [**scheduling_get_schedule_pdf**](docs/SchedulingApi.md#scheduling_get_schedule_pdf) | **GET** /api/v1/scheduling/schedules/{id}/pdf | Get Schedule PDF
*SchedulingApi* | [**scheduling_get_shift**](docs/SchedulingApi.md#scheduling_get_shift) | **GET** /api/v1/scheduling/shifts/{id} | Get Shift
*SchedulingApi* | [**scheduling_list_open_shifts**](docs/SchedulingApi.md#scheduling_list_open_shifts) | **GET** /api/v1/scheduling/open-shifts | List Open Shifts
*SchedulingApi* | [**scheduling_list_schedules**](docs/SchedulingApi.md#scheduling_list_schedules) | **GET** /api/v1/scheduling/schedules | List Schedules
*SchedulingApi* | [**scheduling_list_shift_assessments**](docs/SchedulingApi.md#scheduling_list_shift_assessments) | **GET** /api/v1/scheduling/shift-assessments | List Shift Assessments
*SchedulingApi* | [**scheduling_list_shift_claims**](docs/SchedulingApi.md#scheduling_list_shift_claims) | **GET** /api/v1/scheduling/shift-claims | List Shift Claims
*SchedulingApi* | [**scheduling_list_shifts**](docs/SchedulingApi.md#scheduling_list_shifts) | **GET** /api/v1/scheduling/shifts | List Shifts
*SchedulingApi* | [**scheduling_list_timezones**](docs/SchedulingApi.md#scheduling_list_timezones) | **GET** /api/v1/scheduling/timezones | List Timezones
*SchedulingApi* | [**scheduling_publish_shifts**](docs/SchedulingApi.md#scheduling_publish_shifts) | **POST** /api/v1/scheduling/shifts/publish | Publish Shifts
*SchedulingApi* | [**scheduling_update_schedule**](docs/SchedulingApi.md#scheduling_update_schedule) | **PATCH** /api/v1/scheduling/schedules/{id} | Update Schedule
*SchedulingApi* | [**scheduling_update_shift**](docs/SchedulingApi.md#scheduling_update_shift) | **PATCH** /api/v1/scheduling/shifts/{id} | Update Shift
*SchedulingApi* | [**scheduling_withdraw_shift_claim**](docs/SchedulingApi.md#scheduling_withdraw_shift_claim) | **POST** /api/v1/scheduling/shift-claims/{claimId}/withdraw | Withdraw a Shift Claim
*TimeOffApi* | [**adjust_time_off_balance**](docs/TimeOffApi.md#adjust_time_off_balance) | **PUT** /api/v1/employees/{employeeId}/time_off/balance_adjustment | Adjust Time Off Balance
*TimeOffApi* | [**assign_employee_time_off_policy**](docs/TimeOffApi.md#assign_employee_time_off_policy) | **POST** /api/v1/employees/{employeeId}/time-off/policies | Assign Employee Time Off Policy
*TimeOffApi* | [**assign_time_off_policies_v1**](docs/TimeOffApi.md#assign_time_off_policies_v1) | **PUT** /api/v1/employees/{employeeId}/time_off/policies | Assign Time Off Policies (v1)
*TimeOffApi* | [**assign_time_off_policies_v11**](docs/TimeOffApi.md#assign_time_off_policies_v11) | **PUT** /api/v1_1/employees/{employeeId}/time_off/policies | Assign Time Off Policies (v1.1)
*TimeOffApi* | [**bulk_unassign_employee_time_off_policies**](docs/TimeOffApi.md#bulk_unassign_employee_time_off_policies) | **POST** /api/v1/time-off/policy-assignments/bulk-delete | Bulk Unassign Employee Time Off Policies
*TimeOffApi* | [**create_time_off_category**](docs/TimeOffApi.md#create_time_off_category) | **POST** /api/v1/time-off/categories | Create Time Off Category
*TimeOffApi* | [**create_time_off_history**](docs/TimeOffApi.md#create_time_off_history) | **PUT** /api/v1/employees/{employeeId}/time_off/history | Create Time Off History Item
*TimeOffApi* | [**create_time_off_policy**](docs/TimeOffApi.md#create_time_off_policy) | **POST** /api/v1/time-off/policies | Create Time Off Policy
*TimeOffApi* | [**create_time_off_request**](docs/TimeOffApi.md#create_time_off_request) | **PUT** /api/v1/employees/{employeeId}/time_off/request | Create Time Off Request
*TimeOffApi* | [**create_time_off_request_approval**](docs/TimeOffApi.md#create_time_off_request_approval) | **POST** /api/v1/time-off/requests/{id}/approvals | Approve Time Off Request
*TimeOffApi* | [**create_time_off_request_cancellation**](docs/TimeOffApi.md#create_time_off_request_cancellation) | **POST** /api/v1/time-off/requests/{id}/cancellations | Cancel Time Off Request
*TimeOffApi* | [**create_time_off_request_comment**](docs/TimeOffApi.md#create_time_off_request_comment) | **POST** /api/v1/time-off/requests/{id}/comments | Create Time Off Request Comment
*TimeOffApi* | [**create_time_off_request_denial**](docs/TimeOffApi.md#create_time_off_request_denial) | **POST** /api/v1/time-off/requests/{id}/denials | Deny Time Off Request
*TimeOffApi* | [**create_time_off_request_v1**](docs/TimeOffApi.md#create_time_off_request_v1) | **POST** /api/v1/time-off/requests | Create Time Off Request
*TimeOffApi* | [**delete_time_off_category**](docs/TimeOffApi.md#delete_time_off_category) | **DELETE** /api/v1/time-off/categories/{id} | Delete Time Off Category
*TimeOffApi* | [**delete_time_off_policy**](docs/TimeOffApi.md#delete_time_off_policy) | **DELETE** /api/v1/time-off/policies/{id} | Delete Time Off Policy
*TimeOffApi* | [**get_time_off_balance**](docs/TimeOffApi.md#get_time_off_balance) | **GET** /api/v1/employees/{employeeId}/time_off/calculator | Get Time Off Balance
*TimeOffApi* | [**get_time_off_category**](docs/TimeOffApi.md#get_time_off_category) | **GET** /api/v1/time-off/categories/{id} | Get Time Off Category
*TimeOffApi* | [**get_time_off_policy**](docs/TimeOffApi.md#get_time_off_policy) | **GET** /api/v1/time-off/policies/{id} | Get Time Off Policy
*TimeOffApi* | [**get_time_off_request**](docs/TimeOffApi.md#get_time_off_request) | **GET** /api/v1/time-off/requests/{id} | Get Time Off Request
*TimeOffApi* | [**list_employee_time_off_policies**](docs/TimeOffApi.md#list_employee_time_off_policies) | **GET** /api/v1/employees/{employeeId}/time-off/policies | List Employee Time Off Policies
*TimeOffApi* | [**list_employee_time_off_policies_v1**](docs/TimeOffApi.md#list_employee_time_off_policies_v1) | **GET** /api/v1/employees/{employeeId}/time_off/policies | List Employee Time Off Policies (v1)
*TimeOffApi* | [**list_employee_time_off_policies_v11**](docs/TimeOffApi.md#list_employee_time_off_policies_v11) | **GET** /api/v1_1/employees/{employeeId}/time_off/policies | List Employee Time Off Policies (v1.1)
*TimeOffApi* | [**list_time_off_policies**](docs/TimeOffApi.md#list_time_off_policies) | **GET** /api/v1/meta/time_off/policies | List Time Off Policies
*TimeOffApi* | [**list_time_off_policies_v1**](docs/TimeOffApi.md#list_time_off_policies_v1) | **GET** /api/v1/time-off/policies | List Time Off Policies
*TimeOffApi* | [**list_time_off_policy_versions**](docs/TimeOffApi.md#list_time_off_policy_versions) | **GET** /api/v1/time-off/policies/{id}/versions | List Time Off Policy Versions
*TimeOffApi* | [**list_time_off_request_comments**](docs/TimeOffApi.md#list_time_off_request_comments) | **GET** /api/v1/time-off/requests/{id}/comments | List Time Off Request Comments
*TimeOffApi* | [**list_time_off_requests**](docs/TimeOffApi.md#list_time_off_requests) | **GET** /api/v1/time_off/requests | List Time Off Requests
*TimeOffApi* | [**list_time_off_requests_v1**](docs/TimeOffApi.md#list_time_off_requests_v1) | **GET** /api/v1/time-off/requests | List Time Off Requests
*TimeOffApi* | [**list_time_off_types**](docs/TimeOffApi.md#list_time_off_types) | **GET** /api/v1/meta/time_off/types | List Time Off Types
*TimeOffApi* | [**list_whos_out**](docs/TimeOffApi.md#list_whos_out) | **GET** /api/v1/time_off/whos_out | List Who’s Out
*TimeOffApi* | [**list_whos_out_v1**](docs/TimeOffApi.md#list_whos_out_v1) | **GET** /api/v1/whos-out | List Who&#39;s Out
*TimeOffApi* | [**unassign_employee_time_off_policy**](docs/TimeOffApi.md#unassign_employee_time_off_policy) | **DELETE** /api/v1/employees/{employeeId}/time-off/policies/{assignmentId} | Unassign Employee Time Off Policy
*TimeOffApi* | [**update_employee_time_off_policy_assignment**](docs/TimeOffApi.md#update_employee_time_off_policy_assignment) | **PATCH** /api/v1/employees/{employeeId}/time-off/policies/{assignmentId} | Update Employee Time Off Policy Assignment
*TimeOffApi* | [**update_time_off_category**](docs/TimeOffApi.md#update_time_off_category) | **PATCH** /api/v1/time-off/categories/{id} | Update Time Off Category
*TimeOffApi* | [**update_time_off_policy**](docs/TimeOffApi.md#update_time_off_policy) | **PATCH** /api/v1/time-off/policies/{id} | Update Time Off Policy
*TimeOffApi* | [**update_time_off_request**](docs/TimeOffApi.md#update_time_off_request) | **PATCH** /api/v1/time-off/requests/{id} | Update Time Off Request
*TimeOffApi* | [**update_time_off_request_status**](docs/TimeOffApi.md#update_time_off_request_status) | **PUT** /api/v1/time_off/requests/{requestId}/status | Update Time Off Request Status
*TimeTrackingApi* | [**approve_timesheet**](docs/TimeTrackingApi.md#approve_timesheet) | **POST** /api/v1/time-tracking/timesheet-approvals | Approve Timesheet
*TimeTrackingApi* | [**bulk_upsert_time_tracking_employee_enrollments**](docs/TimeTrackingApi.md#bulk_upsert_time_tracking_employee_enrollments) | **POST** /api/v1/time-tracking/employees/bulk-upsert | Bulk Upsert Employee Enrollments
*TimeTrackingApi* | [**clock_in**](docs/TimeTrackingApi.md#clock_in) | **POST** /api/v1/time-tracking/clock-ins | Clock In
*TimeTrackingApi* | [**clock_out**](docs/TimeTrackingApi.md#clock_out) | **POST** /api/v1/time-tracking/clock-outs | Clock Out
*TimeTrackingApi* | [**create_clock_entry**](docs/TimeTrackingApi.md#create_clock_entry) | **POST** /api/v1/time-tracking/clock-entries | Create Clock Entry
*TimeTrackingApi* | [**create_hour_entry**](docs/TimeTrackingApi.md#create_hour_entry) | **POST** /api/v1/time-tracking/hour-entries | Create Hour Entry
*TimeTrackingApi* | [**create_or_update_timesheet_clock_entries**](docs/TimeTrackingApi.md#create_or_update_timesheet_clock_entries) | **POST** /api/v1/time_tracking/clock_entries/store | Create or Update Timesheet Clock Entries
*TimeTrackingApi* | [**create_or_update_timesheet_hour_entries**](docs/TimeTrackingApi.md#create_or_update_timesheet_hour_entries) | **POST** /api/v1/time_tracking/hour_entries/store | Create or Update Timesheet Hour Entries
*TimeTrackingApi* | [**create_project_task**](docs/TimeTrackingApi.md#create_project_task) | **POST** /api/v1/time-tracking/projects/{projectId}/tasks | Create Time Tracking Project Task
*TimeTrackingApi* | [**create_shift_differential**](docs/TimeTrackingApi.md#create_shift_differential) | **POST** /api/v1/time-tracking/shift-differentials | Create Time Tracking Shift Differential
*TimeTrackingApi* | [**create_time_tracking_configuration**](docs/TimeTrackingApi.md#create_time_tracking_configuration) | **POST** /api/v1/time-tracking/configurations | Create Configuration
*TimeTrackingApi* | [**create_time_tracking_import**](docs/TimeTrackingApi.md#create_time_tracking_import) | **POST** /api/v1/time-tracking/imports | Create Time Tracking Import
*TimeTrackingApi* | [**create_time_tracking_project**](docs/TimeTrackingApi.md#create_time_tracking_project) | **POST** /api/v1/time-tracking/projects | Create Time Tracking Project
*TimeTrackingApi* | [**create_time_tracking_project_legacy**](docs/TimeTrackingApi.md#create_time_tracking_project_legacy) | **POST** /api/v1/time_tracking/projects | Create Time Tracking Project (Legacy)
*TimeTrackingApi* | [**create_timesheet_clock_in_entry**](docs/TimeTrackingApi.md#create_timesheet_clock_in_entry) | **POST** /api/v1/time_tracking/employees/{employeeId}/clock_in | Create Timesheet Clock-In Entry
*TimeTrackingApi* | [**create_timesheet_clock_out_entry**](docs/TimeTrackingApi.md#create_timesheet_clock_out_entry) | **POST** /api/v1/time_tracking/employees/{employeeId}/clock_out | Create Timesheet Clock-Out Entry
*TimeTrackingApi* | [**delete_clock_entry**](docs/TimeTrackingApi.md#delete_clock_entry) | **DELETE** /api/v1/time-tracking/clock-entries/{id} | Delete Clock Entry
*TimeTrackingApi* | [**delete_hour_entry**](docs/TimeTrackingApi.md#delete_hour_entry) | **DELETE** /api/v1/time-tracking/hour-entries/{id} | Delete Hour Entry
*TimeTrackingApi* | [**delete_project**](docs/TimeTrackingApi.md#delete_project) | **DELETE** /api/v1/time-tracking/projects/{id} | Delete Time Tracking Project
*TimeTrackingApi* | [**delete_shift_differential**](docs/TimeTrackingApi.md#delete_shift_differential) | **DELETE** /api/v1/time-tracking/shift-differentials/{id} | Delete Time Tracking Shift Differential
*TimeTrackingApi* | [**delete_task**](docs/TimeTrackingApi.md#delete_task) | **DELETE** /api/v1/time-tracking/tasks/{id} | Delete Time Tracking Task
*TimeTrackingApi* | [**delete_time_tracking_configuration**](docs/TimeTrackingApi.md#delete_time_tracking_configuration) | **DELETE** /api/v1/time-tracking/configurations/{id} | Delete Configuration
*TimeTrackingApi* | [**delete_time_tracking_import**](docs/TimeTrackingApi.md#delete_time_tracking_import) | **DELETE** /api/v1/time-tracking/imports/{id} | Delete Time Tracking Import
*TimeTrackingApi* | [**delete_time_tracking_kiosk**](docs/TimeTrackingApi.md#delete_time_tracking_kiosk) | **DELETE** /api/v1/time-tracking/kiosks/{id} | Delete Time Tracking Kiosk
*TimeTrackingApi* | [**delete_timesheet_clock_entries_via_post**](docs/TimeTrackingApi.md#delete_timesheet_clock_entries_via_post) | **POST** /api/v1/time_tracking/clock_entries/delete | Delete Timesheet Clock Entries
*TimeTrackingApi* | [**delete_timesheet_hour_entries_via_post**](docs/TimeTrackingApi.md#delete_timesheet_hour_entries_via_post) | **POST** /api/v1/time_tracking/hour_entries/delete | Delete Timesheet Hour Entries
*TimeTrackingApi* | [**execute_time_tracking_import**](docs/TimeTrackingApi.md#execute_time_tracking_import) | **POST** /api/v1/time-tracking/imports/{id}/execute | Execute Time Tracking Import
*TimeTrackingApi* | [**get_clock_entry**](docs/TimeTrackingApi.md#get_clock_entry) | **GET** /api/v1/time-tracking/clock-entries/{id} | Get Clock Entry
*TimeTrackingApi* | [**get_hour_entry**](docs/TimeTrackingApi.md#get_hour_entry) | **GET** /api/v1/time-tracking/hour-entries/{id} | Get Hour Entry
*TimeTrackingApi* | [**get_project**](docs/TimeTrackingApi.md#get_project) | **GET** /api/v1/time-tracking/projects/{id} | Get Time Tracking Project
*TimeTrackingApi* | [**get_shift_differential**](docs/TimeTrackingApi.md#get_shift_differential) | **GET** /api/v1/time-tracking/shift-differentials/{id} | Get Time Tracking Shift Differential
*TimeTrackingApi* | [**get_task**](docs/TimeTrackingApi.md#get_task) | **GET** /api/v1/time-tracking/tasks/{id} | Get Time Tracking Task
*TimeTrackingApi* | [**get_time_tracking_configuration**](docs/TimeTrackingApi.md#get_time_tracking_configuration) | **GET** /api/v1/time-tracking/configurations/{id} | Get Configuration
*TimeTrackingApi* | [**get_time_tracking_employee_enrollment**](docs/TimeTrackingApi.md#get_time_tracking_employee_enrollment) | **GET** /api/v1/time-tracking/employees/{employeeId} | Get Employee Enrollment
*TimeTrackingApi* | [**get_time_tracking_import**](docs/TimeTrackingApi.md#get_time_tracking_import) | **GET** /api/v1/time-tracking/imports/{id} | Get Time Tracking Import
*TimeTrackingApi* | [**get_time_tracking_import_row**](docs/TimeTrackingApi.md#get_time_tracking_import_row) | **GET** /api/v1/time-tracking/imports/{id}/rows/{rowId} | Get Time Tracking Import Row
*TimeTrackingApi* | [**get_time_tracking_kiosk**](docs/TimeTrackingApi.md#get_time_tracking_kiosk) | **GET** /api/v1/time-tracking/kiosks/{id} | Get Time Tracking Kiosk
*TimeTrackingApi* | [**get_time_tracking_time_clock**](docs/TimeTrackingApi.md#get_time_tracking_time_clock) | **GET** /api/v1/time-tracking/time-clocks/{id} | Get Time Tracking Time Clock
*TimeTrackingApi* | [**get_timesheet**](docs/TimeTrackingApi.md#get_timesheet) | **GET** /api/v1/time-tracking/timesheets/{id} | Get Timesheet
*TimeTrackingApi* | [**get_timesheet_summary**](docs/TimeTrackingApi.md#get_timesheet_summary) | **GET** /api/v1/time-tracking/timesheets/{id}/summary | Get Timesheet Summary
*TimeTrackingApi* | [**list_clock_entries**](docs/TimeTrackingApi.md#list_clock_entries) | **GET** /api/v1/time-tracking/clock-entries | List Clock Entries
*TimeTrackingApi* | [**list_hour_entries**](docs/TimeTrackingApi.md#list_hour_entries) | **GET** /api/v1/time-tracking/hour-entries | List Hour Entries
*TimeTrackingApi* | [**list_project_tasks**](docs/TimeTrackingApi.md#list_project_tasks) | **GET** /api/v1/time-tracking/projects/{projectId}/tasks | List Time Tracking Project Tasks
*TimeTrackingApi* | [**list_projects**](docs/TimeTrackingApi.md#list_projects) | **GET** /api/v1/time-tracking/projects | List Time Tracking Projects
*TimeTrackingApi* | [**list_shift_differentials**](docs/TimeTrackingApi.md#list_shift_differentials) | **GET** /api/v1/time-tracking/shift-differentials | List Time Tracking Shift Differentials
*TimeTrackingApi* | [**list_time_tracking_configurations**](docs/TimeTrackingApi.md#list_time_tracking_configurations) | **GET** /api/v1/time-tracking/configurations | List Configurations
*TimeTrackingApi* | [**list_time_tracking_employees**](docs/TimeTrackingApi.md#list_time_tracking_employees) | **GET** /api/v1/time-tracking/employees | List Enrolled Employees
*TimeTrackingApi* | [**list_time_tracking_import_rows**](docs/TimeTrackingApi.md#list_time_tracking_import_rows) | **GET** /api/v1/time-tracking/imports/{id}/rows | List Time Tracking Import Rows
*TimeTrackingApi* | [**list_time_tracking_imports**](docs/TimeTrackingApi.md#list_time_tracking_imports) | **GET** /api/v1/time-tracking/imports | List Time Tracking Imports
*TimeTrackingApi* | [**list_time_tracking_kiosks**](docs/TimeTrackingApi.md#list_time_tracking_kiosks) | **GET** /api/v1/time-tracking/kiosks | List Time Tracking Kiosks
*TimeTrackingApi* | [**list_time_tracking_time_clocks**](docs/TimeTrackingApi.md#list_time_tracking_time_clocks) | **GET** /api/v1/time-tracking/time-clocks | List Time Tracking Time Clocks
*TimeTrackingApi* | [**list_timesheet_entries**](docs/TimeTrackingApi.md#list_timesheet_entries) | **GET** /api/v1/time_tracking/timesheet_entries | List Timesheet Entries
*TimeTrackingApi* | [**list_timesheets**](docs/TimeTrackingApi.md#list_timesheets) | **GET** /api/v1/time-tracking/timesheets | List Timesheets
*TimeTrackingApi* | [**update_clock_entry**](docs/TimeTrackingApi.md#update_clock_entry) | **PATCH** /api/v1/time-tracking/clock-entries/{id} | Update Clock Entry
*TimeTrackingApi* | [**update_hour_entry**](docs/TimeTrackingApi.md#update_hour_entry) | **PATCH** /api/v1/time-tracking/hour-entries/{id} | Update Hour Entry
*TimeTrackingApi* | [**update_project**](docs/TimeTrackingApi.md#update_project) | **PATCH** /api/v1/time-tracking/projects/{id} | Update Time Tracking Project
*TimeTrackingApi* | [**update_shift_differential**](docs/TimeTrackingApi.md#update_shift_differential) | **PATCH** /api/v1/time-tracking/shift-differentials/{id} | Update Time Tracking Shift Differential
*TimeTrackingApi* | [**update_task**](docs/TimeTrackingApi.md#update_task) | **PATCH** /api/v1/time-tracking/tasks/{id} | Update Time Tracking Task
*TimeTrackingApi* | [**update_time_tracking_configuration**](docs/TimeTrackingApi.md#update_time_tracking_configuration) | **PATCH** /api/v1/time-tracking/configurations/{id} | Update Configuration
*TimeTrackingApi* | [**update_time_tracking_employee_enrollment**](docs/TimeTrackingApi.md#update_time_tracking_employee_enrollment) | **PATCH** /api/v1/time-tracking/employees/{employeeId} | Update Employee Enrollment
*TimeTrackingApi* | [**update_time_tracking_import_row**](docs/TimeTrackingApi.md#update_time_tracking_import_row) | **PATCH** /api/v1/time-tracking/imports/{id}/rows/{rowId} | Update Time Tracking Import Row
*TimeTrackingApi* | [**update_time_tracking_kiosk**](docs/TimeTrackingApi.md#update_time_tracking_kiosk) | **PATCH** /api/v1/time-tracking/kiosks/{id} | Update Time Tracking Kiosk
*TimeTrackingApi* | [**update_time_tracking_time_clock**](docs/TimeTrackingApi.md#update_time_tracking_time_clock) | **PATCH** /api/v1/time-tracking/time-clocks/{id} | Update Time Tracking Time Clock
*TotalRewardsApi* | [**add_total_rewards_employees**](docs/TotalRewardsApi.md#add_total_rewards_employees) | **POST** /api/v1/compensation/total_rewards/employees | Add Employees to Total Rewards
*TotalRewardsApi* | [**check_total_rewards_profile**](docs/TotalRewardsApi.md#check_total_rewards_profile) | **GET** /api/v1/compensation/total_rewards/{employeeId} | Check Total Rewards Profile Availability
*TotalRewardsApi* | [**get_total_rewards_printable_statement**](docs/TotalRewardsApi.md#get_total_rewards_printable_statement) | **GET** /api/v1/compensation/total_rewards/{employeeId}/printable | Get Printable Total Rewards Statement
*TotalRewardsApi* | [**get_total_rewards_statement**](docs/TotalRewardsApi.md#get_total_rewards_statement) | **GET** /api/v1/compensation/total_rewards/{employeeId}/statement | Get Total Rewards Statement
*TotalRewardsApi* | [**remove_total_rewards_custom_disclaimer**](docs/TotalRewardsApi.md#remove_total_rewards_custom_disclaimer) | **DELETE** /api/v1/compensation/total_rewards/custom_disclaimer | Remove Total Rewards Custom Disclaimer
*TotalRewardsApi* | [**remove_total_rewards_employees**](docs/TotalRewardsApi.md#remove_total_rewards_employees) | **DELETE** /api/v1/compensation/total_rewards/employees | Remove Employees from Total Rewards
*TotalRewardsApi* | [**set_total_rewards_custom_disclaimer**](docs/TotalRewardsApi.md#set_total_rewards_custom_disclaimer) | **PUT** /api/v1/compensation/total_rewards/custom_disclaimer | Set Total Rewards Custom Disclaimer
*TotalRewardsApi* | [**set_total_rewards_onboarding_step**](docs/TotalRewardsApi.md#set_total_rewards_onboarding_step) | **PUT** /api/v1/compensation/total_rewards/onboarding/{stepName} | Set Total Rewards Onboarding Step Status
*TrainingApi* | [**create_employee_training_record**](docs/TrainingApi.md#create_employee_training_record) | **POST** /api/v1/training/record/employee/{employeeId} | Create Employee Training Record
*TrainingApi* | [**create_training_category**](docs/TrainingApi.md#create_training_category) | **POST** /api/v1/training/category | Create Training Category
*TrainingApi* | [**create_training_type**](docs/TrainingApi.md#create_training_type) | **POST** /api/v1/training/type | Create Training Type
*TrainingApi* | [**delete_employee_training_record**](docs/TrainingApi.md#delete_employee_training_record) | **DELETE** /api/v1/training/record/{employeeTrainingRecordId} | Delete Employee Training Record
*TrainingApi* | [**delete_training_category**](docs/TrainingApi.md#delete_training_category) | **DELETE** /api/v1/training/category/{trainingCategoryId} | Delete Training Category
*TrainingApi* | [**delete_training_type**](docs/TrainingApi.md#delete_training_type) | **DELETE** /api/v1/training/type/{trainingTypeId} | Delete Training Type
*TrainingApi* | [**list_employee_trainings**](docs/TrainingApi.md#list_employee_trainings) | **GET** /api/v1/training/record/employee/{employeeId} | List Employee Training Records
*TrainingApi* | [**list_training_categories**](docs/TrainingApi.md#list_training_categories) | **GET** /api/v1/training/category | List Training Categories
*TrainingApi* | [**list_training_types**](docs/TrainingApi.md#list_training_types) | **GET** /api/v1/training/type | List Training Types
*TrainingApi* | [**update_employee_training_record**](docs/TrainingApi.md#update_employee_training_record) | **PUT** /api/v1/training/record/{employeeTrainingRecordId} | Update Employee Training Record
*TrainingApi* | [**update_training_category**](docs/TrainingApi.md#update_training_category) | **PUT** /api/v1/training/category/{trainingCategoryId} | Update Training Category
*TrainingApi* | [**update_training_type**](docs/TrainingApi.md#update_training_type) | **PUT** /api/v1/training/type/{trainingTypeId} | Update Training Type
*WebhooksApi* | [**create_webhook**](docs/WebhooksApi.md#create_webhook) | **POST** /api/v1/webhooks | Create Webhook
*WebhooksApi* | [**delete_webhook**](docs/WebhooksApi.md#delete_webhook) | **DELETE** /api/v1/webhooks/{id} | Delete Webhook
*WebhooksApi* | [**get_post_fields**](docs/WebhooksApi.md#get_post_fields) | **GET** /api/v1/webhooks/post-fields | Get Webhook Post Fields
*WebhooksApi* | [**get_webhook**](docs/WebhooksApi.md#get_webhook) | **GET** /api/v1/webhooks/{id} | Get Webhook
*WebhooksApi* | [**list_monitor_fields**](docs/WebhooksApi.md#list_monitor_fields) | **GET** /api/v1/webhooks/monitor_fields | List Monitor Fields
*WebhooksApi* | [**list_webhook_logs**](docs/WebhooksApi.md#list_webhook_logs) | **GET** /api/v1/webhooks/{id}/log | List Webhook Logs
*WebhooksApi* | [**list_webhooks**](docs/WebhooksApi.md#list_webhooks) | **GET** /api/v1/webhooks | List Webhooks
*WebhooksApi* | [**update_webhook**](docs/WebhooksApi.md#update_webhook) | **PUT** /api/v1/webhooks/{id} | Update Webhook


## Models

- [AddCustomFieldListValueRequest](docs/AddCustomFieldListValueRequest.md)
- [AddCustomFieldListValueResponse](docs/AddCustomFieldListValueResponse.md)
- [AddCustomFieldListValueResponseOneOfInner](docs/AddCustomFieldListValueResponseOneOfInner.md)
- [AddCycleAdminsResponse](docs/AddCycleAdminsResponse.md)
- [AddCycleAdminsResponseAddedInner](docs/AddCycleAdminsResponseAddedInner.md)
- [AddCycleAdminsResponseSkippedInner](docs/AddCycleAdminsResponseSkippedInner.md)
- [AddTotalRewardsEmployeesRequest](docs/AddTotalRewardsEmployeesRequest.md)
- [AdjustTimeOffBalance](docs/AdjustTimeOffBalance.md)
- [AdjustTimeTrackingRequestSchema](docs/AdjustTimeTrackingRequestSchema.md)
- [AlertConfigurationV1](docs/AlertConfigurationV1.md)
- [AlertConfigurationWriteV1](docs/AlertConfigurationWriteV1.md)
- [AlertTemplateListResponseV1](docs/AlertTemplateListResponseV1.md)
- [AlertTemplateListResponseV1AlertsInner](docs/AlertTemplateListResponseV1AlertsInner.md)
- [AlignmentOptionsResponse](docs/AlignmentOptionsResponse.md)
- [AlignmentOptionsResponseAlignsWithOptionsInner](docs/AlignmentOptionsResponseAlignsWithOptionsInner.md)
- [ApplicantStatus](docs/ApplicantStatus.md)
- [ApplicationDetails](docs/ApplicationDetails.md)
- [ApplicationDetailsApplicant](docs/ApplicationDetailsApplicant.md)
- [ApplicationDetailsApplicantAddress](docs/ApplicationDetailsApplicantAddress.md)
- [ApplicationDetailsApplicantEducation](docs/ApplicationDetailsApplicantEducation.md)
- [ApplicationDetailsApplicantEducationLevel](docs/ApplicationDetailsApplicantEducationLevel.md)
- [ApplicationDetailsAttachmentsInner](docs/ApplicationDetailsAttachmentsInner.md)
- [ApplicationDetailsJob](docs/ApplicationDetailsJob.md)
- [ApplicationDetailsJobHiringLead](docs/ApplicationDetailsJobHiringLead.md)
- [ApplicationDetailsJobHiringLeadJobTitle](docs/ApplicationDetailsJobHiringLeadJobTitle.md)
- [ApplicationDetailsJobTitle](docs/ApplicationDetailsJobTitle.md)
- [ApplicationDetailsQuestionsAndAnswersInner](docs/ApplicationDetailsQuestionsAndAnswersInner.md)
- [ApplicationDetailsQuestionsAndAnswersInnerAnswer](docs/ApplicationDetailsQuestionsAndAnswersInnerAnswer.md)
- [ApplicationDetailsQuestionsAndAnswersInnerQuestion](docs/ApplicationDetailsQuestionsAndAnswersInnerQuestion.md)
- [ApplicationDetailsStatus](docs/ApplicationDetailsStatus.md)
- [ApplicationDetailsStatusChangedByUser](docs/ApplicationDetailsStatusChangedByUser.md)
- [ApplicationDetailsStatusChangedByUserJobTitle](docs/ApplicationDetailsStatusChangedByUserJobTitle.md)
- [ApplicationsList](docs/ApplicationsList.md)
- [ApplicationsListApplicationsInner](docs/ApplicationsListApplicationsInner.md)
- [ApplicationsListApplicationsInnerApplicant](docs/ApplicationsListApplicationsInnerApplicant.md)
- [ApplicationsListApplicationsInnerJob](docs/ApplicationsListApplicationsInnerJob.md)
- [ApplicationsListApplicationsInnerJobTitle](docs/ApplicationsListApplicationsInnerJobTitle.md)
- [ApplicationsListApplicationsInnerStatus](docs/ApplicationsListApplicationsInnerStatus.md)
- [ApprovalFlowDataObject](docs/ApprovalFlowDataObject.md)
- [ApprovalFlowPersonInfoDataObject](docs/ApprovalFlowPersonInfoDataObject.md)
- [ApprovalFlowStatusDataObject](docs/ApprovalFlowStatusDataObject.md)
- [ApprovalFlowSummaryDataObject](docs/ApprovalFlowSummaryDataObject.md)
- [ApprovalGroupDataObject](docs/ApprovalGroupDataObject.md)
- [ApprovalParticipantDataObject](docs/ApprovalParticipantDataObject.md)
- [ApproveTimesheetRequest](docs/ApproveTimesheetRequest.md)
- [ApproverDataObject](docs/ApproverDataObject.md)
- [ArchiveCustomFieldResponse](docs/ArchiveCustomFieldResponse.md)
- [ArchivedCustomFieldsListResponse](docs/ArchivedCustomFieldsListResponse.md)
- [AssignCompensationPlanningCycleAdminsRequest](docs/AssignCompensationPlanningCycleAdminsRequest.md)
- [AssignCompensationPlanningCycleEmployeesRequest](docs/AssignCompensationPlanningCycleEmployeesRequest.md)
- [AssignEmployeesToBreakPolicyRequest](docs/AssignEmployeesToBreakPolicyRequest.md)
- [AssignTimeOffPoliciesV11RequestInner](docs/AssignTimeOffPoliciesV11RequestInner.md)
- [AssignTimeOffPoliciesV1RequestInner](docs/AssignTimeOffPoliciesV1RequestInner.md)
- [AssignedTimeOffPolicy](docs/AssignedTimeOffPolicy.md)
- [AssignedTimeOffPolicyV11](docs/AssignedTimeOffPolicyV11.md)
- [AvailableAction](docs/AvailableAction.md)
- [BadRequestV1](docs/BadRequestV1.md)
- [BadRequestV1Error](docs/BadRequestV1Error.md)
- [BankHoliday](docs/BankHoliday.md)
- [BenefitCoveragesResponse](docs/BenefitCoveragesResponse.md)
- [BenefitCoveragesResponseBenefitCoveragesInner](docs/BenefitCoveragesResponseBenefitCoveragesInner.md)
- [BenefitDeductionSubType](docs/BenefitDeductionSubType.md)
- [BenefitDeductionType](docs/BenefitDeductionType.md)
- [BenefitDeductionTypeId](docs/BenefitDeductionTypeId.md)
- [BilledStandardContractorIdsResponse](docs/BilledStandardContractorIdsResponse.md)
- [BilledStandardContractorIdsResponseLinks](docs/BilledStandardContractorIdsResponseLinks.md)
- [BilledStandardContractorIdsResponseLinksSelf](docs/BilledStandardContractorIdsResponseLinksSelf.md)
- [BudgetAllocationView](docs/BudgetAllocationView.md)
- [BudgetBreakdownImportResponse](docs/BudgetBreakdownImportResponse.md)
- [BudgetGuidelinesDataObject](docs/BudgetGuidelinesDataObject.md)
- [BudgetGuidelinesView](docs/BudgetGuidelinesView.md)
- [BudgetGuidelinesViewWarnings](docs/BudgetGuidelinesViewWarnings.md)
- [BudgetGuidelinesWarnings](docs/BudgetGuidelinesWarnings.md)
- [BudgetSummaryDataObject](docs/BudgetSummaryDataObject.md)
- [CalendarAnniversaryCalendarEventV1](docs/CalendarAnniversaryCalendarEventV1.md)
- [CalendarBirthdayCalendarEventV1](docs/CalendarBirthdayCalendarEventV1.md)
- [CalendarCalendarEventPersonV1](docs/CalendarCalendarEventPersonV1.md)
- [CalendarCalendarEventsListResponseV1](docs/CalendarCalendarEventsListResponseV1.md)
- [CalendarCalendarEventsListResponseV1DataInner](docs/CalendarCalendarEventsListResponseV1DataInner.md)
- [CalendarCalendarEventsListResponseV1Links](docs/CalendarCalendarEventsListResponseV1Links.md)
- [CalendarCalendarEventsListResponseV1LinksNext](docs/CalendarCalendarEventsListResponseV1LinksNext.md)
- [CalendarCalendarEventsListResponseV1LinksPrev](docs/CalendarCalendarEventsListResponseV1LinksPrev.md)
- [CalendarCalendarEventsListResponseV1Meta](docs/CalendarCalendarEventsListResponseV1Meta.md)
- [CalendarHolidayCalendarEventV1](docs/CalendarHolidayCalendarEventV1.md)
- [CalendarTimeOffCalendarEventV1](docs/CalendarTimeOffCalendarEventV1.md)
- [CanCreateGoalsResponse](docs/CanCreateGoalsResponse.md)
- [ChangeCustomFieldListValueRequest](docs/ChangeCustomFieldListValueRequest.md)
- [ChangedEmployeeIdsResponse](docs/ChangedEmployeeIdsResponse.md)
- [ChangedEmployeeIdsResponseEmployeesValue](docs/ChangedEmployeeIdsResponseEmployeesValue.md)
- [ChangedEmployeeTableDataResponse](docs/ChangedEmployeeTableDataResponse.md)
- [ChangedEmployeeTableDataResponseEmployeesValue](docs/ChangedEmployeeTableDataResponseEmployeesValue.md)
- [ClockEntriesSchema](docs/ClockEntriesSchema.md)
- [ClockEntryClockEntryLocationInputV1](docs/ClockEntryClockEntryLocationInputV1.md)
- [ClockEntryCreateClockEntryV1](docs/ClockEntryCreateClockEntryV1.md)
- [ClockEntryIdsSchema](docs/ClockEntryIdsSchema.md)
- [ClockEntrySchema](docs/ClockEntrySchema.md)
- [ClockInRequestSchema](docs/ClockInRequestSchema.md)
- [ClockOutRequestSchema](docs/ClockOutRequestSchema.md)
- [CloseGoalRequest](docs/CloseGoalRequest.md)
- [CommunicationsSummaryDataObject](docs/CommunicationsSummaryDataObject.md)
- [CompanyBenefitSummary](docs/CompanyBenefitSummary.md)
- [CompanyBenefitsListResponse](docs/CompanyBenefitsListResponse.md)
- [CompanyDeletedWebhookPayload](docs/CompanyDeletedWebhookPayload.md)
- [CompanyFileUpdate](docs/CompanyFileUpdate.md)
- [CompanyFilesResponse](docs/CompanyFilesResponse.md)
- [CompanyFilesResponseCategoriesInner](docs/CompanyFilesResponseCategoriesInner.md)
- [CompanyFilesResponseCategoriesInnerFilesInner](docs/CompanyFilesResponseCategoriesInnerFilesInner.md)
- [CompanyIndustryDataObject](docs/CompanyIndustryDataObject.md)
- [CompanyInformation](docs/CompanyInformation.md)
- [CompanyInformationAddress](docs/CompanyInformationAddress.md)
- [CompanyIntegrationsUpdatedWebhookPayload](docs/CompanyIntegrationsUpdatedWebhookPayload.md)
- [CompanyIntegrationsUpdatedWebhookPayloadData](docs/CompanyIntegrationsUpdatedWebhookPayloadData.md)
- [CompanyLocationCountryV1](docs/CompanyLocationCountryV1.md)
- [CompanyLocationStateV1](docs/CompanyLocationStateV1.md)
- [CompanyLocationV1](docs/CompanyLocationV1.md)
- [CompanyProfileData](docs/CompanyProfileData.md)
- [CompanyProfileDataAddress](docs/CompanyProfileDataAddress.md)
- [CompanyProfileIntegrations](docs/CompanyProfileIntegrations.md)
- [CompanyUpdatedWebhookPayload](docs/CompanyUpdatedWebhookPayload.md)
- [CompensationBenchmarkDetailEmployee](docs/CompensationBenchmarkDetailEmployee.md)
- [CompensationBenchmarkDetailEmployeeJobTitle](docs/CompensationBenchmarkDetailEmployeeJobTitle.md)
- [CompensationBenchmarkDetailEmployeeLocation](docs/CompensationBenchmarkDetailEmployeeLocation.md)
- [CompensationBenchmarkDetails](docs/CompensationBenchmarkDetails.md)
- [CompensationBenchmarkDetailsBenchmarkValuesInner](docs/CompensationBenchmarkDetailsBenchmarkValuesInner.md)
- [CompensationBenchmarkDetailsCompanyPayRange](docs/CompensationBenchmarkDetailsCompanyPayRange.md)
- [CompensationBenchmarkDetailsInternalJobPayBand](docs/CompensationBenchmarkDetailsInternalJobPayBand.md)
- [CompensationBenchmarkDetailsMercerBenchmarkDetails](docs/CompensationBenchmarkDetailsMercerBenchmarkDetails.md)
- [CompensationBenchmarkDetailsMercerBenchmarkDetailsValues](docs/CompensationBenchmarkDetailsMercerBenchmarkDetailsValues.md)
- [CompensationBenchmarkDetailsSurveyBenchmarkDetailsInner](docs/CompensationBenchmarkDetailsSurveyBenchmarkDetailsInner.md)
- [CompensationBenchmarkJobLocationEmployee](docs/CompensationBenchmarkJobLocationEmployee.md)
- [CompensationBenchmarkJobLocationEmployeeDivision](docs/CompensationBenchmarkJobLocationEmployeeDivision.md)
- [CompensationBenchmarkJobLocationEmployeeSalary](docs/CompensationBenchmarkJobLocationEmployeeSalary.md)
- [CompensationBenchmarkJobLocationPair](docs/CompensationBenchmarkJobLocationPair.md)
- [CompensationBenchmarkJobLocationPairInternalJobPayBand](docs/CompensationBenchmarkJobLocationPairInternalJobPayBand.md)
- [CompensationBenchmarkJobLocationPairInternalJobPayBandValues](docs/CompensationBenchmarkJobLocationPairInternalJobPayBandValues.md)
- [CompensationBenchmarkJobLocationPairJobDetails](docs/CompensationBenchmarkJobLocationPairJobDetails.md)
- [CompensationBenchmarkJobLocationPairLocationDetails](docs/CompensationBenchmarkJobLocationPairLocationDetails.md)
- [CompensationBenchmarkOverview](docs/CompensationBenchmarkOverview.md)
- [CompensationBenchmarkOverviewValues](docs/CompensationBenchmarkOverviewValues.md)
- [CompensationBenchmarkSource](docs/CompensationBenchmarkSource.md)
- [CompensationBenchmarkingColumnMap](docs/CompensationBenchmarkingColumnMap.md)
- [CompensationBenchmarksList](docs/CompensationBenchmarksList.md)
- [CompensationEquitySettingsResponse](docs/CompensationEquitySettingsResponse.md)
- [CompensationEquitySettingsUpdateRequest](docs/CompensationEquitySettingsUpdateRequest.md)
- [CompensationFeatureSummaryDataObject](docs/CompensationFeatureSummaryDataObject.md)
- [CompensationPlanningBudgetPoolConfig](docs/CompensationPlanningBudgetPoolConfig.md)
- [CompensationPlanningBudgetPoolConfigs](docs/CompensationPlanningBudgetPoolConfigs.md)
- [CompensationPlanningBudgetPoolConfigsBonuses](docs/CompensationPlanningBudgetPoolConfigsBonuses.md)
- [CompensationPlanningBudgetPoolConfigsEquity](docs/CompensationPlanningBudgetPoolConfigsEquity.md)
- [CompensationPlanningBudgetPoolConfigsSalaryIncrease](docs/CompensationPlanningBudgetPoolConfigsSalaryIncrease.md)
- [CompensationPlanningBudgetsView](docs/CompensationPlanningBudgetsView.md)
- [CompensationPlanningBudgetsViewPoolConfigs](docs/CompensationPlanningBudgetsViewPoolConfigs.md)
- [CompensationPlanningCycleAdminsResponse](docs/CompensationPlanningCycleAdminsResponse.md)
- [CompensationPlanningCycleAdminsResponseAdminsInner](docs/CompensationPlanningCycleAdminsResponseAdminsInner.md)
- [CompensationPlanningCycleChangeCommResponse](docs/CompensationPlanningCycleChangeCommResponse.md)
- [CompensationPlanningCycleChangeCommResponseSectionsInner](docs/CompensationPlanningCycleChangeCommResponseSectionsInner.md)
- [CompensationPlanningCycleChangeCommResponseVariablePlaceholdersValue](docs/CompensationPlanningCycleChangeCommResponseVariablePlaceholdersValue.md)
- [CompensationPlanningCycleCompensationTypes](docs/CompensationPlanningCycleCompensationTypes.md)
- [CompensationPlanningCycleCompleteResponse](docs/CompensationPlanningCycleCompleteResponse.md)
- [CompensationPlanningCycleCompleteResponseErrorsInner](docs/CompensationPlanningCycleCompleteResponseErrorsInner.md)
- [CompensationPlanningCycleCreateResponse](docs/CompensationPlanningCycleCreateResponse.md)
- [CompensationPlanningCycleCreateResponseGuidelines](docs/CompensationPlanningCycleCreateResponseGuidelines.md)
- [CompensationPlanningCyclesListResponse](docs/CompensationPlanningCyclesListResponse.md)
- [CompensationPlanningCyclesListResponseCompensationPlanningCyclesInner](docs/CompensationPlanningCyclesListResponseCompensationPlanningCyclesInner.md)
- [CompensationPlanningSummaryResponseDataObject](docs/CompensationPlanningSummaryResponseDataObject.md)
- [CompensationToolsDataObject](docs/CompensationToolsDataObject.md)
- [CompensationToolsResponse](docs/CompensationToolsResponse.md)
- [CompensationUpsellData](docs/CompensationUpsellData.md)
- [CompletedQuestionsAndResponseDataObject](docs/CompletedQuestionsAndResponseDataObject.md)
- [ConversionRateDataObject](docs/ConversionRateDataObject.md)
- [CountriesOptionsResponse](docs/CountriesOptionsResponse.md)
- [CountrySchema](docs/CountrySchema.md)
- [CreateApplicationCommentRequest](docs/CreateApplicationCommentRequest.md)
- [CreateCandidateResponse](docs/CreateCandidateResponse.md)
- [CreateCommentResponse](docs/CreateCommentResponse.md)
- [CreateCompensationBenchmarkRequest](docs/CreateCompensationBenchmarkRequest.md)
- [CreateCompensationBenchmarkSourceRequest](docs/CreateCompensationBenchmarkSourceRequest.md)
- [CreateEmployeeOnboardingExperienceRequest](docs/CreateEmployeeOnboardingExperienceRequest.md)
- [CreateEmployeeTrainingRecordRequest](docs/CreateEmployeeTrainingRecordRequest.md)
- [CreateEmployeeTrainingRecordRequestCost](docs/CreateEmployeeTrainingRecordRequestCost.md)
- [CreateGoalCommentRequest](docs/CreateGoalCommentRequest.md)
- [CreateGoalRequest](docs/CreateGoalRequest.md)
- [CreateGoalRequestMilestonesInner](docs/CreateGoalRequestMilestonesInner.md)
- [CreateJobOpeningResponse](docs/CreateJobOpeningResponse.md)
- [CreateLocationRequest](docs/CreateLocationRequest.md)
- [CreateLocationRequestAddress](docs/CreateLocationRequestAddress.md)
- [CreateNewHirePacketRequest](docs/CreateNewHirePacketRequest.md)
- [CreateTrainingCategoryRequest](docs/CreateTrainingCategoryRequest.md)
- [CreateTrainingTypeRequest](docs/CreateTrainingTypeRequest.md)
- [CreateTrainingTypeRequestCategory](docs/CreateTrainingTypeRequestCategory.md)
- [CreateWebhookBadRequestResponse](docs/CreateWebhookBadRequestResponse.md)
- [CreatedCompensationBenchmark](docs/CreatedCompensationBenchmark.md)
- [CreatedCompensationBenchmarkSource](docs/CreatedCompensationBenchmarkSource.md)
- [CreatedTimeOffRequest](docs/CreatedTimeOffRequest.md)
- [CreatedTimeOffRequestAmount](docs/CreatedTimeOffRequestAmount.md)
- [CreatedTimeOffRequestNotes](docs/CreatedTimeOffRequestNotes.md)
- [CreatedTimeOffRequestStatus](docs/CreatedTimeOffRequestStatus.md)
- [CreatedTimeOffRequestType](docs/CreatedTimeOffRequestType.md)
- [CurrencyConversionRateResponse](docs/CurrencyConversionRateResponse.md)
- [CurrencyConversionsResponse](docs/CurrencyConversionsResponse.md)
- [CurrentWorksheetDataObject](docs/CurrentWorksheetDataObject.md)
- [CursorPagedResponseMetadata](docs/CursorPagedResponseMetadata.md)
- [CursorPagesResponse](docs/CursorPagesResponse.md)
- [CustomFieldDefinitionResponseObject](docs/CustomFieldDefinitionResponseObject.md)
- [CustomFieldDefinitionResponseObjectValuesInner](docs/CustomFieldDefinitionResponseObjectValuesInner.md)
- [CustomFieldRequest](docs/CustomFieldRequest.md)
- [CustomFieldTypeViewObject](docs/CustomFieldTypeViewObject.md)
- [CustomFieldViewObject](docs/CustomFieldViewObject.md)
- [CustomFieldsListResponse](docs/CustomFieldsListResponse.md)
- [CustomReportResponse](docs/CustomReportResponse.md)
- [CustomReportResponseFieldsInner](docs/CustomReportResponseFieldsInner.md)
- [CustomTableFieldRequest](docs/CustomTableFieldRequest.md)
- [CustomTableFieldViewObject](docs/CustomTableFieldViewObject.md)
- [CustomTableRequest](docs/CustomTableRequest.md)
- [CustomTableRequestTab](docs/CustomTableRequestTab.md)
- [CustomTableViewObject](docs/CustomTableViewObject.md)
- [CustomTablesListResponse](docs/CustomTablesListResponse.md)
- [CycleDetailsSummaryDataObject](docs/CycleDetailsSummaryDataObject.md)
- [DataRequest](docs/DataRequest.md)
- [DataRequestAggregations](docs/DataRequestAggregations.md)
- [DataRequestFilters](docs/DataRequestFilters.md)
- [DataRequestFiltersFiltersInner](docs/DataRequestFiltersFiltersInner.md)
- [DataRequestGroupByInner](docs/DataRequestGroupByInner.md)
- [DataRequestGroupByInnerOneOf](docs/DataRequestGroupByInnerOneOf.md)
- [DataRequestGroupByInnerOneOfBucket](docs/DataRequestGroupByInnerOneOfBucket.md)
- [DataRequestHavingInner](docs/DataRequestHavingInner.md)
- [DataRequestSortByInner](docs/DataRequestSortByInner.md)
- [DatasetDataResponseV2](docs/DatasetDataResponseV2.md)
- [DatasetDataResponseV2DataInner](docs/DatasetDataResponseV2DataInner.md)
- [DatasetDataResponseV2DataInnerFieldsValue](docs/DatasetDataResponseV2DataInnerFieldsValue.md)
- [DatasetDataResponseV2Links](docs/DatasetDataResponseV2Links.md)
- [DatasetDataResponseV2Meta](docs/DatasetDataResponseV2Meta.md)
- [DatasetFieldsResponse](docs/DatasetFieldsResponse.md)
- [DatasetResponseV1](docs/DatasetResponseV1.md)
- [DatasetV1](docs/DatasetV1.md)
- [DatasetsResponseV12](docs/DatasetsResponseV12.md)
- [DatasetsResponseV12DatasetsInner](docs/DatasetsResponseV12DatasetsInner.md)
- [DeleteCompensationBenchmarkSourceRequest](docs/DeleteCompensationBenchmarkSourceRequest.md)
- [DeleteCompensationBenchmarkSourceResponse](docs/DeleteCompensationBenchmarkSourceResponse.md)
- [DetailsAndCurrencyRequestDataObject](docs/DetailsAndCurrencyRequestDataObject.md)
- [DetailsAndCurrencyResponseDataObject](docs/DetailsAndCurrencyResponseDataObject.md)
- [DetailsAndCurrencySummaryDataObject](docs/DetailsAndCurrencySummaryDataObject.md)
- [Employee](docs/Employee.md)
- [EmployeeBenefitFilters](docs/EmployeeBenefitFilters.md)
- [EmployeeBenefitFiltersFilters](docs/EmployeeBenefitFiltersFilters.md)
- [EmployeeBenefitsListResponse](docs/EmployeeBenefitsListResponse.md)
- [EmployeeBenefitsListResponseEmployeeBenefitsInner](docs/EmployeeBenefitsListResponseEmployeeBenefitsInner.md)
- [EmployeeBenefitsListResponseEmployeeBenefitsInnerEmployeeBenefitInner](docs/EmployeeBenefitsListResponseEmployeeBenefitsInnerEmployeeBenefitInner.md)
- [EmployeeBudgetAllocationsView](docs/EmployeeBudgetAllocationsView.md)
- [EmployeeCreatedWebhookPayload](docs/EmployeeCreatedWebhookPayload.md)
- [EmployeeCreatedWebhookPayloadData](docs/EmployeeCreatedWebhookPayloadData.md)
- [EmployeeCursorPaginationQueryObject](docs/EmployeeCursorPaginationQueryObject.md)
- [EmployeeDeletedWebhookPayload](docs/EmployeeDeletedWebhookPayload.md)
- [EmployeeDeletedWebhookPayloadData](docs/EmployeeDeletedWebhookPayloadData.md)
- [EmployeeDependent](docs/EmployeeDependent.md)
- [EmployeeDependentsResponse](docs/EmployeeDependentsResponse.md)
- [EmployeeDependentsResponseEmployeeDependentsInner](docs/EmployeeDependentsResponseEmployeeDependentsInner.md)
- [EmployeeDetailsDataObject](docs/EmployeeDetailsDataObject.md)
- [EmployeeFileUpdate](docs/EmployeeFileUpdate.md)
- [EmployeeOptionalField](docs/EmployeeOptionalField.md)
- [EmployeePhotoJsonResponse](docs/EmployeePhotoJsonResponse.md)
- [EmployeePickerResponseDataObject](docs/EmployeePickerResponseDataObject.md)
- [EmployeePickerSummaryDataObject](docs/EmployeePickerSummaryDataObject.md)
- [EmployeeRecommendationDataObject](docs/EmployeeRecommendationDataObject.md)
- [EmployeeResponse](docs/EmployeeResponse.md)
- [EmployeeResponseAggregationsInner](docs/EmployeeResponseAggregationsInner.md)
- [EmployeeStringCodeErrorResponseV1](docs/EmployeeStringCodeErrorResponseV1.md)
- [EmployeeStringCodeErrorResponseV1Error](docs/EmployeeStringCodeErrorResponseV1Error.md)
- [EmployeeTableRow](docs/EmployeeTableRow.md)
- [EmployeeTableRowValue](docs/EmployeeTableRowValue.md)
- [EmployeeTableRowValueAnyOf](docs/EmployeeTableRowValueAnyOf.md)
- [EmployeeTableRowValueAnyOfInner](docs/EmployeeTableRowValueAnyOfInner.md)
- [EmployeeTimeOffBulkUnassignPolicyAssignmentErrorV1](docs/EmployeeTimeOffBulkUnassignPolicyAssignmentErrorV1.md)
- [EmployeeTimeOffBulkUnassignPolicyAssignmentRecordV1](docs/EmployeeTimeOffBulkUnassignPolicyAssignmentRecordV1.md)
- [EmployeeTimeOffBulkUnassignPolicyAssignmentV1](docs/EmployeeTimeOffBulkUnassignPolicyAssignmentV1.md)
- [EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1](docs/EmployeeTimeOffBulkUnassignPolicyAssignmentsResponseV1.md)
- [EmployeeTimeOffCreatePolicyAssignmentV1](docs/EmployeeTimeOffCreatePolicyAssignmentV1.md)
- [EmployeeTimeOffPolicyAssignment](docs/EmployeeTimeOffPolicyAssignment.md)
- [EmployeeTimeOffPolicyAssignmentListResponseV1](docs/EmployeeTimeOffPolicyAssignmentListResponseV1.md)
- [EmployeeTimeOffPolicyAssignmentListResponseV1Links](docs/EmployeeTimeOffPolicyAssignmentListResponseV1Links.md)
- [EmployeeTimeOffPolicyAssignmentListResponseV1Meta](docs/EmployeeTimeOffPolicyAssignmentListResponseV1Meta.md)
- [EmployeeTimeOffPolicyAssignmentV1](docs/EmployeeTimeOffPolicyAssignmentV1.md)
- [EmployeeTimeOffPolicyAssignmentV11](docs/EmployeeTimeOffPolicyAssignmentV11.md)
- [EmployeeTimeOffPolicyAssignmentWithSupersededV1](docs/EmployeeTimeOffPolicyAssignmentWithSupersededV1.md)
- [EmployeeTimeOffRequestApproverResponseInner](docs/EmployeeTimeOffRequestApproverResponseInner.md)
- [EmployeeTimeOffUpdatePolicyAssignmentV1](docs/EmployeeTimeOffUpdatePolicyAssignmentV1.md)
- [EmployeeTimesheetEntryTransformer](docs/EmployeeTimesheetEntryTransformer.md)
- [EmployeeUpdatedWebhookPayload](docs/EmployeeUpdatedWebhookPayload.md)
- [EmployeeUpdatedWebhookPayloadData](docs/EmployeeUpdatedWebhookPayloadData.md)
- [EmployeeValue](docs/EmployeeValue.md)
- [EmployeeValueAnyOfInner](docs/EmployeeValueAnyOfInner.md)
- [EmployeeVerificationIntegration](docs/EmployeeVerificationIntegration.md)
- [EmployeeVerificationIntegrationResponse](docs/EmployeeVerificationIntegrationResponse.md)
- [EmployeeVerificationLifecycleEmailAcceptedResponse](docs/EmployeeVerificationLifecycleEmailAcceptedResponse.md)
- [EmployeeVerificationPublicApiRecord](docs/EmployeeVerificationPublicApiRecord.md)
- [EmployeeVerificationUpdateResponse](docs/EmployeeVerificationUpdateResponse.md)
- [EmployeeVerificationsListResponse](docs/EmployeeVerificationsListResponse.md)
- [EmployeesDirectoryJsonResponse](docs/EmployeesDirectoryJsonResponse.md)
- [EmployeesDirectoryJsonResponseFieldsInner](docs/EmployeesDirectoryJsonResponseFieldsInner.md)
- [EmployeesDirectoryXmlResponse](docs/EmployeesDirectoryXmlResponse.md)
- [EmployeesDirectoryXmlResponseEmployees](docs/EmployeesDirectoryXmlResponseEmployees.md)
- [EmployeesDirectoryXmlResponseEmployeesEmployeeInner](docs/EmployeesDirectoryXmlResponseEmployeesEmployeeInner.md)
- [EmployeesDirectoryXmlResponseEmployeesEmployeeInnerFieldInner](docs/EmployeesDirectoryXmlResponseEmployeesEmployeeInnerFieldInner.md)
- [EmployeesDirectoryXmlResponseFieldset](docs/EmployeesDirectoryXmlResponseFieldset.md)
- [EmployeesDirectoryXmlResponseFieldsetFieldInner](docs/EmployeesDirectoryXmlResponseFieldsetFieldInner.md)
- [ErrorResponse](docs/ErrorResponse.md)
- [ErrorResponseError](docs/ErrorResponseError.md)
- [Field1](docs/Field1.md)
- [Field1Id](docs/Field1Id.md)
- [FieldOptionsRequestSchema](docs/FieldOptionsRequestSchema.md)
- [FieldOptionsRequestSchemaDependentFieldsValueInner](docs/FieldOptionsRequestSchemaDependentFieldsValueInner.md)
- [FieldOptionsTransformer](docs/FieldOptionsTransformer.md)
- [FieldOptionsTransformerId](docs/FieldOptionsTransformerId.md)
- [FinalApproverDataObject](docs/FinalApproverDataObject.md)
- [ForbiddenV1](docs/ForbiddenV1.md)
- [ForbiddenV1Error](docs/ForbiddenV1Error.md)
- [GetBreakPolicySuggestionsRequest](docs/GetBreakPolicySuggestionsRequest.md)
- [GetCompanyReportResponse](docs/GetCompanyReportResponse.md)
- [GetDataFromDatasetV2Request](docs/GetDataFromDatasetV2Request.md)
- [GetEmployeeResponse](docs/GetEmployeeResponse.md)
- [GetEmployeesEmployeeBaseResponse](docs/GetEmployeesEmployeeBaseResponse.md)
- [GetEmployeesEmployeeResponse](docs/GetEmployeesEmployeeResponse.md)
- [GetEmployeesEmployeeResponseAllOfOvertimeRate](docs/GetEmployeesEmployeeResponseAllOfOvertimeRate.md)
- [GetEmployeesEmployeeResponseAllOfPayRate](docs/GetEmployeesEmployeeResponseAllOfPayRate.md)
- [GetEmployeesEmployeeResponseAllOfTeams](docs/GetEmployeesEmployeeResponseAllOfTeams.md)
- [GetEmployeesFilterRequestObject](docs/GetEmployeesFilterRequestObject.md)
- [GetEmployeesResponseObject](docs/GetEmployeesResponseObject.md)
- [GetEmployeesResponseObjectLinks](docs/GetEmployeesResponseObjectLinks.md)
- [GetEmployeesResponseObjectLinksNext](docs/GetEmployeesResponseObjectLinksNext.md)
- [GetEmployeesResponseObjectLinksPrev](docs/GetEmployeesResponseObjectLinksPrev.md)
- [GetEmployeesResponseObjectLinksSelf](docs/GetEmployeesResponseObjectLinksSelf.md)
- [GlobalHolidayGlobalHolidayV1](docs/GlobalHolidayGlobalHolidayV1.md)
- [GoalAggregate](docs/GoalAggregate.md)
- [GoalAggregateAlignsWithOptionsInner](docs/GoalAggregateAlignsWithOptionsInner.md)
- [GoalAggregateCommentsInner](docs/GoalAggregateCommentsInner.md)
- [GoalAggregatePersonsInner](docs/GoalAggregatePersonsInner.md)
- [GoalCommentResponse](docs/GoalCommentResponse.md)
- [GoalCommentsResponse](docs/GoalCommentsResponse.md)
- [GoalCommentsResponseCommentsInner](docs/GoalCommentsResponseCommentsInner.md)
- [GoalErrorResponseV11](docs/GoalErrorResponseV11.md)
- [GoalErrorResponseV11Error](docs/GoalErrorResponseV11Error.md)
- [GoalErrorResponseV11ErrorCode](docs/GoalErrorResponseV11ErrorCode.md)
- [GoalFiltersV1](docs/GoalFiltersV1.md)
- [GoalFiltersV11](docs/GoalFiltersV11.md)
- [GoalFiltersV11FiltersInner](docs/GoalFiltersV11FiltersInner.md)
- [GoalFiltersV11FiltersInnerActions](docs/GoalFiltersV11FiltersInnerActions.md)
- [GoalFiltersV1FiltersInner](docs/GoalFiltersV1FiltersInner.md)
- [GoalResponse](docs/GoalResponse.md)
- [GoalsAggregateV1](docs/GoalsAggregateV1.md)
- [GoalsAggregateV11](docs/GoalsAggregateV11.md)
- [GoalsAggregateV11CommentsInner](docs/GoalsAggregateV11CommentsInner.md)
- [GoalsAggregateV12](docs/GoalsAggregateV12.md)
- [GoalsAggregateV12CommentsInner](docs/GoalsAggregateV12CommentsInner.md)
- [GoalsAggregateV1CommentsInner](docs/GoalsAggregateV1CommentsInner.md)
- [GoalsAggregateV1PersonsInner](docs/GoalsAggregateV1PersonsInner.md)
- [GoalsList](docs/GoalsList.md)
- [GroupedApprovalFlowsViewObject](docs/GroupedApprovalFlowsViewObject.md)
- [HiringLead](docs/HiringLead.md)
- [HolidayBulkInsertCompanyHolidayErrorV1](docs/HolidayBulkInsertCompanyHolidayErrorV1.md)
- [HolidayBulkInsertCompanyHolidayRecordV1](docs/HolidayBulkInsertCompanyHolidayRecordV1.md)
- [HolidayBulkInsertCompanyHolidaysFailureResponseV1](docs/HolidayBulkInsertCompanyHolidaysFailureResponseV1.md)
- [HolidayBulkInsertCompanyHolidaysResponseV1](docs/HolidayBulkInsertCompanyHolidaysResponseV1.md)
- [HolidayCatalogHolidayListResponseV1](docs/HolidayCatalogHolidayListResponseV1.md)
- [HolidayCatalogHolidayListResponseV1Links](docs/HolidayCatalogHolidayListResponseV1Links.md)
- [HolidayCatalogHolidayListResponseV1LinksNext](docs/HolidayCatalogHolidayListResponseV1LinksNext.md)
- [HolidayCatalogHolidayListResponseV1LinksPrev](docs/HolidayCatalogHolidayListResponseV1LinksPrev.md)
- [HolidayCompanyHolidayAudienceV1](docs/HolidayCompanyHolidayAudienceV1.md)
- [HolidayCompanyHolidayListResponseV1](docs/HolidayCompanyHolidayListResponseV1.md)
- [HolidayCompanyHolidayListResponseV1Links](docs/HolidayCompanyHolidayListResponseV1Links.md)
- [HolidayCompanyHolidayListResponseV1LinksNext](docs/HolidayCompanyHolidayListResponseV1LinksNext.md)
- [HolidayCompanyHolidayListResponseV1LinksPrev](docs/HolidayCompanyHolidayListResponseV1LinksPrev.md)
- [HolidayCompanyHolidayListResponseV1Meta](docs/HolidayCompanyHolidayListResponseV1Meta.md)
- [HolidayCompanyHolidayPayStatusHoursV1](docs/HolidayCompanyHolidayPayStatusHoursV1.md)
- [HolidayCompanyHolidayPayV1](docs/HolidayCompanyHolidayPayV1.md)
- [HolidayCompanyHolidayV1](docs/HolidayCompanyHolidayV1.md)
- [HolidayCreateCompanyHolidayRequestV1](docs/HolidayCreateCompanyHolidayRequestV1.md)
- [HolidayUpdateCompanyHolidayRequestV1](docs/HolidayUpdateCompanyHolidayRequestV1.md)
- [HourEntriesRequestSchema](docs/HourEntriesRequestSchema.md)
- [HourEntryCreateHourEntryV1](docs/HourEntryCreateHourEntryV1.md)
- [HourEntryIdsSchema](docs/HourEntryIdsSchema.md)
- [HourEntryPatchHourEntryV1](docs/HourEntryPatchHourEntryV1.md)
- [HourEntrySchema](docs/HourEntrySchema.md)
- [ImportCompensationBenchmarksResponse](docs/ImportCompensationBenchmarksResponse.md)
- [ImportCompensationPlanningCycleBudgetBreakdownRequest](docs/ImportCompensationPlanningCycleBudgetBreakdownRequest.md)
- [ImportCompensationPlanningCycleBudgetBreakdownRequestBudgetBreakdownInner](docs/ImportCompensationPlanningCycleBudgetBreakdownRequestBudgetBreakdownInner.md)
- [Industry](docs/Industry.md)
- [InlineObject](docs/InlineObject.md)
- [InlineObject1](docs/InlineObject1.md)
- [InlineObject1EmployeesInner](docs/InlineObject1EmployeesInner.md)
- [InlineObject1Status](docs/InlineObject1Status.md)
- [InlineObject2](docs/InlineObject2.md)
- [InlineObject2Inner](docs/InlineObject2Inner.md)
- [JobSummary](docs/JobSummary.md)
- [JobSummaryDepartment](docs/JobSummaryDepartment.md)
- [JobSummaryHiringLead](docs/JobSummaryHiringLead.md)
- [JobSummaryLocation](docs/JobSummaryLocation.md)
- [JobSummaryStatus](docs/JobSummaryStatus.md)
- [JsonEmployeeFiles](docs/JsonEmployeeFiles.md)
- [JsonEmployeeFilesCategoriesInner](docs/JsonEmployeeFilesCategoriesInner.md)
- [JsonEmployeeFilesCategoriesInnerFilesInner](docs/JsonEmployeeFilesCategoriesInnerFilesInner.md)
- [JsonEmployeeFilesEmployee](docs/JsonEmployeeFilesEmployee.md)
- [LegacyReportFieldMapResponse](docs/LegacyReportFieldMapResponse.md)
- [LegacyReportFieldMapResponseMappingsInner](docs/LegacyReportFieldMapResponseMappingsInner.md)
- [LegacyReportFieldMapResponseMappingsInnerQualifier](docs/LegacyReportFieldMapResponseMappingsInnerQualifier.md)
- [LegacyReportIDMapResponse](docs/LegacyReportIDMapResponse.md)
- [LegacyReportIDMapResponseMappingsInner](docs/LegacyReportIDMapResponseMappingsInner.md)
- [LevelAndBandData](docs/LevelAndBandData.md)
- [LevelsAndBandsColumnMap](docs/LevelsAndBandsColumnMap.md)
- [LevelsAndBandsGroupStatusCounts](docs/LevelsAndBandsGroupStatusCounts.md)
- [LevelsAndBandsJobTitleAssignment](docs/LevelsAndBandsJobTitleAssignment.md)
- [LevelsAndBandsJobTitleAssignmentsRequest](docs/LevelsAndBandsJobTitleAssignmentsRequest.md)
- [LevelsAndBandsPayBandValue](docs/LevelsAndBandsPayBandValue.md)
- [LevelsAndBandsUploadResponse](docs/LevelsAndBandsUploadResponse.md)
- [ListFieldDetail](docs/ListFieldDetail.md)
- [ListFieldOption](docs/ListFieldOption.md)
- [ListFieldValues](docs/ListFieldValues.md)
- [ListFieldValuesOptionsInner](docs/ListFieldValuesOptionsInner.md)
- [ListFieldValuesXml](docs/ListFieldValuesXml.md)
- [ListFieldValuesXmlOptionInner](docs/ListFieldValuesXmlOptionInner.md)
- [ListUsersResponseValue](docs/ListUsersResponseValue.md)
- [ListUsersXmlResponse](docs/ListUsersXmlResponse.md)
- [ListUsersXmlResponseUserInner](docs/ListUsersXmlResponseUserInner.md)
- [ListValueViewObject](docs/ListValueViewObject.md)
- [LocationResponseObject](docs/LocationResponseObject.md)
- [LocationResponseObjectAddress](docs/LocationResponseObjectAddress.md)
- [LocationResponseObjectAddressCountry](docs/LocationResponseObjectAddressCountry.md)
- [LocationResponseObjectAddressState](docs/LocationResponseObjectAddressState.md)
- [LoginFailureResponse](docs/LoginFailureResponse.md)
- [LoginFailureXmlResponse](docs/LoginFailureXmlResponse.md)
- [LoginResponse](docs/LoginResponse.md)
- [LoginXmlResponse](docs/LoginXmlResponse.md)
- [MemberBenefitEvent](docs/MemberBenefitEvent.md)
- [MemberBenefitEventCoveragesInner](docs/MemberBenefitEventCoveragesInner.md)
- [MemberBenefitEventCoveragesInnerEventsInner](docs/MemberBenefitEventCoveragesInnerEventsInner.md)
- [MemberBenefitEventsResponse](docs/MemberBenefitEventsResponse.md)
- [MemberBenefitsGetPermissionDeniedResponse](docs/MemberBenefitsGetPermissionDeniedResponse.md)
- [MemberBenefitsGetSuccessResponse](docs/MemberBenefitsGetSuccessResponse.md)
- [MemberBenefitsGetSuccessResponseDataInner](docs/MemberBenefitsGetSuccessResponseDataInner.md)
- [MemberBenefitsGetSuccessResponseDataInnerPlansInner](docs/MemberBenefitsGetSuccessResponseDataInnerPlansInner.md)
- [MemberBenefitsGetSuccessResponseDataInnerPlansInnerDateRangesInner](docs/MemberBenefitsGetSuccessResponseDataInnerPlansInnerDateRangesInner.md)
- [MemberBenefitsGetSuccessResponseLinks](docs/MemberBenefitsGetSuccessResponseLinks.md)
- [MemberBenefitsGetSuccessResponseLinksNext](docs/MemberBenefitsGetSuccessResponseLinksNext.md)
- [MemberBenefitsGetSuccessResponseLinksPrev](docs/MemberBenefitsGetSuccessResponseLinksPrev.md)
- [MemberBenefitsGetSuccessResponseMeta](docs/MemberBenefitsGetSuccessResponseMeta.md)
- [MemberBenefitsGetValidationErrorResponse](docs/MemberBenefitsGetValidationErrorResponse.md)
- [MetaCompanyPropertiesResponse](docs/MetaCompanyPropertiesResponse.md)
- [MetaCurrencyTypeItem](docs/MetaCurrencyTypeItem.md)
- [ModelField](docs/ModelField.md)
- [MoneyData](docs/MoneyData.md)
- [MonitorFieldList](docs/MonitorFieldList.md)
- [MonitorFieldListFieldsInner](docs/MonitorFieldListFieldsInner.md)
- [NewHirePacketGtkyAnswerVisibilityItem](docs/NewHirePacketGtkyAnswerVisibilityItem.md)
- [NewHirePacketGtkyAnswerVisibilityRequest](docs/NewHirePacketGtkyAnswerVisibilityRequest.md)
- [NewHirePacketGtkyAnswerVisibilityResponse](docs/NewHirePacketGtkyAnswerVisibilityResponse.md)
- [NewHirePacketPublicApi](docs/NewHirePacketPublicApi.md)
- [NewHirePacketPublicApiWritableBody](docs/NewHirePacketPublicApiWritableBody.md)
- [NewHirePacketsListResponse](docs/NewHirePacketsListResponse.md)
- [NewHireWidgetItem](docs/NewHireWidgetItem.md)
- [NewHireWidgetResponse](docs/NewHireWidgetResponse.md)
- [NewWebHook](docs/NewWebHook.md)
- [OnboardingExperiencePublicApi](docs/OnboardingExperiencePublicApi.md)
- [OnboardingExperiencesListResponse](docs/OnboardingExperiencesListResponse.md)
- [PagedLocationResponse](docs/PagedLocationResponse.md)
- [PagedResponse](docs/PagedResponse.md)
- [Pagination](docs/Pagination.md)
- [PaginationMetaData](docs/PaginationMetaData.md)
- [PatchCompanyProfileCompanyInformationRequest](docs/PatchCompanyProfileCompanyInformationRequest.md)
- [PatchCompanyProfileCompanyInformationRequestAddress](docs/PatchCompanyProfileCompanyInformationRequestAddress.md)
- [PayBandValuesData](docs/PayBandValuesData.md)
- [PayGradesAndBandsConfigurationStatus](docs/PayGradesAndBandsConfigurationStatus.md)
- [PayGradesAndBandsConfigurationStatusJobTitles](docs/PayGradesAndBandsConfigurationStatusJobTitles.md)
- [PayGradesAndBandsConfigurationStatusJobTitlesWarningsInner](docs/PayGradesAndBandsConfigurationStatusJobTitlesWarningsInner.md)
- [PayGradesAndBandsConfigurationStatusLevels](docs/PayGradesAndBandsConfigurationStatusLevels.md)
- [PayGradesAndBandsConfigurationStatusLevelsErrorsInner](docs/PayGradesAndBandsConfigurationStatusLevelsErrorsInner.md)
- [PayGradesAndBandsConfigurationStatusPayBands](docs/PayGradesAndBandsConfigurationStatusPayBands.md)
- [PayGradesAndBandsConfigurationStatusReview](docs/PayGradesAndBandsConfigurationStatusReview.md)
- [PayGradesAndBandsDeleteGroupsResponse](docs/PayGradesAndBandsDeleteGroupsResponse.md)
- [PayGradesAndBandsDeleteHierarchyGroup](docs/PayGradesAndBandsDeleteHierarchyGroup.md)
- [PayGradesAndBandsDeleteHierarchyJobTitle](docs/PayGradesAndBandsDeleteHierarchyJobTitle.md)
- [PayGradesAndBandsDeleteHierarchyLevel](docs/PayGradesAndBandsDeleteHierarchyLevel.md)
- [PayGradesAndBandsDeleteLevelResponse](docs/PayGradesAndBandsDeleteLevelResponse.md)
- [PayGradesAndBandsDeleteResponse](docs/PayGradesAndBandsDeleteResponse.md)
- [PayGradesAndBandsJobTitleAssignmentsGroup](docs/PayGradesAndBandsJobTitleAssignmentsGroup.md)
- [PayGradesAndBandsJobTitleAssignmentsJobTitle](docs/PayGradesAndBandsJobTitleAssignmentsJobTitle.md)
- [PayGradesAndBandsJobTitleAssignmentsLevel](docs/PayGradesAndBandsJobTitleAssignmentsLevel.md)
- [PayGradesAndBandsJobTitleAssignmentsResponse](docs/PayGradesAndBandsJobTitleAssignmentsResponse.md)
- [PayGradesAndBandsJobTitleEmployee](docs/PayGradesAndBandsJobTitleEmployee.md)
- [PayGradesAndBandsJobTitleWithEmployees](docs/PayGradesAndBandsJobTitleWithEmployees.md)
- [PayGradesAndBandsLevel](docs/PayGradesAndBandsLevel.md)
- [PayGradesAndBandsLevelJobTitle](docs/PayGradesAndBandsLevelJobTitle.md)
- [PayGradesAndBandsLevelsGroup](docs/PayGradesAndBandsLevelsGroup.md)
- [PayGradesAndBandsLevelsResponse](docs/PayGradesAndBandsLevelsResponse.md)
- [PayGradesAndBandsPayBandJobTitle](docs/PayGradesAndBandsPayBandJobTitle.md)
- [PayGradesAndBandsPayBandLevel](docs/PayGradesAndBandsPayBandLevel.md)
- [PayGradesAndBandsPayBandsGroup](docs/PayGradesAndBandsPayBandsGroup.md)
- [PayGradesAndBandsPayBandsResponse](docs/PayGradesAndBandsPayBandsResponse.md)
- [PayGradesAndBandsPublishResponse](docs/PayGradesAndBandsPublishResponse.md)
- [PayGradesAndBandsPublishedGroup](docs/PayGradesAndBandsPublishedGroup.md)
- [PayGradesAndBandsPublishedJobTitle](docs/PayGradesAndBandsPublishedJobTitle.md)
- [PayGradesAndBandsPublishedLevel](docs/PayGradesAndBandsPublishedLevel.md)
- [PayGradesAndBandsPublishedResponse](docs/PayGradesAndBandsPublishedResponse.md)
- [PayGradesAndBandsReviewGroup](docs/PayGradesAndBandsReviewGroup.md)
- [PayGradesAndBandsReviewJobTitle](docs/PayGradesAndBandsReviewJobTitle.md)
- [PayGradesAndBandsReviewLevel](docs/PayGradesAndBandsReviewLevel.md)
- [PayGradesAndBandsReviewResponse](docs/PayGradesAndBandsReviewResponse.md)
- [PayGradesAndBandsSaveLevelsResponse](docs/PayGradesAndBandsSaveLevelsResponse.md)
- [PayGradesAndBandsUpdateJobTitlesResponse](docs/PayGradesAndBandsUpdateJobTitlesResponse.md)
- [PayGradesAndBandsUpdateLevel](docs/PayGradesAndBandsUpdateLevel.md)
- [PayGradesAndBandsUpdateLevelsGroup](docs/PayGradesAndBandsUpdateLevelsGroup.md)
- [PayGradesAndBandsUpdateLevelsRequest](docs/PayGradesAndBandsUpdateLevelsRequest.md)
- [PayGradesAndBandsUpdatePayBandItem](docs/PayGradesAndBandsUpdatePayBandItem.md)
- [PayGradesAndBandsUpdatePayBandsResponse](docs/PayGradesAndBandsUpdatePayBandsResponse.md)
- [PerformanceScoresData](docs/PerformanceScoresData.md)
- [PersonInfoApiTransformer](docs/PersonInfoApiTransformer.md)
- [PostNewEmployee](docs/PostNewEmployee.md)
- [ProblemDetailsResponse](docs/ProblemDetailsResponse.md)
- [ProblemDetailsResponseV2](docs/ProblemDetailsResponseV2.md)
- [ProjectCreateRequestSchema](docs/ProjectCreateRequestSchema.md)
- [ProjectCreateTimeTrackingProjectTaskV1](docs/ProjectCreateTimeTrackingProjectTaskV1.md)
- [ProjectCreateTimeTrackingProjectV1](docs/ProjectCreateTimeTrackingProjectV1.md)
- [ProjectCreateTimeTrackingProjectV1TasksInner](docs/ProjectCreateTimeTrackingProjectV1TasksInner.md)
- [ProjectInfoApiTransformer](docs/ProjectInfoApiTransformer.md)
- [ProjectInfoApiTransformerProject](docs/ProjectInfoApiTransformerProject.md)
- [ProjectInfoApiTransformerTask](docs/ProjectInfoApiTransformerTask.md)
- [ProjectLegacyErrorResponseV1](docs/ProjectLegacyErrorResponseV1.md)
- [ProjectLegacyErrorResponseV1Error](docs/ProjectLegacyErrorResponseV1Error.md)
- [ProjectPaginatedResponseDataV1](docs/ProjectPaginatedResponseDataV1.md)
- [ProjectPaginatedResponseDataV1Meta](docs/ProjectPaginatedResponseDataV1Meta.md)
- [ProjectPaginatedTasksResponseV1](docs/ProjectPaginatedTasksResponseV1.md)
- [ProjectPaginatedTasksResponseV1Links](docs/ProjectPaginatedTasksResponseV1Links.md)
- [ProjectPaginatedTasksResponseV1LinksPrev](docs/ProjectPaginatedTasksResponseV1LinksPrev.md)
- [ProjectPaginatedTasksResponseV1Meta](docs/ProjectPaginatedTasksResponseV1Meta.md)
- [ProjectPaginatedTimeTrackingProjectsResponseV1](docs/ProjectPaginatedTimeTrackingProjectsResponseV1.md)
- [ProjectStandardApiErrorResponseV1](docs/ProjectStandardApiErrorResponseV1.md)
- [ProjectTimeTrackingProjectV1](docs/ProjectTimeTrackingProjectV1.md)
- [ProjectTimeTrackingTaskV1](docs/ProjectTimeTrackingTaskV1.md)
- [ProjectUpdateTimeTrackingProjectTaskV1](docs/ProjectUpdateTimeTrackingProjectTaskV1.md)
- [ProjectUpdateTimeTrackingProjectV1](docs/ProjectUpdateTimeTrackingProjectV1.md)
- [ProvinceItem](docs/ProvinceItem.md)
- [PublicCustomFieldTypesResponse](docs/PublicCustomFieldTypesResponse.md)
- [PublicListValuesCustomFieldSettingsResponse](docs/PublicListValuesCustomFieldSettingsResponse.md)
- [PublicListValuesCustomFieldSettingsResponseValuesInner](docs/PublicListValuesCustomFieldSettingsResponseValuesInner.md)
- [PutCompanyIndustryCodesRequest](docs/PutCompanyIndustryCodesRequest.md)
- [PutCompanyProfileDisplayNameRequest](docs/PutCompanyProfileDisplayNameRequest.md)
- [RecommendationIncreaseDataObject](docs/RecommendationIncreaseDataObject.md)
- [RecommenderApproverEmployeeDetailDataObject](docs/RecommenderApproverEmployeeDetailDataObject.md)
- [RecommenderDataObject](docs/RecommenderDataObject.md)
- [RemoveCycleAdminSelfResponse](docs/RemoveCycleAdminSelfResponse.md)
- [RemoveTotalRewardsEmployeesRequest](docs/RemoveTotalRewardsEmployeesRequest.md)
- [ReorderCustomTableFieldsRequest](docs/ReorderCustomTableFieldsRequest.md)
- [Report](docs/Report.md)
- [ReportsResponse](docs/ReportsResponse.md)
- [Request](docs/Request.md)
- [RequestCustomReport](docs/RequestCustomReport.md)
- [RequestCustomReportFilters](docs/RequestCustomReportFilters.md)
- [RequestCustomReportFiltersLastChanged](docs/RequestCustomReportFiltersLastChanged.md)
- [RequestCustomReportResponse](docs/RequestCustomReportResponse.md)
- [RequestCustomReportResponseEmployeesInner](docs/RequestCustomReportResponseEmployeesInner.md)
- [RequestCustomReportResponseFieldsInner](docs/RequestCustomReportResponseFieldsInner.md)
- [RewardsAndRecognitionCelebrationTemplateImageDownloadUrlResponseV1](docs/RewardsAndRecognitionCelebrationTemplateImageDownloadUrlResponseV1.md)
- [SaveChangeCommTemplateResponse](docs/SaveChangeCommTemplateResponse.md)
- [SaveRecommendationResponse](docs/SaveRecommendationResponse.md)
- [SchedulingCreateScheduleRequestV1](docs/SchedulingCreateScheduleRequestV1.md)
- [SchedulingCreateSchedulingShiftClaimV1](docs/SchedulingCreateSchedulingShiftClaimV1.md)
- [SchedulingCreateSchedulingShiftRequestV1](docs/SchedulingCreateSchedulingShiftRequestV1.md)
- [SchedulingEvaluateShiftClaimsItemV1](docs/SchedulingEvaluateShiftClaimsItemV1.md)
- [SchedulingEvaluateShiftClaimsV1](docs/SchedulingEvaluateShiftClaimsV1.md)
- [SchedulingOpenShiftListResponseV1](docs/SchedulingOpenShiftListResponseV1.md)
- [SchedulingOpenShiftListResponseV1Links](docs/SchedulingOpenShiftListResponseV1Links.md)
- [SchedulingOpenShiftListResponseV1LinksNext](docs/SchedulingOpenShiftListResponseV1LinksNext.md)
- [SchedulingOpenShiftListResponseV1LinksPrev](docs/SchedulingOpenShiftListResponseV1LinksPrev.md)
- [SchedulingOpenShiftListResponseV1Meta](docs/SchedulingOpenShiftListResponseV1Meta.md)
- [SchedulingPublishShiftsFailureV1](docs/SchedulingPublishShiftsFailureV1.md)
- [SchedulingPublishShiftsRequest](docs/SchedulingPublishShiftsRequest.md)
- [SchedulingPublishShiftsResultV1](docs/SchedulingPublishShiftsResultV1.md)
- [SchedulingScheduleListResponseV1](docs/SchedulingScheduleListResponseV1.md)
- [SchedulingScheduleListResponseV1Links](docs/SchedulingScheduleListResponseV1Links.md)
- [SchedulingScheduleListResponseV1LinksNext](docs/SchedulingScheduleListResponseV1LinksNext.md)
- [SchedulingScheduleListResponseV1LinksPrev](docs/SchedulingScheduleListResponseV1LinksPrev.md)
- [SchedulingScheduleListResponseV1Meta](docs/SchedulingScheduleListResponseV1Meta.md)
- [SchedulingScheduleV1](docs/SchedulingScheduleV1.md)
- [SchedulingSchedulingEvaluationContextV1](docs/SchedulingSchedulingEvaluationContextV1.md)
- [SchedulingSchedulingEvaluationCoverageReasonV1](docs/SchedulingSchedulingEvaluationCoverageReasonV1.md)
- [SchedulingSchedulingEvaluationCoverageV1](docs/SchedulingSchedulingEvaluationCoverageV1.md)
- [SchedulingSchedulingEvaluationDecisionReasonV1](docs/SchedulingSchedulingEvaluationDecisionReasonV1.md)
- [SchedulingSchedulingEvaluationDecisionV1](docs/SchedulingSchedulingEvaluationDecisionV1.md)
- [SchedulingSchedulingEvaluationFindingV1](docs/SchedulingSchedulingEvaluationFindingV1.md)
- [SchedulingSchedulingEvaluationPeriodV1](docs/SchedulingSchedulingEvaluationPeriodV1.md)
- [SchedulingSchedulingEvaluationSubjectV1](docs/SchedulingSchedulingEvaluationSubjectV1.md)
- [SchedulingSchedulingEvaluationV1](docs/SchedulingSchedulingEvaluationV1.md)
- [SchedulingSchedulingOpenShiftV1](docs/SchedulingSchedulingOpenShiftV1.md)
- [SchedulingSchedulingShiftAssessmentV1](docs/SchedulingSchedulingShiftAssessmentV1.md)
- [SchedulingSchedulingShiftAssessmentViolationV1](docs/SchedulingSchedulingShiftAssessmentViolationV1.md)
- [SchedulingSchedulingShiftClaimEvaluationBatchV1](docs/SchedulingSchedulingShiftClaimEvaluationBatchV1.md)
- [SchedulingSchedulingShiftClaimEvaluationErrorV1](docs/SchedulingSchedulingShiftClaimEvaluationErrorV1.md)
- [SchedulingSchedulingShiftClaimEvaluationResultV1](docs/SchedulingSchedulingShiftClaimEvaluationResultV1.md)
- [SchedulingSchedulingShiftClaimShiftV1](docs/SchedulingSchedulingShiftClaimShiftV1.md)
- [SchedulingSchedulingShiftClaimV1](docs/SchedulingSchedulingShiftClaimV1.md)
- [SchedulingSchedulingShiftV1](docs/SchedulingSchedulingShiftV1.md)
- [SchedulingShiftAssessmentListResponseV1](docs/SchedulingShiftAssessmentListResponseV1.md)
- [SchedulingShiftAssessmentListResponseV1Meta](docs/SchedulingShiftAssessmentListResponseV1Meta.md)
- [SchedulingShiftClaimEvaluationRefusalV1](docs/SchedulingShiftClaimEvaluationRefusalV1.md)
- [SchedulingShiftClaimListResponseV1](docs/SchedulingShiftClaimListResponseV1.md)
- [SchedulingShiftClaimListResponseV1Meta](docs/SchedulingShiftClaimListResponseV1Meta.md)
- [SchedulingShiftListResponseV1](docs/SchedulingShiftListResponseV1.md)
- [SchedulingShiftListResponseV1Meta](docs/SchedulingShiftListResponseV1Meta.md)
- [SchedulingTimezoneListResponseV1](docs/SchedulingTimezoneListResponseV1.md)
- [SchedulingTimezoneListResponseV1Links](docs/SchedulingTimezoneListResponseV1Links.md)
- [SchedulingTimezoneListResponseV1LinksNext](docs/SchedulingTimezoneListResponseV1LinksNext.md)
- [SchedulingTimezoneListResponseV1LinksPrev](docs/SchedulingTimezoneListResponseV1LinksPrev.md)
- [SchedulingTimezoneListResponseV1Meta](docs/SchedulingTimezoneListResponseV1Meta.md)
- [SchedulingTimezoneV1](docs/SchedulingTimezoneV1.md)
- [SchedulingUpdateScheduleRequestV1](docs/SchedulingUpdateScheduleRequestV1.md)
- [SchedulingUpdateSchedulingShiftRequestV1](docs/SchedulingUpdateSchedulingShiftRequestV1.md)
- [SendCompensationPlanningCycleRecommendationsRequest](docs/SendCompensationPlanningCycleRecommendationsRequest.md)
- [SendEmployeeVerificationLifecycleEmailByUserRequest](docs/SendEmployeeVerificationLifecycleEmailByUserRequest.md)
- [SendRecommendationsResponse](docs/SendRecommendationsResponse.md)
- [SetBreakPolicyEmployeesRequest](docs/SetBreakPolicyEmployeesRequest.md)
- [SetTotalRewardsCustomDisclaimerRequest](docs/SetTotalRewardsCustomDisclaimerRequest.md)
- [SetTotalRewardsOnboardingStepRequest](docs/SetTotalRewardsOnboardingStepRequest.md)
- [ShareOptionsResponse](docs/ShareOptionsResponse.md)
- [ShiftDifferentialCreateTimeTrackingShiftDifferentialV1](docs/ShiftDifferentialCreateTimeTrackingShiftDifferentialV1.md)
- [ShiftDifferentialCreateTimeTrackingShiftDifferentialV1TimesInner](docs/ShiftDifferentialCreateTimeTrackingShiftDifferentialV1TimesInner.md)
- [ShiftDifferentialPaginatedResponseDataV1](docs/ShiftDifferentialPaginatedResponseDataV1.md)
- [ShiftDifferentialPaginatedResponseDataV1Meta](docs/ShiftDifferentialPaginatedResponseDataV1Meta.md)
- [ShiftDifferentialPaginatedTimeTrackingShiftDifferentialsResponseV1](docs/ShiftDifferentialPaginatedTimeTrackingShiftDifferentialsResponseV1.md)
- [ShiftDifferentialTimeTrackingShiftDifferentialTimeV1](docs/ShiftDifferentialTimeTrackingShiftDifferentialTimeV1.md)
- [ShiftDifferentialTimeTrackingShiftDifferentialV1](docs/ShiftDifferentialTimeTrackingShiftDifferentialV1.md)
- [ShiftDifferentialUpdateTimeTrackingShiftDifferentialV1](docs/ShiftDifferentialUpdateTimeTrackingShiftDifferentialV1.md)
- [StandardApiErrorResponse](docs/StandardApiErrorResponse.md)
- [StateProvinceResponseSchema](docs/StateProvinceResponseSchema.md)
- [StateProvinceSchema](docs/StateProvinceSchema.md)
- [TableRowDeleteResponse](docs/TableRowDeleteResponse.md)
- [TableRowUpdate](docs/TableRowUpdate.md)
- [TabularField](docs/TabularField.md)
- [TabularFieldFieldsInner](docs/TabularFieldFieldsInner.md)
- [TaskCreateSchema](docs/TaskCreateSchema.md)
- [TimeOffBalanceEntry](docs/TimeOffBalanceEntry.md)
- [TimeOffCategoryNameConflictV1](docs/TimeOffCategoryNameConflictV1.md)
- [TimeOffCategoryV1](docs/TimeOffCategoryV1.md)
- [TimeOffConflictingCategoryV1](docs/TimeOffConflictingCategoryV1.md)
- [TimeOffCreateApprovalV1](docs/TimeOffCreateApprovalV1.md)
- [TimeOffCreateCategoryV1](docs/TimeOffCreateCategoryV1.md)
- [TimeOffCreateDenialV1](docs/TimeOffCreateDenialV1.md)
- [TimeOffCreatePolicyMilestoneV1](docs/TimeOffCreatePolicyMilestoneV1.md)
- [TimeOffCreatePolicyV1](docs/TimeOffCreatePolicyV1.md)
- [TimeOffCreatePolicyVersionV1](docs/TimeOffCreatePolicyVersionV1.md)
- [TimeOffCreateRequestCommentV1](docs/TimeOffCreateRequestCommentV1.md)
- [TimeOffCreateRequestV1](docs/TimeOffCreateRequestV1.md)
- [TimeOffHistory](docs/TimeOffHistory.md)
- [TimeOffPolicy](docs/TimeOffPolicy.md)
- [TimeOffPolicyListResponseV1](docs/TimeOffPolicyListResponseV1.md)
- [TimeOffPolicyMilestoneV1](docs/TimeOffPolicyMilestoneV1.md)
- [TimeOffPolicyV1](docs/TimeOffPolicyV1.md)
- [TimeOffPolicyVersionListResponseV1](docs/TimeOffPolicyVersionListResponseV1.md)
- [TimeOffPolicyVersionV1](docs/TimeOffPolicyVersionV1.md)
- [TimeOffRequest](docs/TimeOffRequest.md)
- [TimeOffRequest1](docs/TimeOffRequest1.md)
- [TimeOffRequest1Actions](docs/TimeOffRequest1Actions.md)
- [TimeOffRequest1Amount](docs/TimeOffRequest1Amount.md)
- [TimeOffRequest1Notes](docs/TimeOffRequest1Notes.md)
- [TimeOffRequest1Status](docs/TimeOffRequest1Status.md)
- [TimeOffRequest1Type](docs/TimeOffRequest1Type.md)
- [TimeOffRequestCommentListResponseV1](docs/TimeOffRequestCommentListResponseV1.md)
- [TimeOffRequestCommentV1](docs/TimeOffRequestCommentV1.md)
- [TimeOffRequestDailyAmountV1](docs/TimeOffRequestDailyAmountV1.md)
- [TimeOffRequestDatesInner](docs/TimeOffRequestDatesInner.md)
- [TimeOffRequestListResponseV1](docs/TimeOffRequestListResponseV1.md)
- [TimeOffRequestListResponseV1Links](docs/TimeOffRequestListResponseV1Links.md)
- [TimeOffRequestNotesInner](docs/TimeOffRequestNotesInner.md)
- [TimeOffRequestV1](docs/TimeOffRequestV1.md)
- [TimeOffTypesAndDefaultHours](docs/TimeOffTypesAndDefaultHours.md)
- [TimeOffTypesAndDefaultHoursDefaultHoursInner](docs/TimeOffTypesAndDefaultHoursDefaultHoursInner.md)
- [TimeOffTypesAndDefaultHoursTimeOffTypesInner](docs/TimeOffTypesAndDefaultHoursTimeOffTypesInner.md)
- [TimeOffUpdateCategoryV1](docs/TimeOffUpdateCategoryV1.md)
- [TimeOffUpdatePolicyV1](docs/TimeOffUpdatePolicyV1.md)
- [TimeOffUpdateRequestV1](docs/TimeOffUpdateRequestV1.md)
- [TimeTrackingBreakPolicyEmployeeCollectionV1Inner](docs/TimeTrackingBreakPolicyEmployeeCollectionV1Inner.md)
- [TimeTrackingBreakPolicySuggestionsResponseV1](docs/TimeTrackingBreakPolicySuggestionsResponseV1.md)
- [TimeTrackingBreakPolicySuggestionsResponseV1SuggestedPoliciesInner](docs/TimeTrackingBreakPolicySuggestionsResponseV1SuggestedPoliciesInner.md)
- [TimeTrackingBreakPolicySuggestionsResponseV1SuggestedPoliciesInnerBreaksInner](docs/TimeTrackingBreakPolicySuggestionsResponseV1SuggestedPoliciesInnerBreaksInner.md)
- [TimeTrackingBulkResponseSchema](docs/TimeTrackingBulkResponseSchema.md)
- [TimeTrackingBulkResponseSchemaResponse](docs/TimeTrackingBulkResponseSchemaResponse.md)
- [TimeTrackingBulkUpsertEmployeeTimeTrackingDataAcceptedV1](docs/TimeTrackingBulkUpsertEmployeeTimeTrackingDataAcceptedV1.md)
- [TimeTrackingBulkUpsertEmployeeTimeTrackingDataRecordV1](docs/TimeTrackingBulkUpsertEmployeeTimeTrackingDataRecordV1.md)
- [TimeTrackingClockEntryLocationV1](docs/TimeTrackingClockEntryLocationV1.md)
- [TimeTrackingClockEntryPaginatedResponseDataV1](docs/TimeTrackingClockEntryPaginatedResponseDataV1.md)
- [TimeTrackingClockEntryPaginatedResponseDataV1Meta](docs/TimeTrackingClockEntryPaginatedResponseDataV1Meta.md)
- [TimeTrackingClockEntryV1](docs/TimeTrackingClockEntryV1.md)
- [TimeTrackingConfigurationPaginatedResponseDataV1](docs/TimeTrackingConfigurationPaginatedResponseDataV1.md)
- [TimeTrackingConfigurationPaginatedResponseDataV1Links](docs/TimeTrackingConfigurationPaginatedResponseDataV1Links.md)
- [TimeTrackingConfigurationPaginatedResponseDataV1LinksNext](docs/TimeTrackingConfigurationPaginatedResponseDataV1LinksNext.md)
- [TimeTrackingConfigurationPaginatedResponseDataV1LinksPrev](docs/TimeTrackingConfigurationPaginatedResponseDataV1LinksPrev.md)
- [TimeTrackingConfigurationPaginatedResponseDataV1Meta](docs/TimeTrackingConfigurationPaginatedResponseDataV1Meta.md)
- [TimeTrackingCreateClockInV1](docs/TimeTrackingCreateClockInV1.md)
- [TimeTrackingCreateClockInV1ClockInLocation](docs/TimeTrackingCreateClockInV1ClockInLocation.md)
- [TimeTrackingCreateClockOutV1](docs/TimeTrackingCreateClockOutV1.md)
- [TimeTrackingCreateClockOutV1ClockOutLocation](docs/TimeTrackingCreateClockOutV1ClockOutLocation.md)
- [TimeTrackingCreateOrUpdateTimeTrackingBreakWithoutPolicyV1](docs/TimeTrackingCreateOrUpdateTimeTrackingBreakWithoutPolicyV1.md)
- [TimeTrackingCreateTimeTrackingBreakPolicyV1](docs/TimeTrackingCreateTimeTrackingBreakPolicyV1.md)
- [TimeTrackingCreateTimeTrackingBreakV1](docs/TimeTrackingCreateTimeTrackingBreakV1.md)
- [TimeTrackingCreateTimeTrackingConfigurationV1](docs/TimeTrackingCreateTimeTrackingConfigurationV1.md)
- [TimeTrackingDeleteResponseSchema](docs/TimeTrackingDeleteResponseSchema.md)
- [TimeTrackingEmployeeEnrollmentPaginatedResponseDataV1](docs/TimeTrackingEmployeeEnrollmentPaginatedResponseDataV1.md)
- [TimeTrackingEmployeeTimeTrackingDataV1](docs/TimeTrackingEmployeeTimeTrackingDataV1.md)
- [TimeTrackingExecuteImportUnprocessableResponseV1](docs/TimeTrackingExecuteImportUnprocessableResponseV1.md)
- [TimeTrackingHourEntryPaginatedResponseDataV1](docs/TimeTrackingHourEntryPaginatedResponseDataV1.md)
- [TimeTrackingHourEntryV1](docs/TimeTrackingHourEntryV1.md)
- [TimeTrackingIdResponseSchema](docs/TimeTrackingIdResponseSchema.md)
- [TimeTrackingOffsetPaginatedResponseDataV1](docs/TimeTrackingOffsetPaginatedResponseDataV1.md)
- [TimeTrackingOffsetPaginatedResponseDataV1Links](docs/TimeTrackingOffsetPaginatedResponseDataV1Links.md)
- [TimeTrackingOffsetPaginatedResponseDataV1LinksNext](docs/TimeTrackingOffsetPaginatedResponseDataV1LinksNext.md)
- [TimeTrackingOffsetPaginatedResponseDataV1LinksPrev](docs/TimeTrackingOffsetPaginatedResponseDataV1LinksPrev.md)
- [TimeTrackingOffsetPaginatedResponseDataV1Meta](docs/TimeTrackingOffsetPaginatedResponseDataV1Meta.md)
- [TimeTrackingPagePaginatedResponseDataV1](docs/TimeTrackingPagePaginatedResponseDataV1.md)
- [TimeTrackingPaginatedBreakAssessmentsResponseV1](docs/TimeTrackingPaginatedBreakAssessmentsResponseV1.md)
- [TimeTrackingPaginatedBreakPoliciesResponseV1](docs/TimeTrackingPaginatedBreakPoliciesResponseV1.md)
- [TimeTrackingPaginatedBreakPolicyEmployeesResponseV1](docs/TimeTrackingPaginatedBreakPolicyEmployeesResponseV1.md)
- [TimeTrackingPaginatedBreaksResponseV1](docs/TimeTrackingPaginatedBreaksResponseV1.md)
- [TimeTrackingPaginatedClockEntriesResponseV1](docs/TimeTrackingPaginatedClockEntriesResponseV1.md)
- [TimeTrackingPaginatedEmployeeTimeTrackingDataResponseV1](docs/TimeTrackingPaginatedEmployeeTimeTrackingDataResponseV1.md)
- [TimeTrackingPaginatedHourEntriesResponseV1](docs/TimeTrackingPaginatedHourEntriesResponseV1.md)
- [TimeTrackingPaginatedImportRowsResponseV1](docs/TimeTrackingPaginatedImportRowsResponseV1.md)
- [TimeTrackingPaginatedImportsResponseV1](docs/TimeTrackingPaginatedImportsResponseV1.md)
- [TimeTrackingPaginatedImportsResponseV1Links](docs/TimeTrackingPaginatedImportsResponseV1Links.md)
- [TimeTrackingPaginatedImportsResponseV1LinksNext](docs/TimeTrackingPaginatedImportsResponseV1LinksNext.md)
- [TimeTrackingPaginatedImportsResponseV1LinksPrev](docs/TimeTrackingPaginatedImportsResponseV1LinksPrev.md)
- [TimeTrackingPaginatedImportsResponseV1Meta](docs/TimeTrackingPaginatedImportsResponseV1Meta.md)
- [TimeTrackingPaginatedTimeTrackingConfigurationsResponseV1](docs/TimeTrackingPaginatedTimeTrackingConfigurationsResponseV1.md)
- [TimeTrackingPaginatedTimeTrackingKiosksResponseV1](docs/TimeTrackingPaginatedTimeTrackingKiosksResponseV1.md)
- [TimeTrackingPaginatedTimeTrackingTimeClocksResponseV1](docs/TimeTrackingPaginatedTimeTrackingTimeClocksResponseV1.md)
- [TimeTrackingPaginatedTimesheetsResponseV1](docs/TimeTrackingPaginatedTimesheetsResponseV1.md)
- [TimeTrackingPaginatedTimesheetsResponseV1Meta](docs/TimeTrackingPaginatedTimesheetsResponseV1Meta.md)
- [TimeTrackingProjectWithTasksAndEmployeeIds](docs/TimeTrackingProjectWithTasksAndEmployeeIds.md)
- [TimeTrackingRecord](docs/TimeTrackingRecord.md)
- [TimeTrackingRecordSchema](docs/TimeTrackingRecordSchema.md)
- [TimeTrackingRecordSchemaProject](docs/TimeTrackingRecordSchemaProject.md)
- [TimeTrackingRecordSchemaProjectTask](docs/TimeTrackingRecordSchemaProjectTask.md)
- [TimeTrackingRecordSchemaShiftDifferential](docs/TimeTrackingRecordSchemaShiftDifferential.md)
- [TimeTrackingSyncTimeTrackingBreakPolicyV1](docs/TimeTrackingSyncTimeTrackingBreakPolicyV1.md)
- [TimeTrackingTask](docs/TimeTrackingTask.md)
- [TimeTrackingTimeTrackingBreakAssessmentV1](docs/TimeTrackingTimeTrackingBreakAssessmentV1.md)
- [TimeTrackingTimeTrackingBreakAssessmentViolationV1](docs/TimeTrackingTimeTrackingBreakAssessmentViolationV1.md)
- [TimeTrackingTimeTrackingBreakAvailabilityV1](docs/TimeTrackingTimeTrackingBreakAvailabilityV1.md)
- [TimeTrackingTimeTrackingBreakPolicyV1](docs/TimeTrackingTimeTrackingBreakPolicyV1.md)
- [TimeTrackingTimeTrackingBreakPolicyWithRelationsV1](docs/TimeTrackingTimeTrackingBreakPolicyWithRelationsV1.md)
- [TimeTrackingTimeTrackingBreakV1](docs/TimeTrackingTimeTrackingBreakV1.md)
- [TimeTrackingTimeTrackingConfigurationV1](docs/TimeTrackingTimeTrackingConfigurationV1.md)
- [TimeTrackingTimeTrackingHourEntryV1](docs/TimeTrackingTimeTrackingHourEntryV1.md)
- [TimeTrackingTimeTrackingImportRowV1](docs/TimeTrackingTimeTrackingImportRowV1.md)
- [TimeTrackingTimeTrackingImportRowV1CorrectionsValue](docs/TimeTrackingTimeTrackingImportRowV1CorrectionsValue.md)
- [TimeTrackingTimeTrackingImportV1](docs/TimeTrackingTimeTrackingImportV1.md)
- [TimeTrackingTimeTrackingKioskV1](docs/TimeTrackingTimeTrackingKioskV1.md)
- [TimeTrackingTimeTrackingTimeClockV1](docs/TimeTrackingTimeTrackingTimeClockV1.md)
- [TimeTrackingTimesheetV1](docs/TimeTrackingTimesheetV1.md)
- [TimeTrackingUpdateClockEntryV1](docs/TimeTrackingUpdateClockEntryV1.md)
- [TimeTrackingUpdateClockEntryV1ClockInLocation](docs/TimeTrackingUpdateClockEntryV1ClockInLocation.md)
- [TimeTrackingUpdateClockEntryV1ClockOutLocation](docs/TimeTrackingUpdateClockEntryV1ClockOutLocation.md)
- [TimeTrackingUpdateEmployeeTimeTrackingDataV1](docs/TimeTrackingUpdateEmployeeTimeTrackingDataV1.md)
- [TimeTrackingUpdateTimeTrackingBreakPolicyV1](docs/TimeTrackingUpdateTimeTrackingBreakPolicyV1.md)
- [TimeTrackingUpdateTimeTrackingBreakV1](docs/TimeTrackingUpdateTimeTrackingBreakV1.md)
- [TimeTrackingUpdateTimeTrackingConfigurationV1](docs/TimeTrackingUpdateTimeTrackingConfigurationV1.md)
- [TimeTrackingUpdateTimeTrackingImportRowV1](docs/TimeTrackingUpdateTimeTrackingImportRowV1.md)
- [TimeTrackingUpdateTimeTrackingKioskV1](docs/TimeTrackingUpdateTimeTrackingKioskV1.md)
- [TimeTrackingUpdateTimeTrackingTimeClockV1](docs/TimeTrackingUpdateTimeTrackingTimeClockV1.md)
- [TimesheetEntryInfoApiTransformer](docs/TimesheetEntryInfoApiTransformer.md)
- [TimesheetEntryInfoApiTransformerBreakInfo](docs/TimesheetEntryInfoApiTransformerBreakInfo.md)
- [TimesheetTimesheetDailyEntryV1](docs/TimesheetTimesheetDailyEntryV1.md)
- [TimesheetTimesheetDailySummaryV1](docs/TimesheetTimesheetDailySummaryV1.md)
- [TimezoneListResponse](docs/TimezoneListResponse.md)
- [TimezoneResource](docs/TimezoneResource.md)
- [TotalRewardsBenefitDetailsValues](docs/TotalRewardsBenefitDetailsValues.md)
- [TotalRewardsBenefitSectionValues](docs/TotalRewardsBenefitSectionValues.md)
- [TotalRewardsCalendarSectionValues](docs/TotalRewardsCalendarSectionValues.md)
- [TotalRewardsCompSummaryValues](docs/TotalRewardsCompSummaryValues.md)
- [TotalRewardsCustomDisclaimerInfo](docs/TotalRewardsCustomDisclaimerInfo.md)
- [TotalRewardsEmployeeStatement](docs/TotalRewardsEmployeeStatement.md)
- [TotalRewardsEquityDetailsValues](docs/TotalRewardsEquityDetailsValues.md)
- [TotalRewardsEquityEstimatedValuationValues](docs/TotalRewardsEquityEstimatedValuationValues.md)
- [TotalRewardsEquityGrowthChartItem](docs/TotalRewardsEquityGrowthChartItem.md)
- [TotalRewardsEquityGrowthEstimation](docs/TotalRewardsEquityGrowthEstimation.md)
- [TotalRewardsEquitySectionValues](docs/TotalRewardsEquitySectionValues.md)
- [TotalRewardsExtraPayDetailsValues](docs/TotalRewardsExtraPayDetailsValues.md)
- [TotalRewardsExtraPaySectionValues](docs/TotalRewardsExtraPaySectionValues.md)
- [TotalRewardsHolidayValue](docs/TotalRewardsHolidayValue.md)
- [TotalRewardsOnboardingStep](docs/TotalRewardsOnboardingStep.md)
- [TotalRewardsOverviewSectionValues](docs/TotalRewardsOverviewSectionValues.md)
- [TotalRewardsTimeOffPolicyValue](docs/TotalRewardsTimeOffPolicyValue.md)
- [TotalRewardsTimelineItem](docs/TotalRewardsTimelineItem.md)
- [TotalRewardsTimelineItemLabel](docs/TotalRewardsTimelineItemLabel.md)
- [TotalRewardsTimelineSectionValues](docs/TotalRewardsTimelineSectionValues.md)
- [TrainingCategory](docs/TrainingCategory.md)
- [TrainingRecord](docs/TrainingRecord.md)
- [TrainingRecordMap](docs/TrainingRecordMap.md)
- [TrainingRecordType](docs/TrainingRecordType.md)
- [TrainingType](docs/TrainingType.md)
- [TrainingTypeCategory](docs/TrainingTypeCategory.md)
- [TransformedApiEmployeeGoalDetails](docs/TransformedApiEmployeeGoalDetails.md)
- [TransformedApiEmployeeGoalDetailsGoal](docs/TransformedApiEmployeeGoalDetailsGoal.md)
- [TransformedApiEmployeeGoalDetailsGoalActions](docs/TransformedApiEmployeeGoalDetailsGoalActions.md)
- [TransformedApiGoal](docs/TransformedApiGoal.md)
- [TransformedApiGoalActions](docs/TransformedApiGoalActions.md)
- [TransformedApiGoalMilestonesInner](docs/TransformedApiGoalMilestonesInner.md)
- [UnarchiveCustomFieldsRequest](docs/UnarchiveCustomFieldsRequest.md)
- [UnarchiveCustomFieldsResponse](docs/UnarchiveCustomFieldsResponse.md)
- [UnassignCompensationPlanningCycleEmployeesRequest](docs/UnassignCompensationPlanningCycleEmployeesRequest.md)
- [UnassignEmployeesFromBreakPolicyRequest](docs/UnassignEmployeesFromBreakPolicyRequest.md)
- [UpdateApplicantStatusRequest](docs/UpdateApplicantStatusRequest.md)
- [UpdateApplicantStatusResponse](docs/UpdateApplicantStatusResponse.md)
- [UpdateCompanyIndustryCodes400Response](docs/UpdateCompanyIndustryCodes400Response.md)
- [UpdateCompanyIndustryCodes403Response](docs/UpdateCompanyIndustryCodes403Response.md)
- [UpdateCompanyIndustryCodes404Response](docs/UpdateCompanyIndustryCodes404Response.md)
- [UpdateCompanyIndustryCodes500Response](docs/UpdateCompanyIndustryCodes500Response.md)
- [UpdateCompanyIndustryCodesResponse](docs/UpdateCompanyIndustryCodesResponse.md)
- [UpdateCompanyNameBadRequestResponse](docs/UpdateCompanyNameBadRequestResponse.md)
- [UpdateCompanyNameBadRequestResponseError](docs/UpdateCompanyNameBadRequestResponseError.md)
- [UpdateCompanyNameForbiddenResponse](docs/UpdateCompanyNameForbiddenResponse.md)
- [UpdateCompanyNameInternalErrorResponse](docs/UpdateCompanyNameInternalErrorResponse.md)
- [UpdateCompanyNameSuccessResponse](docs/UpdateCompanyNameSuccessResponse.md)
- [UpdateCompensationBenchmarkRequest](docs/UpdateCompensationBenchmarkRequest.md)
- [UpdateCompensationBenchmarkSourceItem](docs/UpdateCompensationBenchmarkSourceItem.md)
- [UpdateCompensationBenchmarkSourcesRequest](docs/UpdateCompensationBenchmarkSourcesRequest.md)
- [UpdateCompensationBenchmarkSourcesResponse](docs/UpdateCompensationBenchmarkSourcesResponse.md)
- [UpdateCompensationPlanningCycleApprovalFlowRequest](docs/UpdateCompensationPlanningCycleApprovalFlowRequest.md)
- [UpdateCompensationPlanningCycleBudgetBreakdownRequestInner](docs/UpdateCompensationPlanningCycleBudgetBreakdownRequestInner.md)
- [UpdateCompensationPlanningCycleBudgetBreakdownRequestInnerBudgetAllocations](docs/UpdateCompensationPlanningCycleBudgetBreakdownRequestInnerBudgetAllocations.md)
- [UpdateCompensationPlanningCycleBudgetGuidelinesRequest](docs/UpdateCompensationPlanningCycleBudgetGuidelinesRequest.md)
- [UpdateCompensationPlanningCycleChangeCommTemplateRequest](docs/UpdateCompensationPlanningCycleChangeCommTemplateRequest.md)
- [UpdateCompensationPlanningCycleRecommendationsRequest](docs/UpdateCompensationPlanningCycleRecommendationsRequest.md)
- [UpdateCompensationPlanningCycleRecommendationsRequestRecSalaryIncrease](docs/UpdateCompensationPlanningCycleRecommendationsRequestRecSalaryIncrease.md)
- [UpdateEmployeeGoalV11](docs/UpdateEmployeeGoalV11.md)
- [UpdateEmployeeGoalV11MilestonesInner](docs/UpdateEmployeeGoalV11MilestonesInner.md)
- [UpdateEmployeeTrainingRecordRequest](docs/UpdateEmployeeTrainingRecordRequest.md)
- [UpdateEmployeeVerificationIntegrationRequest](docs/UpdateEmployeeVerificationIntegrationRequest.md)
- [UpdateEmployeeVerificationRequest](docs/UpdateEmployeeVerificationRequest.md)
- [UpdateGoalCommentRequest](docs/UpdateGoalCommentRequest.md)
- [UpdateGoalMilestoneProgressRequest](docs/UpdateGoalMilestoneProgressRequest.md)
- [UpdateGoalProgressRequest](docs/UpdateGoalProgressRequest.md)
- [UpdateGoalSharingRequest](docs/UpdateGoalSharingRequest.md)
- [UpdateGoalV1](docs/UpdateGoalV1.md)
- [UpdateLocationRequest](docs/UpdateLocationRequest.md)
- [UpdatePayBandsRequest](docs/UpdatePayBandsRequest.md)
- [UpdateTrainingCategoryRequest](docs/UpdateTrainingCategoryRequest.md)
- [UpdateTrainingTypeRequest](docs/UpdateTrainingTypeRequest.md)
- [UpdateTrainingTypeRequestCategory](docs/UpdateTrainingTypeRequestCategory.md)
- [UpdateWebhookBadRequestResponse](docs/UpdateWebhookBadRequestResponse.md)
- [UpdatedCompensationBenchmark](docs/UpdatedCompensationBenchmark.md)
- [UpdatedCompensationBenchmarkSavedBenchmark](docs/UpdatedCompensationBenchmarkSavedBenchmark.md)
- [UploadEmployeePhotoRequest1](docs/UploadEmployeePhotoRequest1.md)
- [UserPermissionData](docs/UserPermissionData.md)
- [WebHookPostFieldDataObject](docs/WebHookPostFieldDataObject.md)
- [WebHookPostFieldPageDataObject](docs/WebHookPostFieldPageDataObject.md)
- [WebHookPostFieldResponseObject](docs/WebHookPostFieldResponseObject.md)
- [WebHookPostFieldTableDataObject](docs/WebHookPostFieldTableDataObject.md)
- [WebHookResponse](docs/WebHookResponse.md)
- [Webhook](docs/Webhook.md)
- [WebhookBadRequest](docs/WebhookBadRequest.md)
- [WebhookBadRequestErrorsInner](docs/WebhookBadRequestErrorsInner.md)
- [WebhookError](docs/WebhookError.md)
- [WebhookErrorErrors](docs/WebhookErrorErrors.md)
- [WebhookEventType](docs/WebhookEventType.md)
- [WebhookLogEntry](docs/WebhookLogEntry.md)
- [WebhookLogListResponse](docs/WebhookLogListResponse.md)
- [WebhookLogRateLimitResponse](docs/WebhookLogRateLimitResponse.md)
- [WebhookLogRateLimitResponseError](docs/WebhookLogRateLimitResponseError.md)
- [WebhookSubErrorProperty](docs/WebhookSubErrorProperty.md)
- [WebhookSubErrorPropertyMonitorFieldsInner](docs/WebhookSubErrorPropertyMonitorFieldsInner.md)
- [WebhookSubErrorPropertyMonitorFieldsInnerId](docs/WebhookSubErrorPropertyMonitorFieldsInnerId.md)
- [WebhookSubErrorPropertyUnknownFieldsInner](docs/WebhookSubErrorPropertyUnknownFieldsInner.md)
- [WebhookSubErrorPropertyUnknownFieldsInnerId](docs/WebhookSubErrorPropertyUnknownFieldsInnerId.md)
- [WebhooksList](docs/WebhooksList.md)
- [WebhooksListWebhooksInner](docs/WebhooksListWebhooksInner.md)
- [WhosOutEntry](docs/WhosOutEntry.md)
- [WhosOutListResponseV1](docs/WhosOutListResponseV1.md)
- [WhosOutListResponseV1Links](docs/WhosOutListResponseV1Links.md)
- [WhosOutListResponseV1LinksNext](docs/WhosOutListResponseV1LinksNext.md)
- [WhosOutListResponseV1LinksPrev](docs/WhosOutListResponseV1LinksPrev.md)
- [WhosOutPersonV1](docs/WhosOutPersonV1.md)
- [WhosOutV1](docs/WhosOutV1.md)
- [WorksheetApprovalFlowDataObject](docs/WorksheetApprovalFlowDataObject.md)
- [WorksheetDetailsDataObject](docs/WorksheetDetailsDataObject.md)
- [WorksheetEmployeeDataObject](docs/WorksheetEmployeeDataObject.md)
- [XmlEmployeeFiles](docs/XmlEmployeeFiles.md)
- [XmlEmployeeFilesCategoryInner](docs/XmlEmployeeFilesCategoryInner.md)
- [XmlEmployeeFilesCategoryInnerFileInner](docs/XmlEmployeeFilesCategoryInnerFileInner.md)


## Exceptions

- [Exceptions](docs/Exceptions/Exceptions.md) - Information about exceptions, potential causes, and debugging tips

## Troubleshooting

### Common Errors

#### Authentication Errors (401)

**Symptom:** `AuthenticationFailedException` on every request.

**Solutions:**
- **API key:** Verify your key is correct and not disabled. The SDK sends it as HTTP Basic auth with `"x"` as the password — this is handled automatically.
- **OAuth:** Check that your access token hasn't expired. Use `with_oauth_refresh()` for automatic token renewal.
- **Company subdomain:** Ensure `for_company()` matches your BambooHR subdomain exactly (e.g., if your URL is `acme.bamboohr.com`, use `"acme"`).

#### Permission Errors (403)

**Symptom:** `PermissionDeniedException` for specific endpoints.

**Solutions:**
- Verify the API key or OAuth token has access to the requested resource.
- Contact your BambooHR administrator to review API access permissions.
- Check if IP restrictions are in place for API access.

#### Rate Limiting (429)

**Symptom:** `RateLimitExceededException` during batch operations.

**Solutions:**
- The SDK automatically retries on 429 responses with exponential backoff. Increase retries:
  ```python
  client = BambooHRClient().with_retries(5).for_company("acme").build()
  ```
- Add delays between batch requests: `time.sleep(0.1)` between calls.
- Check the `Retry-After` response header for server guidance.

### Network Troubleshooting

#### Connection Timeouts

**Symptom:** Requests hang or fail with timeout errors.

**Solutions:**
- Configure a timeout:
  ```python
  client = BambooHRClient().with_timeout(30.0).for_company("acme").build()
  ```
- Check your network connection and firewall settings.
- Verify that `*.bamboohr.com` is accessible from your network.

#### SSL/TLS Errors

**Symptom:** SSL certificate verification failures.

**Solutions:**
- Ensure your Python installation has up-to-date CA certificates: `pip install --upgrade certifi`
- If behind a corporate proxy, your IT team may need to add the proxy's CA certificate to your trust store.
- **Do not** disable SSL verification in production.

#### Proxy Configuration

If you're behind a corporate proxy, configure it via environment variables:

```bash
export HTTPS_PROXY=https://proxy.example.com:8080
```

### Enabling Debug Logging

Enable detailed request/response logging to diagnose issues:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
logging.getLogger("bamboohr_sdk").setLevel(logging.DEBUG)
```

This will log request URLs, response status codes, retry attempts, and token refresh events. Sensitive data (API keys, tokens, Authorization headers) is automatically redacted.

### Getting Help

When reporting issues, include:
- The **request ID** from the exception (`e.request_id`) — this helps BambooHR support trace the request.
- The **HTTP status code** and error message.
- The **SDK version** (`pip show bamboohr-sdk`).
- Debug log output (sensitive data is auto-redacted).

## Project Structure

```
bhr-api-python/
├── bamboohr_sdk/               # Main package
│   ├── api/                    # Auto-generated API classes
│   ├── models/                 # Auto-generated data models
│   ├── client/                 # Custom API client & auth
│   │   ├── auth/               # TokenManager, RefreshProvider
│   │   ├── middleware/         # OAuth2, RequestId middleware
│   │   └── logger/             # SecureLogger
│   ├── api_helper.py           # Retry logic & logging utilities
│   └── api_error_helper.py     # Error catalog & exception factory
├── test/                       # Auto-generated API test stubs
├── tests/                      # Custom hand-written tests
├── docs/                       # Auto-generated API documentation
├── templates-python/           # Custom openapi-generator templates
├── scripts/                    # Post-generation scripts
├── examples/                   # Usage examples
└── pyproject.toml              # Project configuration
```

## Development Setup

```bash
# Clone the repository
git clone https://github.com/BambooHR/bhr-api-python.git
cd bhr-api-python

# Create a virtual environment
python -m venv .venv
source .venv/bin/activate

# Install with dev dependencies
pip install -e ".[dev]"
```

### Linting & Formatting

```bash
# Check linting
ruff check bamboohr_sdk/ tests/

# Auto-fix linting issues
ruff check --fix bamboohr_sdk/ tests/

# Format code
ruff format bamboohr_sdk/ tests/
```

### Type Checking

```bash
mypy bamboohr_sdk/
```

### Testing

```bash
pytest
```

### Protecting Implemented Tests

The `test/` directory contains auto-generated API test stubs created by `make generate`.
These stubs are overwritten on each regeneration. Once you implement real test logic in a
test file, add it to `.openapi-generator-ignore` to prevent it from being overwritten:

```
# .openapi-generator-ignore
test/test_employees_api.py
test/test_time_tracking_api.py
```

This ensures your implemented tests survive regeneration while new API test stubs are still
generated for any newly added APIs.

## Generating the SDK

This requires access to the internal BambooHR OpenAPI spec. The path to the spec file is
specified by the `OPENAPI_SPEC_PATH` environment variable.

```bash
make generate
```

### Manual changes to the auto-generated code

If you need to make manual changes to the auto-generated code, update the corresponding template in the `templates-python` directory and run `make generate` to regenerate the SDK. We have customized several templates to add SDK-specific features.

The following templates in `templates-python/` have been modified from the OpenAPI Generator defaults:

| Template | Modifications | Rationale |
|----------|--------------|-----------|
| `api.mustache` | Custom retry logic, secure logging, request ID extraction, void endpoint handling | Production-ready API calls with automatic retries and debugging support |
| `api_client.mustache` | HTTPS enforcement, custom User-Agent header, middleware pipeline | Security (HTTPS-only) and observability (request tracing) |
| `configuration.mustache` | HTTPS URL enforcement, retry configuration, custom defaults | Prevent accidental plaintext HTTP, sane retry defaults |
| `exceptions.mustache` | Status-specific exception hierarchy, `potential_causes()`/`debugging_tips()` methods, request ID support | Developer-friendly error handling with built-in troubleshooting |
| `README.mustache` | Complete custom README with troubleshooting and manual change tracking | Developer experience and onboarding |
| `api_test.mustache` | Test stub customizations | Consistent test structure |

Nearly all files under `bamboohr_sdk/api/`, `bamboohr_sdk/models/`, `test/`, and `docs/` are generated by the `make generate` command, with the following exceptions protected via `.openapi-generator-ignore`:

| File/Directory | Purpose | Why it's protected |
|---------------|---------|-------------------|
| `bamboohr_sdk/client/` | Fluent API client, auth builder, token manager, OAuth2 middleware, secure logger | Core SDK experience — all auth, retry, and logging logic lives here |
| `bamboohr_sdk/api_helper.py` | Retry logic with exponential backoff, secure request/response logging | Heavily customized from generator default — handles retry strategy and log redaction |
| `bamboohr_sdk/api_error_helper.py` | Error catalog mapping HTTP status codes to exception classes with causes/tips | Hand-written error metadata — regenerate exception classes via `scripts/generate_exceptions.py` |
| `bamboohr_sdk/api/manual_api.py` | Hand-written API class for endpoints not covered by the OpenAPI spec | Supplements auto-generated APIs |
| `tests/` | Hand-written unit and integration tests | Protected separately from auto-generated `test/` stubs |
| `examples/` | Usage examples and getting started code | Documentation — not generated |

Custom descriptions for some API docs are added in the `scripts/post_generate.py` script, which is run as part of the `make generate` command.

*Note: regeneration will not force an overwrite of tests in the `test/` directory, unless tests are deleted first.*

### Generating Error Documentation

The error documentation is automatically generated from the error messages defined in `api_error_helper.py`. To update the documentation when error messages are added or modified, run:

```bash
make generate-error-docs
```

Note that this script will also run as part of the `make generate` command.

This will:

1. Regenerate exception classes in `bamboohr_sdk/exceptions.py`
2. Regenerate the `docs/Exceptions/Exceptions.md` file with the latest error information
3. Generate exception documentation in `docs/Exceptions/Classes/`

## Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines, and the [Releasing](CONTRIBUTING.md#releasing) section for the publish-to-PyPI procedure.

## Data Handling

This SDK is a thin HTTP client for the BambooHR API. All data transits directly between your application and the BambooHR API over HTTPS — the SDK does not send telemetry, analytics, or data to any other destination.

- **Authentication**: API keys and OAuth tokens are sent in request headers to `https://{subdomain}.bamboohr.com`. Credentials are automatically redacted from debug log output.
- **API data**: Requests and responses may include HR data such as employee records, payroll, time off, benefits, and related information. See the [API documentation](https://documentation.bamboohr.com/docs/getting-started) for details on specific endpoints and data types.
- **Logging**: The SDK's debug logger redacts sensitive headers (Authorization, API keys) by default. No request or response bodies are logged unless you explicitly enable verbose logging in your application.

## Support

If you encounter any issues or need assistance with this SDK, please contact us through one of these channels:

- **Documentation**: Refer to the [official documentation](https://documentation.bamboohr.com/docs/getting-started)
- **Community**: Check existing issues and discussions for similar problems
- **Issue Tracker**: Submit bugs and feature requests through our [GitHub issue tracker](https://github.com/BambooHR/bhr-api-python/issues)

## About this package

This Python package is automatically generated by the [OpenAPI Generator](https://openapi-generator.tech) project:

- API version: `1.0`
- Package version: `1.0.0`
- Generator version: `7.16.0`
- Build package: `org.openapitools.codegen.languages.PythonClientCodegen`

## Terms

Use of the BambooHR API is subject to the [BambooHR Developer Terms of Service](https://www.bamboohr.com/legal/developer-terms-of-service).

## License

[MIT](LICENSE)
