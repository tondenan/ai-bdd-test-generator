import { Given, When, Then } from "@cucumber/cucumber";
import { expect } from "@playwright/test";
import { CustomWorld } from "../support/world";

Given('I open {string}', async function (this: CustomWorld, url: string) {
  await this.page.goto(url);
});

When('I click text {string}', async function (this: CustomWorld, text: string) {
  await this.page.getByText(text, { exact: true }).first().click();
});

When('I fill {string} with {string}', async function (this: CustomWorld, selector: string, value: string) {
  await this.page.locator(selector).fill(value);
});

When('I click {string}', async function (this: CustomWorld, selector: string) {
  await this.page.locator(selector).click();
});

Then('I should see text {string}', async function (this: CustomWorld, text: string) {
  await expect(this.page.getByText(text)).toBeVisible();
});

Then('the url should contain {string}', async function (this: CustomWorld, piece: string) {
  await expect(this.page).toHaveURL(new RegExp(piece));
});
