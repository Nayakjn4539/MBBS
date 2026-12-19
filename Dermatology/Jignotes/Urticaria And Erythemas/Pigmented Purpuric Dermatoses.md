---
status: pending
tags: []
subject: Dermatology
topic: Urticaria And Erythemas
up: 189
---

# Pigmented Purpuric Dermatoses (PPD)

### Overview
Pigmented Purpuric Dermatoses represent a group of chronic, relapsing, and often asymptomatic capillary disorders (capillaritis) characterized by petechiae, purpura, and increased skin pigmentation. The characteristic pigmentation is a direct result of erythrocyte extravasation and subsequent hemosiderin deposition within the dermis. 

### Etiology and Pathogenesis
The exact etiology of PPD remains unknown, but several associated triggers and underlying factors have been identified:
*   **Venous insufficiency:** Often plays a localizing role, particularly for lesions distributed on the lower limbs.
*   **Drug-induced:** Oral medications can induce eruptions that closely mimic PPD. Common culprits include [[acetaminophen]], [[aspirin]], glipizide, interferon alfa (IFN-alfa), and medroxyprogesterone. 
*   **Contact allergens:** Pigmented purpuric contact dermatitis can be triggered by agents such as nickel sulfate, fragrance mixes, and clothing dyes (e.g., Disperse Blue dyes).

### Clinical Variants
While they share a common histopathological background, PPDs are classified into several distinct clinical subtypes based on morphology and presentation. 

> [!warning] Diagram Alert
> Flowchart detailing the clinical and histopathological differentiation between the various subtypes of Pigmented Purpuric Dermatoses

#### 1. Schamberg's Disease (Progressive Pigmented Purpuric Dermatosis)
*   **Morphology:** Pinhead-sized, reddish puncta resembling "cayenne-pepper" grains.
*   **Evolution:** These puncta coalesce to form irregular plaques of orange/brown pigmentation (due to hemosiderin).
*   **Symptoms:** Usually asymptomatic, though slight itching may be present.
*   **Distribution:** Mostly distributed on the lower limbs, but can occur anywhere on the body.
*   **Course:** Very chronic with a characteristic slow proximal extension.

#### 2. Majocchi's Disease (Purpura Annularis Telangiectodes)
*   Characterized by annular (ring-shaped) purpuric plaques and prominent telangiectasias. 
*   Often occurs in younger individuals and typically involves the lower extremities.

#### 3. Lichenoid Dermatosis of Gougerot and Blum
*   Presents with thickened, lichenoid (flat-topped) papules in addition to the purpuric and pigmented macules. 

#### 4. Itching Purpura (Eczematid-like Purpura of Doucas and Kapetanakis)
*   Highly pruritic variant.
*   Exhibits a more widespread distribution and an eczematous character.

#### 5. Lichen Aureus
*   Presents as a solitary or localized, distinctly golden-yellow to rust-colored patch or plaque.

### Histopathology
The essential histopathological features are largely common across all PPD variants, with minor specific differences reflecting the clinical subtypes:
*   **Core findings:** Extravasation of red blood cells, hemosiderin deposition, mild epidermal spongiosis, and exocytosis of lymphocytes.
*   **Cellular infiltrate:** Plasma cells and occasionally neutrophils may be present.
*   **Variant-specific features:**
    *   *Lichen Aureus:* Characterized by a dense band-like lymphocytic infiltrate separated from the epidermis by a thin rim of uninvolved collagen (known as a grenz zone).
    *   *Lichenoid Dermatosis of Gougerot and Blum:* Exhibits a prominent lichenoid lymphocytic infiltrate.
    *   *Itching Purpura:* Marked by prominent spongiosis and the presence of neutrophils.

### Differential Diagnosis

| Condition | Distinguishing Features |
| :--- | :--- |
| **Cutaneous T-cell lymphoma (CTCL)** | CTCL (e.g., [[Mycosis fungoides]]) may begin with clinical lesions that perfectly resemble pigmented purpura. *Crucial clue:* PPD lesions that are widespread or located **above the knee** are highly suspicious and more likely to demonstrate T-cell clonality and eventually meet histologic criteria for CTCL. |
| **[[Stasis dermatitis]]** | Occurs in the setting of venous insufficiency but tends to be more diffuse, scaly, and does not form the well-circumscribed macules typically seen in Schamberg's disease. |
| **Drug eruptions** | A thorough medication history is necessary; withdrawal of offending agents (like aspirin, glipizide, or acetaminophen) leads to the resolution of the eruption. |
| **[[Acute Eczematous Dermatitis\|Contact dermatitis]]** | Suspect if lesions have an eczematous character or disseminate beyond the legs. Standard back patch testing may be negative; applying the allergen directly to a lesion may yield a positive response. |

### Management
Treatment of PPD is often challenging and focuses on symptomatic relief and addressing underlying factors:
1.  **General Measures:** Treat underlying venous insufficiency with leg elevation and compression therapy. 
2.  **Trigger Avoidance:** Discontinue suspected medications and avoid potential contact allergens (e.g., Disperse Blue dyes in clothing).
3.  **Pharmacotherapy:** 
    *   A combination of oral rutoside (50 mg twice daily) and [[Vitamin C|ascorbic acid]] (500 mg daily) administered for a period of 3 to 4 weeks has been shown to be a useful modality to reduce capillary fragility.
    *   Topical corticosteroids may be used cautiously to alleviate pruritus, especially in the Itching purpura variant.

***

***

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
