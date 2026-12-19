---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 876
---

# Coupling Reaction

### Coupling Reaction in Thyroid Hormone Synthesis

**Mechanism of the Coupling Reaction**
The coupling reaction is a fundamental biochemical step in the synthesis of [[thyroid hormones]], occurring at the apical border of thyroid follicular cells. Once [[iodine]] binds to [[tyrosine]] residues to form monoiodotyrosine (MIT) and diiodotyrosine (DIT) on the [[thyroglobulin]] molecule, these iodinated residues condense. 

*   **Enzyme Catalyst:** The entire sequence, including both iodination and coupling, is catalyzed by the enzyme [[thyroid peroxidase]].
*   **Chemical Process:** The coupling is an oxidative condensation reaction that involves the elimination of an alanine side chain from the molecule destined to form the outer ring of the new hormone.

**Substrate Combinations and Products**
The ratio and specific combination of iodinated residues dictate which thyroid hormone is produced.

| Substrate 1 | Substrate 2 | Final Hormone Product |
| :--- | :--- | :--- |
| Diiodotyrosine (DIT) | Diiodotyrosine (DIT) | **[[Thyroxine]]** (T4) |
| Monoiodotyrosine (MIT) | Diiodotyrosine (DIT) | **[[Triiodothyronine]]** (T3) |
| Diiodotyrosine (DIT) | Monoiodotyrosine (MIT) | **[[Reverse triiodothyronine]]** (RT3) |

**Theories of Coupling**
There are two recognized models explaining how this enzymatic condensation occurs within the colloid:
1.  **Intramolecular coupling:** Both reacting DIT and/or MIT molecules remain firmly attached to the primary protein structure of the thyroglobulin molecule during the condensation process.
2.  **Intermolecular coupling:** The specific DIT molecule forming the outer ring is first cleaved and detached from the thyroglobulin backbone before it condenses with another attached DIT or MIT residue.

**Clinical Significance and Pharmacology**
*   **[[Antithyroid drugs]]:** Pharmacological management of [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]] (such as [[Graves Disease|Graves' disease]]) frequently targets this specific biochemical pathway.
*   **Drug Mechanism:** Medications known as thionamides, which include **carbimazole**, **methimazole**, and **propylthiouracil**, act as competitive inhibitors. 
*   By blocking thyroid peroxidase, these drugs successfully inhibit both the iodination of tyrosine and the subsequent coupling reaction, thereby halting the overproduction of thyroid hormones.

> [!warning] Diagram Alert
> biochemical pathways showing the oxidative condensation and coupling of MIT and DIT to form T3 and T4 on the thyroglobulin molecule

*Mnemonic to remember the coupling math:*
**1 + 2 = 3** $\rightarrow$ 1 Iodine (MIT) + 2 Iodines (DIT) = 3 Iodines (**Triiodothyronine**)
**2 + 2 = 4** $\rightarrow$ 2 Iodines (DIT) + 2 Iodines (DIT) = 4 Iodines (**Thyroxine**)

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
