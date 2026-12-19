---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 356
---

# Sugamadex

### Sugammadex

**Overview**
*   Sugammadex is a novel, selective relaxant-binding agent designed to terminate the action of specific nondepolarizing muscle relaxants.
*   Chemically, it is a large, cup-shaped, modified Î³-cyclodextrin.
*   It represents a significant advancement over traditional reversing agents such as neostigmine and edrophonium, possessing a completely different [[Bicarbonate Buffer#Mechanism of Action|mechanism of action]].

> [!warning] Diagram Alert
> flowchart illustrating the encapsulation of rocuronium by the cup-shaped sugammadex molecule leading to dissociation from the nm receptor

**Mechanism of Action**
*   Sugammadex functions by directly binding and sequestering aminosteroid muscle relaxants, specifically targeting rocuronium and vecuronium.
*   Its three-dimensional structure encapsulates the neuromuscular blocker molecule, trapping it in a precise 1:1 ratio.
*   This binding creates an inactive, water-soluble chelate.
*   By binding the free drug in the plasma, it rapidly reduces the concentration of unbound rocuronium or vecuronium in the blood.
*   The drop in plasma concentration drives the rapid dissociation of the relaxant from the Nm receptor at the neuromuscular junction, thereby promptly restoring neuromuscular transmission and recovering skeletal muscle tone after surgery.

**Clinical Uses and Dosing**
*   **Primary Indication:** Rapid and effective reversal of both shallow and profound neuromuscular blockade induced by rocuronium and vecuronium.
*   **Route of Administration:** It is administered intravenously (IV).
*   **Dosage:** The typical dose is 2-4 mg/kg IV.
*   **Onset of Action:** It is highly effective, reversing a rocuronium block within approximately 3 minutes in the majority of patients.

**Pharmacokinetics**
*   Once the inactive chelate is formed in the blood, sugammadex and the bound complex are eliminated primarily via the kidneys.
*   It is excreted in the urine with a plasma half-life (tÂ½) of approximately 2 hours.

**Adverse Effects**
Sugammadex is generally well-tolerated and famously lacks the [[Effects of Alcohol#Cardiovascular Effects|cardiovascular effects]] associated with traditional anticholinesterase reversal agents. Noted side effects include:
*   Mild precordial pain.
*   Nausea.
*   Alteration of taste.
*   Rarely, allergy can occur.

**Mnemonic for Sugammadex**
**C-U-P-S**
*   **C** - **C**yclodextrin (modified Î³-cyclodextrin structure).
*   **U** - **U**rine excretion (cleared via the kidneys).
*   **P** - **P**rompt reversal of profound block (works in ~3 mins).
*   **S** - **S**teroidal relaxants only (specifically binds rocuronium and vecuronium).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
