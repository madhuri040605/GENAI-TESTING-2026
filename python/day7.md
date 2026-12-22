# Scenario: Write Test Cases for Updating Product Details of an E-commerce Application

## PROMPT

### 1. ROLE:
Act as a Software Test Engineer with 5 years of experience in Manual Testing and E-commerce Applications.

### 2. CONTEXT:
I am testing an E-commerce application where an admin can update product details such as product name, description, price, quantity, category, brand, SKU, and images.

The application should save the updated product details correctly and validate all mandatory fields.

### 3. TASK:
Write test cases for the Update Product Details feature.

Include the following testing types:
- Positive Test Cases
- Negative Test Cases
- Field Validation Test Cases
- UI Test Cases
- Security Test Cases
- Database and Integration Test Cases
- Boundary Value Test Cases
- Error Handling Test Cases

### 4. CONSTRAINTS:
- Write at least 30 test cases.
- Give a unique Test Case ID to each test case.
- Use simple English.
- Do not repeat test scenarios.
- Include valid and invalid test data.
- Write clear test steps and expected results.
- Include both positive and negative scenarios.
- Mention assumptions wherever needed.

### 5. FORMAT:
Group the test cases by testing category and use the following table format:

| Test Case ID | Test Scenario | Preconditions | Test Steps | Test Data | Expected Result | Priority |

### 6. EXAMPLE:

| Test Case ID | Test Scenario | Preconditions | Test Steps | Test Data | Expected Result | Priority |
|---|---|---|---|---|---|---|
| TC_001 | Update product name | Admin is logged in. | 1. Open product details. 2. Click Edit. 3. Change product name. 4. Click Save. | Samsung Galaxy S25 | Product name should be updated successfully. | High |
| TC_002 | Enter negative product price | Admin is logged in. | 1. Open Edit Product page. 2. Enter negative price. 3. Click Save. | -100 | System should show an error message. | High |

