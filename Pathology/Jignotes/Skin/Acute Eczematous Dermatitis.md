---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 925
---

# Acute Eczematous Dermatitis

### Definition and Overview

Acute eczematous dermatitis, clinically referred to as eczema and histopathologically known as spongiotic dermatitis, encompasses a large, heterogeneous group of pruritic skin lesions with diverse aetiologies. 

Depending on the clinical duration and presentation, eczema is categorized into three distinct, progressive stages.

### Clinical Stages of Eczema

| Stage | Clinical and Morphological Characteristics |
| :--- | :--- |
| **Acute Eczema** | Characterized by oozing, crusting, and erythematous papulovesicular eruptions. Marked by pronounced spongiosis (intercellular oedema) in the [[epidermis]]. |
| **Subacute Eczema** | Associated with crusts developing over ruptured vesicles within the stratum corneum. |
| **Chronic Eczema** | A late stage characterized by persistent lesions (clinical progression from subacute). |

### Histopathology (Morphology) of Acute Eczema

The definitive histopathological hallmark of acute eczematous dermatitis is **spongiosis**. 

*   **Epidermal Changes:**
    *   **Spongiosis:** Defined as the accumulation of oedema fluid within the epidermis (specifically, intercellular oedema).
    *   As the fluid accumulates between the squamous epithelial cells, the intercellular bridges (desmosomes) are stretched tight and become highly prominent.
    *   This stretching and fluid accumulation imparts a distinct "spongy" appearance to the epidermis under light microscopy.
*   **Dermal Changes:**
    *   **Papillary dermal oedema:** Accumulation of fluid in the uppermost layer of the dermis.
    *   **Superficial perivascular lymphocytic infiltrate:** Inflammatory cells (predominantly [[lymphocytes]]) surround the small blood vessels in the upper dermis.

*Note on Aetiology Identification:* While the presence of spongiosis easily confirms a diagnosis of eczematous dermatitis, there are *no specific histopathological features* that allow a pathologist to definitively distinguish between the various underlying aetiological causes of the eczema (e.g., allergic contact vs. irritant vs. atopic).

> [!warning] Diagram Alert
> microscopic cross-section of the skin highlighting epidermal spongiosis with visibly stretched intercellular bridges, accompanied by papillary dermal oedema and a superficial perivascular lymphocytic infiltrate

### Mnemonic

To quickly recall the major clinical and histopathological features of acute eczematous dermatitis, remember the word **SPONGE**:

*   **S** – **Spongiosis** (intercellular oedema within the epidermis)
*   **P** – **Papillary dermal oedema** and **Perivascular lymphocytic infiltrate**
*   **O** – **O**ozing and crusting lesions
*   **N** – **N**o specific histopathological features to distinguish underlying causes
*   **G** – **G**aps created by fluid make **intercellular bridges** prominent and stretched
*   **E** – **Erythematous papulovesicular eruptions**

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
