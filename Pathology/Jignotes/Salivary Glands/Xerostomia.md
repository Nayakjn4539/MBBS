---
status: pending
tags: []
subject: Pathology
topic: Salivary Glands
up: 557
---

# Xerostomia

### Definition
Decreased flow of saliva from the salivary glands is clinically termed as xerostomia. It is a manifestation of underlying systemic, autoimmune, or pharmacological disturbances rather than a standalone disease. 

> [!warning] Diagram Alert
> flowchart showing the various etiologies leading to decreased salivary flow and the resulting clinical manifestations of xerostomia

### Aetiology and Causes
The pathogenesis of xerostomia involves the functional impairment or physical destruction of the salivary glands. The prominent causes can be broadly categorized as follows:

*   **Autoimmune and Inflammatory Conditions:**
    *   Sjögren's syndrome.
    *   Mikulicz’s syndrome.
    *   [[Sarcoidosis]].
*   **Infectious Causes:**
    *   Mumps parotitis.
*   **Pharmacological (Drug-Induced):**
    *   Antihistamines.
    *   [[Antihypertensives]].
    *   Antidepressants.
*   **Systemic and Nutritional Disorders:**
    *   [[Metabolic Acidosis|Dehydration]].
    *   Megaloblastic anaemia.

#### Mnemonic to remember the causes of Xerostomia: **MAD DAMS**
*   **M** - Mumps parotitis / Mikulicz’s syndrome / Megaloblastic anaemia
*   **A** - Antidepressants, Antihistamines, Antihypertensives
*   **D** - Dehydration
*   **D** - *Dry eyes and Dry mouth* (Triad of Sjögren's syndrome)
*   **A** - *Autoimmune* conditions
*   **M** - *Medications*
*   **S** - Sarcoidosis

---

### Important Syndromic Associations

| Syndrome / Condition | Key Pathological Features |
| :--- | :--- |
| **Sjögren's syndrome** | Characterized by a classic triad of dry eyes (keratoconjunctivitis sicca), dry mouth (xerostomia), and [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]. |
| **Mikulicz’s syndrome** | Presents as a combination of inflammatory enlargement of the salivary glands and lacrimal glands, invariably accompanied by xerostomia. |

---

### Clinical Manifestations
The lack of adequate saliva severely compromises oral health and normal upper gastrointestinal tract functions. Patients with xerostomia classically present with the following symptoms:
1.  **Mucosal Changes:** Profound dryness of the buccal mucosa.
2.  **Structural Damage:** Development of cracks and fissures in the mouth and oral mucosa.
3.  **Mechanical Difficulties:** Marked difficulty in chewing and swallowing solid foods (dysphagia) due to the lack of adequate lubrication.
4.  **Sensory Alterations:** A noticeable decrease in taste sensation (hypogeusia).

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
