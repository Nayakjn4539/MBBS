---
status: pending
tags: []
subject: Dermatology
topic: Vesiculobullous Disorders
up: 35
---

# Pemphigus Vegetans

Pemphigus vegetans is a rare clinical variant of [[pemphigus vulgaris]] characterized by the formation of proliferative lesions and verrucous lesions over eroded areas. 

### Clinical Features
*   **Primary Lesions:** The disease often begins with flaccid bullae that rapidly rupture to become erosions. 
*   **Vegetative Phase:** These erosions do not heal normally; instead, they develop into fungating vegetations, papillomatous proliferations, or cauliflower-like masses. 
*   **Peripheral Pustules:** The margins of these vegetations are characteristically studded with pustules.
*   **Sites of Predilection:** Tends to strongly favor intertriginous areas and body folds, notably:
    *   Axillae
    *   Inguinal region
    *   Inframammary folds
    *   Scalp (where it may present as localized plaques)
*   **Mucosal Involvement:** The oral mucosa is frequently involved. A classic early sign is the appearance of cerebriform morphologic features on the [[tongue]].

> [!warning] Diagram Alert
> Clinical photograph showing cauliflower-like vegetative plaques in the axillary or inguinal folds

### Clinical Variants
There are two classic forms of pemphigus vegetans, distinguished by their clinical course and histological features.

| Variant | Clinical Course | Key Histological Features |
| :--- | :--- | :--- |
| **Neumann type** | More severe; generally begins and ends as typical pemphigus vulgaris. Extensive progression. | Standard features of pemphigus vulgaris with superimposed pseudoepitheliomatous hyperplasia. |
| **Hallopeau type** | Less severe; usually remains localized and has a relatively benign course. | Characterized by the prominent presence of eosinophil microabscesses within the [[epidermis]]. |

> **Mnemonic:** 
> *   **N**eumann type = **N**asty (behaves like extensive pemphigus vulgaris).
> *   **H**allopeau type = **H**armless (remains localized) & **H**igh [[Neutrophil Structure and Function|eosinophils]] (eosinophil microabscesses).

### Histopathology
The microscopic pathology of pemphigus vegetans shares foundational features with pemphigus vulgaris but exhibits exaggerated epidermal proliferation and specific inflammatory infiltrates.
*   **Suprabasal acantholysis:** Loss of intercellular adhesion just above the basal cell layer.
*   **Pseudoepitheliomatous hyperplasia:** Marked, irregular thickening of the epidermis simulating a malignancy.
*   **Papillomatosis:** Undulating upward projections of the dermal papillae.
*   **Intraepidermal abscesses:** Focal collections of inflammatory cells within the epidermis, predominantly composed of eosinophils (highly characteristic of the Hallopeau type).

> [!warning] Diagram Alert
> Histopathology slide showing suprabasal cleavage, marked pseudoepitheliomatous hyperplasia, and intraepidermal collections of eosinophils

### Immunofluorescence
The immunofluorescence findings are identical to those seen in pemphigus vulgaris.

| Test Type | Findings | Target/Pattern |
| :--- | :--- | :--- |
| **Direct Immunofluorescence (DIF)** | Linear deposition of [[IgG]] and C3 | Localized in the intercellular spaces of the epidermis (classic **fish-net pattern**). |
| **Indirect Immunofluorescence (IIF)** | Circulating IgG antibodies in serum | Directed against the intercellular cementing substance (e.g., desmoglein 3). |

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
