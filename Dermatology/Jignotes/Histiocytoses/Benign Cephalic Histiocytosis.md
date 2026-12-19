---
status: pending
tags: []
subject: Dermatology
topic: Histiocytoses
up: 304
---

# Benign Cephalic Histiocytosis

### Overview
Benign cephalic histiocytosis (BCH) is a rare, self-limiting form of non-Langerhans cell histiocytosis that primarily affects infants and young children. It belongs to a spectrum of disorders derived from the dermal dendritic cell.

### Epidemiology
- **Incidence**: A rare condition.
- **Demographics**: Affects boys and girls of all races equally.
- **Age of Onset**: Typically begins between **2 and 34 months of age** (with 50% of cases presenting between 5 and 12 months). It rarely presents up to 5 years of age.

### Clinical Features
- **Distribution**: 
  - The disease begins initially on the **head** in virtually all cases, specifically favoring the cheeks, eyelids, forehead, and ears.
  - Over time, lesions may spread to the neck and upper trunk, and less frequently, progress further caudad (downward).
- **Morphology**: 
  - Lesions are always multiple. They are often few in number (5–20) but can occasionally exceed 100.
  - They present as slightly raised, **reddish-yellow papules** measuring 2–4 mm in diameter.
  - Lesions may coalesce to give a **reticulate appearance**.
  - They tend to be **flatter** than those seen in [[juvenile xanthogranuloma]].
- **Symptoms**: The lesions are completely **asymptomatic**.
- **Systemic Involvement**: There is **no involvement** of the mucosa or internal viscera.

> [!warning] Diagram Alert
> Illustration showing the typical distribution of reddish-yellow papules on the face, forehead, and ears of an infant

### Course and Prognosis
- **Resolution**: BCH follows a benign course with **spontaneous involution** occurring over 2 to 8 years.
- **Sequelae**: As the lesions resolve, they typically leave behind **hyperpigmented macules**.
- **Disease Spectrum**: BCH is considered to lie along a continuous spectrum of dermal dendritic cell proliferations. Some cases of BCH have been observed to evolve into juvenile xanthogranulomas (JXGs), and rare patients have developed [[generalized eruptive histiocytoma]] years after the initial involution of BCH. 

### Histopathology and Immunohistochemistry
- **Histopathology**: Microscopic examination reveals a diffuse dermal infiltration of **monomorphous macrophages**.
- **Immunohistochemistry**: Staining is crucial to rule out other forms of histiocytosis.
  - **Positive**: CD68 and factor XIIIa.
  - **Negative**: [[Tumour Markers|S-100]] and CD1a.

### Differential Diagnosis
| Condition | Key Distinguishing Features |
| :--- | :--- |
| **Juvenile xanthogranuloma (JXG)** | Can be difficult to distinguish clinically and histologically. BCH lesions tend to be flatter and are more strictly localized to the head and neck. BCH may eventually evolve into JXG. |
| **[[Langerhans cell histiocytosis]] (LCH)** | Frequently features scaling, crusting, and systemic/bone involvement. Lesions will stain positive for S-100 and CD1a. |
| **Generalized eruptive histiocytoma** | Usually presents in young adulthood rather than infancy. Features widespread symmetric papules on the trunk and proximal extremities, sparing the face. |

*Mnemonic to remember BCH key features: **HEAD***
- **H**ead is the primary site (cheeks, forehead, ears, eyelids)
- **E**arly onset (2 to 34 months)
- **A**symptomatic and absence of visceral/mucosal involvement
- **D**isappears spontaneously (involutes over 2 to 8 years)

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
