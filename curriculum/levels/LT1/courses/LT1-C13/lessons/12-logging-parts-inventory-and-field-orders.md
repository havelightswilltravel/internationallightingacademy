---
title: "Parts Deep Dive, Part 2: Logging Parts in Inventory Items and Field Orders"
minutes: 40
video:
video_suggestion: >
  Two screen recordings of the BuildOps mobile app with voice-over. First, truck parts: in an active
  visit, Inventory Items is opened, the warehouse (the truck) is picked, "+ Add Inventory Item" is
  tapped, a lamp is found with Search Items and the filter icon, Quantity Used is entered in the
  unit shown, and the Visit dropdown is expanded to review every line; one line is fixed with the
  pencil and one removed. Then the catch-all item is added with its description cleared and a full
  spec typed in. Second, a field order filmed at a supply-house counter: + Add Purchase Order,
  vendor, Ship To = Vendor Location, PO type, description, Save to get the PO number in Draft, then
  after paying, Add Receipt with a photo of the whole receipt including totals, two line items,
  and the status changing to Fulfilled.
---

## Where Did the Part Come From?

The first question for every part is **where it came from.** That decides where you log it.

| Where the part came from | Where you log it | Notes |
|---|---|---|
| Your truck or assigned warehouse | **Inventory Items** | Called "Inventory" even if inventory tracking is off. It simply means parts and material from your vehicle. |
| Bought at a supply house or hardware store for this job | **Purchase Orders**, then a **Field Order** | Creates a PO number for the counter. Attach a receipt photo and add line items. |
| Already on site (customer's own stock) | Nothing in Inventory Items. Note it in the summary or internal notes. | "No Inventory Item Used" is correct only when you used nothing from your truck. |
| Pre-loaded on a maintenance task (briefcase icon) | Task Detail, then **Add Items to Visit Report** | Pick the source (for example, Truck 1). The items then flow into Inventory Items. Do not enter them again. |

> **Our rule:** **Never double-log.** Parts bought on a field order go on the field order, not in
> Inventory Items. Parts from the truck go in Inventory Items, not on a field order. Logging a part
> in both places bills the customer twice.

## Logging Truck Parts, Step by Step

1. **Make sure the visit is active** (Travel, then Work). Scroll to the Report and tap **Inventory
   Items**. You will see **No Inventory Item Used** and **+ Add Inventory Item**. If inventory
   tracking is on, pick your **Warehouse** (usually your truck) at the top.
2. **Tap + Add Inventory Item.** Search by part of the name in **Search Items**, or use the **filter
   icon** to sort A to Z or pick a category, then **View Items**. Blue category headers group the
   items. Blue numbers show what the system thinks is on your truck; if that is wrong, tell the
   office.
3. **Tap the item and check it against the old part's label.** The **Item Name** cannot be changed.
   The **Description** can be edited. Check the **Warehouse**. Enter **Quantity Used** in the **Unit
   of Measure** shown (Each, Feet, Pounds). You can enter more than the system shows as available.
   Tap **Add**.
4. **Review before you finish.** Back on Inventory Items, **expand the Visit dropdown** and check
   every line: right item, right quantity, right unit. This is your chance to catch mistakes before
   they flow to billing.
5. **Fix mistakes.** Tap the **pencil** to edit a line, **remove** to delete one, or **+ Add Inventory
   Item** to add more. There is no separate Save: each item saves when you tap Add.

## Units of Measure: Worked Examples

| What you used | Unit shown | Enter | Common wrong entry |
|---|---|---|---|
| Two LED corn lamps | Each | 2 | 1 (one line "for the job") |
| About 12 feet of 18 AWG fixture wire | Feet | 12 | 1 |
| Six wire connectors | Each | 6 | Left off ("too small to log") |
| Half a box of 100 connectors | Each | 50 | 1 (one box) |
| Four 4-foot Type B LED tubes | Each | 4 | 2 (two fixtures) |

**Small parts count.** Connectors, wire, tape, fittings and fuses cost money and have to be
restocked. If you used it, log it.

## Part Not in the List? Use the Catch-All Item

Sometimes the part you used is not in the item list. Do not skip it, and do not pick something
"close."

1. Pick the **catch-all item**. Ask your supervisor for our company's setting: the exact name of the
   catch-all item in our list (for example, "Miscellaneous Materials").
2. **Clear its description** and type exactly what you used, with its specs, for example: "LED corn
   lamp 150W E39 5000K 120-277V" or "LED sign power supply 12V 60W, 120V input."
3. Enter the **quantity** and check the unit.

That way the cost still lands on the job and the office knows what to restock. A catch-all line
left as "Miscellaneous Materials" with no description fails the work order.

## Buying Parts: The Field Order

When you buy parts for the job at a supply house, you log them on a **field order** (a purchase
order you create from the phone).

1. In the active visit, open **Purchase Orders** and tap **+ Add Purchase Order**.
2. **Vendor** (required): search for the supply house.
3. **Ship To** (required): **Vendor Location** if you are picking it up, **Job/Project Site** if it
   is delivered to the job, or **Warehouse** if it goes to the shop.
4. **PO Type** (required). **Date of Purchase** fills in today's date; change it if needed.
   **Description**: what you are buying.
5. Standing at the counter and need a PO number? Tap **Save** right away. The PO number appears at
   the top of the list in **Draft** status.
6. After the purchase, open the field order and tap **Add Receipt**. Add the vendor document number,
   confirm the warehouse, and under **Packing Slip** tap Add and photograph the **whole receipt,
   including the totals**.
7. **Line items:** under **Receipt Items** tap Add, search for the item (or the catch-all material
   item with the real description), enter **Quantity Received** and **Unit Cost** if you know it,
   then **Save and Add Another Item** for each line, then **Save Receipt Item**, **Save Receipt** and
   **Save**. The status changes to **Fulfilled**.

Ask your supervisor for our company's setting on field order detail: whether we need full line items
or a receipt photo only. Until you know, do both.

**Bought nothing?** Tap **No Items Purchased**, then Skip. That satisfies a required Purchase Orders
section. Standard POs the office creates are view-only on your phone.

> **Think ahead:** Field orders need a connection. Create and save the field order **before** you
> walk up to the counter so you have the PO number ready, and photograph the receipt before you
> leave the store, while it is flat and readable.

## Truck Stock Still Matters

Logging parts in the app does not replace our truck stock process. Today the stock sheet is turned
in to your supervisor at the end of each day, and the technician who uses the vehicle next usually
pulls the parts used and restocks the truck. This step may move into the app; follow your
supervisor's current instructions.

## Key Takeaways

- Truck parts go in Inventory Items; bought parts go on a field order; never both.
- Check each item against the old part's label, then enter the quantity in the unit shown.
- Log small parts too; measure wire in feet.
- Part not in the list? Use the catch-all item and replace its description with the full specs.
- Field order: vendor, Ship To, PO type, description, full receipt photo with totals, line items, Fulfilled.
- Expand the Visit dropdown and review every line before you finish.
