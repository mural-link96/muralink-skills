---
name: muralink-budget
description: Manage a project's Budget and bill of quantities (BOQ) in Muralink, and find products with Muralink's product search. Use when the user wants to set a budget, find, buy or source products, plan the products for a whole room, add products from a web link or by hand, update prices, quantities, specifications, approvals, orders or payments, organise rooms and sections, see budget totals, or create an estimate or invoice. Covers search_products, plan_room_products and the Muralink BOQ, budget, comment and document tools.
---

# Muralink Budget

These tools appear when the Muralink connection includes Budget access. Read the `muralink` skill for finding the project.

## Read the budget

- `get_boq_summary`: totals, and each room board against its budget.
- `list_boq_locations` for rooms and sections; `list_boq_items` filters by board, section, category, approval, order and payment status; `get_boq_item` reads one line.
- State whether figures include or exclude tax, and keep the project's currency.
- Answer a quick figure in the chat. For lists, comparisons or a detailed review, also show the Budget page with `show_muralink_page` (`page: "budget"`, the `project_id`, and `boq_board_id` or `boq_item_id` for one room or item), never a chart of your own.

## Add products

- From a product web page: `add_boq_item_from_url`. Check the imported name, variant, price and its `source_currency` before relying on it.
- By hand: `add_boq_item`, one item or up to 50 in `items`, with quantity, unit, room and category when known.
- Search `list_boq_items` first so the same product is not added twice.

## Muralink product search

For a product request, use `show_muralink_page` with `page: "product_search"` and, for a whole room, `product_search: {room: true}`. Respect a request to stay on the current page. Follow the tool result if the workspace needs to open.

- **One kind of product** ("a walnut dining table under 2,000"): `search_products` with `text` in the user's words, including sizes, style and budget. Add a price range or images when given.
  - Each search reserves 5 credits. Auto-Approve can start an eligible search. Otherwise the user presses Search on the website or in chat. Both controls follow one search. Photos selected locally must be submitted from the page holding them. Only report a start when confirmed.
  - Read results with `get_product_search` and previous searches with `list_product_searches`. If `stop_product_search` returns `stopping`, check `get_product_search` for the final status. Report the actual outcome and any products still available.
  - Once the first product is published the charge stands, even when it later drops out of the ranking. Stopping before publication reverses any debit. An empty list or a cancelled status alone cannot confirm a particular refund. Never promise a refund without a receipt.
- **A whole room** ("furnish the living room for 8,000"). Use `plan_room_products` with the room, budget and brief. Planning is free. The estimate covers one search per item. Use the existing quote for Start searches in the workspace and chat.
  - `revise_room_plan` changes the plan in words, and `get_room_plan` reads it.
  - `start_room_plan_searches` shows Start again after a Cancel, and `discard_room_plan_quote` drops an open quote.
  - Each `plan_room_products` call makes a new plan, so do not retry it blindly.
- For My products, use `list_project_products` to include manual uploads and bookmarks. Use `q` for a name, SKU, supplier, category or type. For bookmarks with their search IDs, use `list_saved_products`. For a complete list, pass each `next_cursor` back as `cursor` on the same tool, project and filter until it returns null. Keep library IDs separate from search IDs.
- `save_found_product` adds a search result to My products or removes it. To put a chosen product in the budget, add it with `add_boq_item_from_url`.

To show deleted searches or Budget products, open `page: "trash"` with `trash_tab` set to `product_search` or `boq_product` and a verified `project_id`. For a deleted search or Budget product, follow the Trash instructions in `muralink`. Use `type` of `product_search` or `boq_product`. Removing a bookmark is a separate action.

## Sourcing products by hand

When the user asks you to find a product without Muralink's search, first ask whether they want the exact item, a close look-alike, or anything meeting a specification. Ask only about the limits that change the search: size, finish, budget, delivery location, lead time.

Give a short list of candidates with supplier, direct link, variant, price and currency, dimensions and lead time where you could verify them, and note what still needs a quote. A product in a generated render may not exist; never call a result an exact match without supplier evidence. Add only the product and variant the user chooses, with `add_boq_item_from_url` when there is a product page.

## Change items and rooms

- `update_boq_item` for details, specification, quantity, prices, approval, order status, delivery and payment. Keep order status and payment status separate, and change only the fields the user asked about.
- Approving or declining is a decision: confirm the exact items and that the user means to approve.
- Rooms and sections: `create_boq_board`, `update_boq_board`, `create_boq_section`, `rename_boq_section`.
- `set_boq_budget` sets the budget and currency. Changing the currency relabels amounts; it does not convert them. Warn the user before doing it.

## Estimates and invoices

- `create_boq_document` makes an estimate or an invoice. An invoice takes only approved items that are not invoiced yet. `list_boq_documents` shows what exists.
- Before creating one, confirm the project, the items, currency and tax. The client opens, prints and signs it on the Budget page, so creating a document does not send it.
- For review, printing or sharing, use `show_muralink_page` with `page: "budget"` and the project ID. Follow the core skill's closed-panel fallback.

## Comments and history

`list_boq_item_comments` and `list_boq_item_activity` read discussion and changes. Post with `create_boq_item_comment` in the user's own words, and ask before posting text you wrote.

## Safe editing

- Pass the version from your latest read with every edit. On `VERSION_CONFLICT`, read again, check what changed, then retry. Reuse the same `request_id` only when retrying the same creation.
- Confirm the exact item before `delete_boq_item`.
- After changes, read the totals again with `get_boq_summary` and report the new figures.
