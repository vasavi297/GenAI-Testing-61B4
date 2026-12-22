## Task 1:

**Scenario:** Updating the product details of an e-commerce website

**Prompt:** You are a Senior QA Engineer at an Indian E-commerce company your task is to prepare test cases on the scenario of updating product details in an e-commerce application, when the user updates the product details it should result in updation of details in the cart. Generate atleast 10 test cases, and there should be more than 3 negative test cases, follow these rules while generating the test cases. The generated test cases should be in tabular format with the following feilds
TestCaseID | TestCase Name | TestCase Description | TestCase Steps | Priority | Expected Result

**Example:** TC_UPD_001 | Incrementing Product quantity | Product Quantity Should be increased when user increments it | 1.Login to website 2.Open Product 3.Increment Product Quantity | Medium | When user updates the quantity of the product the quantity of product in the cart should be incremented along with the price.

## Task 2:

1.Weak Prompt--->"Give test data"

  Strong Prompt--->"Consider the Scenario Validating Login feature in a website now genearte some test data"

2.Weak Prompt--->"Find bugs in this text"

  Strong Prompt--->"Act like a Professional English Professor Now indentify the bugs present in the text"

3.Weak Prompt--->"Summarize the bug"

  Strong Prompt--->"Summarize the above bug in a way that you share the details of the bug with the developers"

4.Weak Prompt--->"Is this answer correct"

  Strong Prompt--->"Compare the given answer with the Information present in the given source and verify weather the answer is correct or not"

## Task 3:

**Re-writing weak prompt**

**01-College Admission Chatbot**

**Weak Prompt:** Tell me about admission.

**Refined Prompt:**

Think like you are student who wants to know about the admission process in the college you wanted to join Now generate output in a format where you include

College name | Admission Process | Required documents to carry | Start date and Last date

**02-Customer Support Assistance**

**Weak Prompt:** Help the customer with their problem

**Refined Prompt:**

Act like you are a Experienced customer service associate in a indian E-commerce company who deals with the customer support for order tracking.

When customer contacts you with their problem like late delivery, lack of quality in the product or any other order related issues, Help the customer with their arised issue and provide guidelines about the problem in a structured text format 

**Ex:** Customer arises an issue on late delivery Provide the answer as following structure

Delivery date when orderd | Expected delivery date | Reason for late delivery

Make sure that you don't share any Information that effects the companie's confidentiality and companies personal information.

## Task 4:

Generate AcademyBugs test cases with your best prompt, then compare with your manual suite.

**Prompt to generate test cases for Login page:**

Act like you are a senior QA engineer at an indian e-commerce company, Your task is to generate test cases for Login page in the website, when the user enter his login credentials the system should login the user if the credentials are correct.Generate atleast 10 test cases and maximum 5 negative test cases. Make sure you generate the testcases in a tabular format with the following feilds:

TestCaseID | TestCase Name | TestCase Description | TestCase Steps | Priority | Expected Result

**Example:** TC_LOG_001 | Invalid Mobile number | When user logged in with invalid mobile number | 1.Open website 2.Enter Mobile Number 3.Enter OTP 4.Continue | High | If the number is invalid it should display an error message as Invalid mobile number.

**Prompt to generate test cases for Checkout page:**

Act like you are a senior QA engineer at an indian e-commerce company, Your task is to generate test cases for Checkout page in the website, when the user clicks add to cart the items should be added to checkout page including the total price of all the products which are added to the cart. Generate atleast 15 test cases and maximum 3 negative test cases. Make sure you generate the testcases in a tabular format with the following feilds:

TestCaseID | TestCase Name | TestCase Description | TestCase Steps | Priority | Expected Result

**Example:** TC_CHK_001 | Incorrect price total | when the price total is incorrect in the checkout page | 1.open website 2.open product 3.Add item to cart 4.check the price total is correct or not 5.click checkout | High | When user adds new item to cart the checkout page displays incorrect price total.


