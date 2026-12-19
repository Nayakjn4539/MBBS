---
status: pending
tags: []
subject: Dermatology
topic: Dermal Tumors
up: 267
---

# Neurothekeoma

A neurothekeoma is a benign intradermal tumor or subcutaneous tumor that is traditionally considered to be of nerve sheath origin. It is classically composed of cords and nests of large cells that are densely packed among collagen bundles in close proximity to small nerves. 

#### Subtypes of Neurothekeoma
Histologically, neurothekeomas are divided into distinct categories based on their cellularity and matrix characteristics. An intermediate (or mixed) variety is also recognized, showing overlapping features.

**1. Classic / Myxoid Variant (Nerve Sheath Myxoma)**
*   **Demographics:** Predominantly affects middle-age adults. 
*   **Gender:** Twice as common in women.
*   **Location:** Most frequently found on the head, neck, and upper extremities.
*   **Histopathology:** Characterized by islands of stellate and spindled cells embedded within a prominent mucinous matrix.

**2. Cellular Type (Cellular Neurothekeoma)**
*   **Demographics:** Typically occurs during childhood.
*   **Gender:** Strong female preponderance.
*   **Location:** Predilection for the head, neck, or shoulders.
*   **Pathogenesis Note:** It is currently unclear if the cellular type truly demonstrates actual nerve sheath differentiation, but it remains grouped with myxoid neurothekeomas for classification purposes.

> [!warning] Diagram Alert
> Histological comparison showing the myxoid variant with stellate cells in a mucinous matrix alongside the cellular variant with cords of large cells among collagen bundles

#### Subtype Comparison and Immunohistochemistry

A critical step in diagnosing a neurothekeoma is differentiating the myxoid variant from the cellular type utilizing [[immunohistochemistry]] stains. 

| Feature | Myxoid Variant (Nerve Sheath Myxoma) | Cellular Type (Cellular Neurothekeoma) |
| :--- | :--- | :--- |
| **Typical Age** | Middle-age adults | Childhood |
| **Common Sites** | Head, neck, upper extremities | Head, neck, shoulders |
| **Matrix** | Prominent mucinous (myxoid) matrix | Dense collagen bundles |
| **S-100 Protein** | Strongly **Positive** | **Negative** |
| **Other Biomarkers**| - | **Positive** for S-100A6, PGP9.5, MiTF, and NK1C3 |

> **Mnemonic for Cellular Neurothekeoma Markers:**
> Remember **SPiN M**e!
> *   **S** - S-100A6
> *   **P** - PGP9.5
> *   **N** - NK1C3
> *   **M** - MiTF
> *(Note: The cellular variant is notably S-100 negative, despite staining positive for the S-100A6 variant!)*

#### Clinical Behavior and Prognosis
*   **Benign Nature:** Overall, a neurothekeoma is considered a benign neoplasm.
*   **Atypical Features:** It is not uncommon to observe mitotic figures and nuclear atypia within these lesions. 
*   **Diagnostic Pitfalls:** Examples of the cellular type that exhibit a high mitotic rate and marked atypia can closely mimic malignant spindle cell tumors.
*   **Recurrence and Metastasis:** While atypical cellular variants have a significant rate of local recurrence, they are not currently known to possess any clear metastatic potential.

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
