from playwright.sync_api import Page, expect
from behave import given, when, then

@given('I am on the login page')
def step_given_on_login_page(context):
    context.page.goto("https://example.com/login")

@when('I enter a valid email and password')
def step_when_valid_login(context):
    context.page.fill("#email", "valid@example.com")
    context.page.fill("#password", "ValidPass123")

@when('I enter a valid email and an invalid password')
def step_when_invalid_password(context):
    context.page.fill("#email", "valid@example.com")
    context.page.fill("#password", "WrongPass")

@when('I enter an unregistered email and a valid password')
def step_when_unregistered_email(context):
    context.page.fill("#email", "noaccount@example.com")
    context.page.fill("#password", "ValidPass123")

@when('I enter an invalid email format')
def step_when_invalid_email_format(context):
    context.page.fill("#email", "invalid-email")
    context.page.fill("#password", "SomePass123")

@when('I enter a password shorter than 8 characters')
def step_when_short_password(context):
    context.page.fill("#email", "valid@example.com")
    context.page.fill("#password", "123")

@when('I click the login button')
def step_when_click_login(context):
    context.page.click("#login")

@then('I should be redirected to the dashboard')
def step_then_redirect_dashboard(context):
    expect(context.page).to_have_url("https://example.com/dashboard")

@then('I should see an error message "{message}"')
def step_then_error_message(context, message):
    error_text = context.page.locator(".error-message").inner_text()
    assert message in error_text
