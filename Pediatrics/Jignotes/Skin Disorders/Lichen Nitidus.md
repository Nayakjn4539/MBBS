---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 522
---

# Lichen Nitidus

### [Context: Skin Disorders] Lichen Nitidus

### Overview
Lichen nitidus is a chronic, self-limiting skin disease that primarily presents in children and young adults. It is characterized by the eruption of distinct, tiny skin lesions and typically follows a benign course. 

### Clinical Features
The clinical presentation of lichen nitidus is highly characteristic and aids in visual diagnosis:
*   **Morphology:** Presents as tiny (1-2 mm in size), monomorphic, flesh-colored or hypopigmented papules. 
*   **Surface:** The papules classically exhibit a shiny surface.
*   **Sites of Predilection:** The lesions are most commonly distributed over the arms, chest, and abdomen. The penile shaft is also frequently involved.
*   **Arrangement:** The lesions may group together. A hallmark clinical finding is **Koebnerization** (the [[Psoriasis|Koebner phenomenon]]), where auto-inoculation or trauma induces a linear arrangement of the papules.
*   **Symptoms:** While it can be asymptomatic, patients often experience pruritus (itching).

> [!warning] Diagram Alert
> close-up clinical photograph showing multiple, tiny, 1-2 mm shiny flesh-colored monomorphic papules on the forearm or abdomen, with some arranged in a linear pattern demonstrating the Koebner phenomenon

### Disease Course and Prognosis
*   Lichen nitidus is fundamentally a **self-limiting disease**.
*   The average duration of the condition is approximately **1 year**, after which it tends to resolve spontaneously.

### Management and Treatment
Because the condition is self-limiting, reassurance is a key component of management. However, active treatment is indicated when the patient experiences significant pruritus or cosmetic concern.

*   **First-line Therapy:** Mid-potent topical corticosteroids or topical tacrolimus are the mainstay of treatment in children to relieve pruritus and expedite resolution.
*   **Refractory Cases:** For generalized, severe, or recalcitrant lesions, [[phototherapy]] has been utilized as a therapeutic option.

---

### Summary Table

| Feature | Description |
| :--- | :--- |
| **Target Population** | Children and young adults |
| **Lesion Morphology** | 1-2 mm, monomorphic, hypopigmented/flesh-colored, shiny papules |
| **Common Locations** | Arms, chest, abdomen, penile shaft |
| **Key Clinical Sign** | Koebner phenomenon (linear arrangement of lesions) |
| **Natural History** | Self-limiting, resolves in ~1 year |
| **Medical Therapy** | [[Corticosteroids\|Topical corticosteroids]], topical tacrolimus, phototherapy (refractory cases) |

---

### Mnemonic for Lichen Nitidus
Remember the word **NITIDUS** to recall its clinical profile:

*   **N**umerous, monomorphic papules (1-2 mm)
*   **I**nvolves arms, chest, abdomen, and penile shaft
*   **T**iny and flesh-colored/hypopigmented
*   **I**tchy (pruritus may require treatment)
*   **D**isappears spontaneously (usually around 1 year)
*   **U**se topical corticosteroids or topical tacrolimus
*   **S**hiny surface and **S**triate arrangement (Koebner phenomenon)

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
