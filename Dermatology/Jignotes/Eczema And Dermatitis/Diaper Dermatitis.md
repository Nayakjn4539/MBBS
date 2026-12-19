---
status: pending
tags: []
subject: Dermatology
topic: Eczema And Dermatitis
up: 24
---

# Diaper Dermatitis

### Diaper Dermatitis (Napkin Dermatitis)

Diaper dermatitis, also commonly referred to as napkin dermatitis, is a frequent inflammatory condition affecting the groin and perianal region of infants. 

#### Clinical Features
*   The condition initially presents as red, scaling areas located mainly within the skin folds of the diaper region, though the eruption frequently overflows to adjacent, non-intertriginous skin.
*   In severe or "angry" presentations, the involved sites can crack, fissure, and become highly exudative. 
*   When the disease process becomes generalized, the eruption may even spread to affect distant sites such as the scalp, face, and neck.

#### Etiology and Pathogenesis
*   While it is commonly managed as a simple irritant process, [[allergic contact dermatitis]] is increasingly recognized as a primary cause of eruptions in the diaper area.
*   Specific allergens heavily implicated in these allergic reactions include sorbitan esequoleate, fragrances, disperse dye, cyclohexylthiopthalimide, and mercaptobenzothiazole (which is frequently found in rubber diaper covers).
*   The use of reusable diapers has been specifically linked to the re-emergence of papulonodular napkin dermatitis.
*   The exact pathogenic role of the yeast *[[Candida albicans]]* in this condition has been suggested by some authorities but currently remains unconfirmed.

> [!warning] Diagram Alert
> flowchart for the differential diagnosis of diaper dermatitis based on morphology and systemic signs

#### Differential Diagnosis
Because pediatricians are generally highly skilled at managing standard cases, any infant presenting to a dermatologist who has failed standard interventions requires a careful re-evaluation. In refractory cases, a skin biopsy may be necessary to definitively exclude other underlying conditions. 

The differential diagnosis is broad and includes the following:
*   Napkin psoriasis
*   [[Seborrheic dermatitis]]
*   [[Atopic dermatitis]] (AD)
*   [[Langerhans cell histiocytosis]]
*   [[Tinea cruris]]
*   [[Acrodermatitis enteropathica]]
*   [[Aminoacidurias]]
*   Biotin deficiency
*   [[Congenital syphilis]]

*Note: Acute [[Hematopoetic Stem cell Transplantation|graft-versus-host disease]] (GVHD) should also be considered in the appropriate clinical setting, as the eruption frequently involves the diaper area in children.*

**Mnemonic for the Differential Diagnosis of Diaper Dermatitis:**
To remember the complex list of differential diagnoses, use the mnemonic **"Crazy Babies Always And Always Scratch Their Napkin Locations"**

| Letter | Disease Entity |
| :--- | :--- |
| **C**razy | **C**ongenital syphilis |
| **B**abies | **B**iotin deficiency |
| **A**lways | **A**crodermatitis enteropathica |
| **A**nd | **A**minoacidurias |
| **A**lways | **A**topic dermatitis |
| **S**cratch | **S**eborrheic dermatitis |
| **T**heir | **T**inea cruris |
| **N**apkin | **N**apkin psoriasis |
| **L**ocations | **L**angerhans cell histiocytosis |

#### Management
*   **General Measures:** Care requires minimizing moisture and friction, similar to the protocols used for erosive napkin dermatitis. 
*   **Topical Therapy:** Medical therapy often involves the twice-daily application of a weak topical corticosteroid combined with a broad-spectrum antimicrobial compound. An imidazole antifungal, such as [[miconazole]] or [[clotrimazole]], is frequently utilized in this combination.
*   **Alternative Agents:** For recalcitrant diaper dermatitis, particularly in neonatal intensive care unit (NICU) patients, guaiazulene has emerged as a novel treatment option.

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
