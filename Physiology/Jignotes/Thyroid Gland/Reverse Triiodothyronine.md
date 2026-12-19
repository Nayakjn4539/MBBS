---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 879
---

# Reverse Triiodothyronine

### Reverse Triiodothyronine (RT3)

#### Overview and Chemical Identity
*   **Reverse Triiodothyronine** (often abbreviated as **RT3** or **rT3**) is chemically known as **3,3′,5′-triiodothyronine**.
*   It is an isomer of the highly active [[Thyroid Hormones|thyroid hormone]], **[[Triiodothyronine]] (T3)**, but unlike T3, RT3 is biologically inactive. 

#### Synthesis and Sources
The production of Reverse Triiodothyronine in the body comes from two distinct pathways:

1.  **Direct Glandular Secretion:** A very small amount of RT3 (less than 1% of total thyroid output) is synthesized and secreted directly by the thyroid gland. The normal thyroid gland secretes its products in the exact same proportions at which they are stored within the gland.
2.  **Peripheral Deiodination (Major Source):** Most of the RT3 found in the body is not secreted by the thyroid itself. Instead, the vast majority is formed in the peripheral tissues through the metabolic breakdown (deiodination) of the prohormone **[[Thyroxine]] (T4)**. 

#### The Role of Deiodinase Enzymes
Because **Thyroxine (T4)** functions primarily as a prohormone, its disposition and cellular effects are strictly regulated by enzymes known as deiodinases. The specific site on the T4 molecule where an iodine atom is removed determines whether the resulting hormone is active or inactive:
*   **Active Pathway:** Monodeiodination of the *outer ring* of T4 yields the principal active hormone, **Triiodothyronine (T3)**. This accounts for roughly 75% of the daily production of T3.
*   **Inactive Pathway:** Monodeiodination of the *inner ring* of T4 yields **Reverse Triiodothyronine (RT3)**. 

> [!warning] Diagram Alert
> Flowchart demonstrating the peripheral conversion of Thyroxine (T4) by Deiodinase enzymes. Show the outer ring deiodination leading to active T3, and the inner ring deiodination leading to the inactive Reverse T3 (RT3).

#### Physiological Significance of RT3
*   **Regulating Hormone Availability:** The ability of the body to proportion the conversion of Thyroxine (T4) between the highly active T3 and the biologically inactive RT3 serves as a vital regulatory mechanism. 
*   **Metabolic Brake:** By selectively converting T4 into the inactive RT3 rather than active T3, the body effectively controls and limits the availability of active thyroid hormone at the tissue level, preventing an excessive or unchecked metabolic rate. 

#### Comparison of T4 Deiodination Products
| Feature | Triiodothyronine (T3) | Reverse Triiodothyronine (RT3) |
| :--- | :--- | :--- |
| **Chemical Name** | 3,5,3'-triiodothyronine | 3,3',5'-triiodothyronine |
| **Site of Iodine Removal** | Outer ring of Thyroxine (T4) | Inner ring of Thyroxine (T4) |
| **Biological Activity** | Highly active (principal active hormone) | Biologically inactive |
| **Physiological Role** | Drives cellular metabolism and growth | Regulates active hormone availability |

**Mnemonic for T4 Deiodination:**
*   "**O**uter is **O**utstanding (Active T3); **I**nner is **I**nactive (Reverse T3)."

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
