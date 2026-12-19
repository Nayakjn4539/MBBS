---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 921
---

# Sulfacetamide Sodium

#### Overview and Chemical Characteristics
*   Sulfacetamide sodium is a topical antimicrobial agent belonging to the [[Sulfonamides]] class.
*   It is a highly soluble compound that yields a **neutral solution** when prepared.
*   Because of its neutral pH, it is only mildly irritating to the eye, even when formulated in high concentrations of up to 30%.

#### Indications and Clinical Uses
*   **Ocular infections:** Used topically for the treatment of eye infections caused by susceptible bacteria and [[Chlamydia Trachomatis|Chlamydia]].
*   **[[Ophthalmia neonatorum]]:** It is specifically indicated and effective for treating this neonatal eye infection when caused by *Chlamydia oculogenitalis*.

#### Ocular Pharmacokinetics
*   Following topical instillation into the eye, sulfacetamide sodium penetrates ocular tissues effectively.
*   It attains high therapeutic concentrations in the anterior segment of the eye and the aqueous humour.

> [!warning] Diagram Alert
> Flowchart showing the topical instillation of sulfacetamide sodium eye drops leading to rapid absorption and high drug concentration in the anterior segment and aqueous humour

#### Adverse Effects and Precautions
*   **Sensitivity reactions:** The overall incidence of hypersensitivity or allergic reactions with the ocular use of sulfacetamide sodium is low.
*   **Precautions:** Despite the low incidence of side effects, if any signs of sensitivity reactions develop, the medication must be **promptly stopped** to prevent severe complications.

#### Preparations and Dosage Forms
Sulfacetamide sodium is utilized exclusively as a topical preparation for the eyes and skin.

| Formulation Type | Concentration / Composition | Trade Names / Notes |
| :--- | :--- | :--- |
| **Eye Drops** | 10%, 20%, 30% | *Locula*, *Albucid* |
| **Eye Ointment** | 6% | *Locula*, *Albucid* |
| **Surface Ointment/Powder** | 60 mg/g combined with neomycin sulphate (5 mg) and [[bacitracin]] (250 U) | *Nebasulf* (used for surface application) |

#### Mnemonic for Sulfacetamide Sodium
**"SULF-EYE-CETAMIDE"**
*   **S**oluble and neutral solution, preventing major irritation.
*   **U**sed topically for ocular infections.
*   **L**ow incidence of sensitivity reactions.
*   **F**lows into the anterior segment and aqueous humour.
*   **EYE** - Exclusively for topical eye and surface use.
*   **C**hlamydia and *Chlamydia oculogenitalis* are highly susceptible.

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
