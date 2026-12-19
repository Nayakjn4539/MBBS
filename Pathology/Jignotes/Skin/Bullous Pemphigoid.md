---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 931
---

# Bullous Pemphigoid

### Definition and Pathogenesis

Bullous pemphigoid is a chronic, autoimmune blistering disorder of the skin. It is characterized by the formation of tense blisters at the [[dermo-epidermal junction]]. 

*   **Target Antigen:** The disease is driven by the production of a specific IgG antibody directed against basement membrane collagen (specifically BPAG1 and BPAG2 antigens).
*   **Mechanism:** These antibodies cause the autoimmune destruction of hemidesmosomes, which are the structures responsible for anchoring the basal cells of the [[epidermis]] to the underlying basement membrane.

### Clinical Features

*   **Skin Lesions:** Presents classically as multiple, large, **tense bullae** on normal or erythematous skin. 
*   **Durability:** Because the entire epidermis forms the roof of the blister, the tense bullae *do not rupture easily* (in stark contrast to the easily ruptured flaccid bullae of [[pemphigus vulgaris]]).
*   **Severity:** Clinically, the disease pursues a milder and less life-threatening course compared to pemphigus vulgaris.
*   **Mucosal Involvement:** The oral mucosa is characteristically spared.

### Microscopic Features (Histopathology)

Histological examination of a skin biopsy provides definitive diagnostic clues:
1.  **Blister Location:** Shows a subepidermal bulla. The entire basal cell layer is detached from the underlying basement membrane.
2.  **Cellular Integrity:** The blister is **non-acantholytic** (meaning the individual keratinocytes in the epidermis remain tightly attached to one another, unlike the separation seen in pemphigus).
3.  **Inflammatory Infiltrate:** The bullous cavity characteristically contains a microabscess of eosinophils, accompanied by a mixture of lymphocytes and neutrophils in the upper dermis.

> [!warning] Diagram Alert
> Histological comparison showing a suprabasal blister with acantholysis representing pemphigus vulgaris next to a thick-roofed subepidermal blister representing bullous pemphigoid

### Immunofluorescence (IF)

Direct immunofluorescence of perilesional skin is the gold standard for diagnosis.
*   **Pattern:** Reveals a classic continuous, **linear IF pattern**.
*   **Composition:** Demonstrates continuous deposition of [[IgG]] and [[Complement System|complement]] along the basement membrane / dermo-epidermal junction.

### Easy to Remember Mnemonic

To remember the core features of **BP** (Bullous Pemphigoid), think of the letters **B** and **P**:
*   **B**elow **P**idermis (It is a *subepidermal* blister)
*   **B**asement **P**roteins (Antibodies attack *hemidesmosomes* at the basement membrane)
*   **B**ig and **P**ressurized (Bullae are *tense* and do not easily rupture)

### Differential Diagnosis

For exams, bullous pemphigoid is most frequently contrasted with pemphigus vulgaris. 

| Feature | Bullous Pemphigoid | Pemphigus Vulgaris |
| :--- | :--- | :--- |
| **Autoantibody Target** | Hemidesmosomes (Basement membrane) | Desmosomes (Intercellular junctions) |
| **Type of Blister** | Subepidermal bulla | Suprabasal blister |
| **Clinical Appearance** | Tense bullae, do not rupture easily | Flaccid bullae, rupture easily |
| **Acantholysis** | Absent | Present (creates "tombstone" appearance of basal cells) |
| **Oral Mucosa** | Spared | Frequently involved |
| **Immunofluorescence** | Linear pattern along the basement membrane | Fish-net/reticular pattern surrounding [[keratinocytes]] |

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
