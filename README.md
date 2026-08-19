# Smart Office Inventory Assistant
<!-- This is the markdown template for the final project of the Building AI course, created by Reaktor Innovations and University of Helsinki. -->

Final project for the Building AI course. Building AI course project.
## Summary
An AI-assisted inventory system for office supplies (kitchen, stationery, IT equipment, medicine) that tracks stock via barcode scanning, automatically generates reorder lists when items run low, and searches for the best current prices from suppliers before reordering.
## Background
Offices manage many small categories of consumable supplies — kitchen items, stationery, IT/computer supplies, and medicine — and tracking stock levels by hand is tedious and error-prone. Items run out unexpectedly, reordering is reactive rather than planned, and no one systematically compares prices across suppliers before buying.

* Problem 1: Stock levels are tracked manually or not at all, leading to shortages
* Problem 2: Reordering happens reactively, often at higher prices due to time pressure
* Problem 3: No easy way to compare current prices across suppliers before purchasing
I manage office logistics and purchasing as part of my role, and this is a recurring pain point — a smarter, semi-automated system would save significant time and reduce unnecessary spending.
## How is it used?
* Each item is registered in the system with a generated barcode.
* As items are used, staff scan them out, updating stock levels in real time.
* When stock for an item drops below a set threshold, it's automatically added to a reorder list.
* On a scheduled basis (e.g. weekly), the system prompts the user to search for the best current price and availability for each low-stock item across known suppliers.
* The reorder list can be grouped by item, location, price, or supplier to help the user make purchasing decisions.
The primary user is an office manager or administrative assistant responsible for keeping supplies stocked. It benefits anyone in the office who relies on those supplies being available when needed.
## Data sources and AI methods
* Data sources: Item and stock data entered by the user, barcode scan events, and supplier pricing pulled from supplier websites/APIs.
* AI techniques:
   * Price comparison / information retrieval — automatically searching and extracting current prices for a given item across multiple supplier sources.
   * Simple predictive modeling (similar to the linear regression ideas from this course) could be used later to forecast consumption rates and suggest reorder timing before stock actually runs out, rather than reacting only after it's low.
   * Barcode/text matching techniques to reliably match a scanned item to the correct catalog entry, even with naming variations across suppliers.

## Challenges
The system does not handle actual purchasing/checkout automatically — a human still confirms and places the order. Price data from supplier websites can be inconsistent or go out of date, so accuracy depends on how reliably that data can be scraped or fetched. It also doesn't account for bulk-discount negotiations or supplier relationships that go beyond listed prices.
## What next?
Future versions could add automatic ordering (with approval) directly to supplier accounts, and use historical consumption data to predict reorder timing rather than relying purely on a fixed low-stock threshold. Expanding supplier coverage and improving price-matching accuracy would also make it more reliable over time.
## Acknowledgments
* Built using ideas and structure from the Elements of AI / Building AI course (Reaktor Innovations & University of Helsinki)
