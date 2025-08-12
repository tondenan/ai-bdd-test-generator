import { IWorldOptions, setWorldConstructor, World, setDefaultTimeout, Before, After } from "@cucumber/cucumber";
import { chromium, Browser, Page } from "@playwright/test";

setDefaultTimeout(60 * 1000);

export class CustomWorld extends World {
  browser!: Browser;
  page!: Page;
  constructor(options: IWorldOptions) {
    super(options);
  }
}

setWorldConstructor(CustomWorld);

Before(async function (this: CustomWorld) {
  this.browser = await chromium.launch();
  this.page = await this.browser.newPage();
});

After(async function (this: CustomWorld) {
  await this.page?.close();
  await this.browser?.close();
});
