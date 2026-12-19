---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 935
Date: 2026-09-18
Time: 19:15
video link:
---

# Acne Vulgaris

Acne vulgaris is a highly prevalent chronic inflammatory dermatosis that predominantly affects adolescents of both sexes. The development of these lesions typically coincides with puberty and is closely linked to physiologic hormonal variations.

**Common Sites of Involvement:**
*   Face
*   Upper chest
*   Upper back

#### Pathogenesis
The primary pathological event in acne vulgaris centers around the hair follicle.
1.  **Hormonal Influence:** Physiologic hormonal variations during puberty stimulate the [[sebaceous glands]].
2.  **Follicular Blockage:** The opening of the hair follicle becomes obstructed by a plug of keratin material.
3.  **Comedone Formation:** This blockage leads to the formation of comedones (the primary lesions of acne).
4.  **Infection and Inflammation:** A closed comedone can become secondarily infected by normal skin flora, leading to pustular acne. 

> [!warning] Diagram Alert
> cross-sectional illustration of skin showing a normal hair follicle, a closed comedone (white head), an open comedone (black head), and an inflamed pustule

#### Types of Comedones
Based on their macroscopic appearance and follicular patency, comedones are classified into two main types:

| Feature | Open Comedones | Closed Comedones |
| :--- | :--- | :--- |
| **Common Name** | Black heads | White heads |
| **Follicular Opening** | Open to the surface | Completely blocked / closed |
| **Color** | Dark / Black | Pale / White |
| **Cause of Color** | Oxidation of [[melanin]] | Accumulation of trapped debris |
| **Infection Risk** | Lower risk of acute inflammation | High risk of progressing to pustular acne |

#### Histological Features
Microscopically, the contents of a comedone consist of three main components. 
*Mnemonic to remember the contents of a comedone: **SKB** (Skin Keeps Breaking)*
*   **S** - Sebum
*   **K** - Keratinised cells
*   **B** - Bacteria

The surrounding tissue reaction defines the specific histologic subtype of the lesion:

| Clinical Stage | Key Histological Findings |
| :--- | :--- |
| **Papular Acne** | The distended hair follicle containing the comedone is surrounded by a dense lymphocytic infiltrate in the adjacent dermis. |
| **Pustular Acne** | Results from secondary infection. The follicular wall and surrounding tissues show a dense neutrophilic infiltrate (pus formation). |
| **Nodulocystic / Severe Acne** | The wall of the severely distended hair follicle disrupts/ruptures, allowing follicular contents (sebum, keratin material, and bacteria) to escape deep into the dermis. This incites a prominent granulomatous reaction accompanied by foreign body giant cells and extensive scarring. |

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
