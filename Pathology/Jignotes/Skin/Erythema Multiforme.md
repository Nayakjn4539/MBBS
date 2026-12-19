---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 926
---

# Erythema Multiforme

**Erythema Multiforme** (EM) is a type of **hypersensitivity reaction** that presents with a characteristic **targetoid rash** and the formation of **bullae**. It falls under the category of non-infectious **bullous dermatoses**. 

### Etiology and Associated Conditions
EM is typically triggered by infections, drugs, or systemic conditions. 
*   **Infections:**
    *   **[[Herpes Simplex Virus]]** (HSV) infection (this is the most common association).
    *   **Mycoplasma infection**.
*   **Drugs:**
    *   **[[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]]**.
    *   **[[Sulfonamides]]**.
*   **Systemic Conditions:**
    *   **[[Autoimmune diseases]]**, particularly **[[Systemic Lupus Erythematosus]]** (SLE).
    *   **Malignancy**.

*Mnemonic for EM triggers:* **"SMASH PM"**
*   **S**ulfonamides
*   **M**alignancy
*   **A**utoimmune (SLE)
*   **S**implex (HSV)
*   **H**ypersensitivity
*   **P**enicillin
*   **M**ycoplasma

### Pathogenesis and Morphology
The structural changes in EM occur primarily at the dermo-epidermal junction.

**Gross Pathology:**
*   The hallmark clinical finding is a **targetoid rash**.
*   The targetoid appearance is caused by **central epidermal necrosis** surrounded by an outer ring of **erythema**.
*   Vesicular lesions and **bullae** may also be present.

**Microscopic Pathology:**
*   **Dermo-epidermal interface dermatitis**: A pronounced inflammatory reaction localized at the junction between the dermis and epidermis.
*   **Necrotic keratinocytes**: Pronounced edema and necrosis of the keratinocytes specifically located at the dermo-epidermal junction.
*   **Inflammatory infiltrate**: Presence of a mild **lymphocytic infiltrate** along with other inflammatory cells.

> [!warning] Diagram Alert
> Microscopic illustration showing a dermo-epidermal junction with interface dermatitis, edema, and apoptotic/necrotic keratinocytes accompanied by a mild lymphocytic infiltrate.

### Clinical Spectrum and Severe Variants
Erythema multiforme can progress to, or present as, part of a more severe disease spectrum involving systemic symptoms and mucous membranes.

| Variant | Key Clinical Features |
| :--- | :--- |
| **Erythema Multiforme** (EM) | Classic **targetoid rash** and **bullae** limited predominantly to the skin. |
| **[[Stevens-Johnson syndrome]]** (SJS) | A severe form of EM characterized by the addition of **[[fever]]** and involvement of the **oral mucosa** and **lips**. |
| **[[Toxic epidermal necrolysis]]** (TEN) | A severe, life-threatening form of SJS characterized by **diffuse sloughing** of the skin, clinically resembling a large surface area burn. |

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
