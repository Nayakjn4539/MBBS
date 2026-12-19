---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 930
---

# Pemphigus

### Definition
Pemphigus is a rare, autoimmune bullous disease of the skin and mucosa characterized by the loss of normal intercellular attachments within the [[epidermis]], leading to the formation of intraepithelial blisters. 

### Pathogenesis
*   **Immune Mechanism:** It is a [[Type II hypersensitivity reaction]] where autoantibodies are directed against fixed-tissue antigens. 
*   **Target Antigens:** Patients develop pathogenic IgG antibodies against intercellular desmosomal proteins, primarily desmoglein Type I and desmoglein Type III.
*   **Mechanism of Action:** The binding of autoantibodies leads to the autoimmune destruction of desmosomes between [[keratinocytes]]. This loss of intercellular adhesion is known as acantholysis.
*   **Genetic Association:** The condition is linked to specific HLA types.

> [!warning] Diagram Alert
> Pathogenesis of Pemphigus demonstrating IgG antibodies attacking desmosomes between keratinocytes, leading to acantholysis

### Classification and Clinical Variants
There are several clinical and pathologic variants of Pemphigus, grouped by their clinical presentation and the epidermal level of blister formation.

| Variant | Characteristics & Clinical Features |
| :--- | :--- |
| **[[Pemphigus vulgaris]]** | The most common type. Involves both mucosa (oral cavity) and skin (scalp, face, axillae, groin, trunk, and pressure points). Presents as flaccid bullae that rupture easily, leaving shallow erosions covered with dried crusts. Exhibits a positive [[Pemphigus Vulgaris\|Nikolsky sign]]. |
| **[[Pemphigus vegetans]]** | An uncommon variant. Early lesions resemble Pemphigus vulgaris, but later develop verrucous (wart-like) vegetations on the skin and oral mucosa instead of classic bullous lesions. |
| **[[Pemphigus foliaceus]]** | A more superficial form. Presents with bullae confined mostly to the skin with infrequent mucosal involvement. |
| **[[Pemphigus erythematosus]]** | A localized, less severe variant of foliaceus that may have overlapping clinical features with [[Systemic Lupus Erythematosus\|lupus erythematosus]]. |
| **[[Paraneoplastic pemphigus]]** | A severe form associated with an underlying internal malignancy (such as [[Non-Hodgkin lymphoma]] or [[Chronic Lymphocytic Leukemia\|CLL]]). |

### Morphological and Histopathological Features
The histological hallmark across all forms of Pemphigus is **acantholysis**, which is the separation of individual keratinocytes due to the lysis of intercellular adhesion sites. The detached acantholytic cells become distinctly rounded.

#### 1. Pemphigus Vulgaris
*   **Blister Location:** The bulla is predominantly suprabasilar (just above the basal layer).
*   **Tombstone Appearance:** Because the hemidesmosomes connecting the basal cells to the basement membrane are spared (unlike in [[Bullous Pemphigoid]]), the basal layer remains attached to the dermis, resembling a **"row of tombstones"**.
*   **Cavity Contents:** The bullous cavity contains serum and rounded acantholytic epidermal cells.

#### 2. Pemphigus Vegetans
*   **Epidermal Changes:** Shows considerable acanthosis (epidermal thickening) and papillomatosis.
*   **Inflammation:** Characterized by the presence of intraepidermal abscesses composed almost entirely of [[Neutrophil Structure and Function|eosinophils]].

#### 3. Pemphigus Foliaceus
*   **Blister Location:** The bulla is extremely superficial, located in the subcorneal position (just below the stratum corneum). 
*   **Cavity Contents:** Contains acantholytic cells. Because the roof of the blister is so thin, intact bullae are rarely seen clinically.

> [!warning] Diagram Alert
> Cross-section of skin showing the different levels of blister formation: suprabasal clefting with tombstone appearance for Pemphigus Vulgaris vs. subcorneal clefting for Pemphigus Foliaceus

### Direct Immunofluorescence (DIF)
Direct immunofluorescence is a crucial diagnostic tool for confirming Pemphigus.
*   **Pattern:** Shows discontinuous, granular deposits of [[IgG]] and C3 complement localized in the intercellular spaces between keratinocytes.
*   **Appearance:** This produces a highly characteristic **"fish-net"** or **reticular pattern** of fluorescence throughout the epidermis.

---

### Mnemonic for Pemphigus Vulgaris
To remember the key features of the most common variant, think of the word **TOMB**:
*   **T** - **T**ombstone appearance of the basal layer 
*   **O** - **O**ral mucosa is frequently involved (often the first sign)
*   **M** - **M**ediated by IgG autoantibodies against desmoglein (Type II Hypersensitivity)
*   **B** - **B**ullae are flaccid and break easily (Positive Nikolsky sign)

To remember the Immunofluorescence pattern, remember that you catch **DESMO**ns (desmosomes) in a **FISH NET** (Fish-net IF pattern).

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
