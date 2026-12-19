---
status: pending
tags: []
subject: Ophthalmology
topic: Diseases Of Orbit
up: 226
---


# Orbital Lymphangioma

### Overview
Orbital lymphangioma is a rare, benign, vascular tumor of the orbit. Unlike capillary hemangioma which is common in infants, or cavernous hemangioma which is common in adults, lymphangiomas present with specific clinical characteristics related to their lymphatic vascular nature.

### Classification
It falls under the category of **Vascular Tumors** of the orbit.
*   **Primary Benign Tumors:** Along with haemangiomas.

### Etiology and Pathogenesis
*   **Origin:** It is a developmental anomaly of the lymphatic system.
*   **Structural characteristics:** It consists of vascular spaces.
*   **Pathophysiology of Acute Presentation:** The tumor often enlarges **suddenly** because of **spontaneous hemorrhage** within the vascular spaces. This bleeding leads to the formation of blood-filled cysts known as **"Chocolate Cysts"**.

### Clinical Features
The presentation can vary based on location (conjunctival vs. orbital) and the presence of hemorrhage.

#### 1. General Presentation
*   **Age:** Typically presents in a **young person**.
*   **Onset:** Usually presents as a **slowly progressive proptosis**.

#### 2. Acute Presentation ("Chocolate Cyst")
*   Sudden worsening of [[proptosis]].
*    caused by spontaneous bleeding into the tumor spaces.
*   These blood-filled cysts are termed Chocolate cysts.
*   These cysts may regress spontaneously over time.

#### 3. Intermittent Proptosis
*   Orbital lymphangioma is a known cause of **intermittent proptosis**.
*   **Precipitating Factors:**
    *   The proptosis may increase with **Upper Respiratory Tract Infection (URTI)**.
    *   It may increase on bending forward or Valsalva maneuver (similar to orbital varices).

#### 4. Conjunctival Lymphangioma
*   **Appearance:** Rare, solitary **multilocular cyst**.
*   **Location:** Bulbar conjunctiva.
*   **Lymphangiectasis:** Characterized by a row of small cysts due to dilatation of lymph spaces.

### Diagnosis
*   **Clinical Examination:** History of intermittent proptosis associated with URTI or sudden onset proptosis (hemorrhage) in a young patient.
*   **Imaging:**
    *   **Ultrasound (B-scan):** Useful to differentiate solid vs cystic lesions.
    *   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]]:** Can delineate the cystic spaces and fluid levels (hemorrhage).

### Clinical Implications
*   **Differential Diagnosis:** Must be distinguished from Orbital Varices (which also cause intermittent proptosis) and Capillary Hemangioma (common in children).
*   **Prognosis:** The condition can be difficult to manage due to its infiltrative nature, but the hemorrhagic cysts ("chocolate cysts") often show **spontaneous regression**.

### Summary Table: Vascular Tumors of Orbit

| Feature | Capillary Hemangioma | Cavernous Hemangioma | Orbital Lymphangioma |
| :--- | :--- | :--- | :--- |
| **Age Group** | Infants (Birth/1st month) | Adults (2nd-4th decade) | Young persons |
| **Course** | Rapid growth $\rightarrow$ Regression | Slowly progressive | Slowly progressive with sudden enlargement |
| **Key Feature** | Strawberry nevus; increases on crying | Encapsulated; intraconal | **Chocolate cysts**; worsens with URTI, |
| **Proptosis** | Variable | Axial (usually) | Intermittent or sudden |

> [!warning] Diagram Alert
> Cross-section of the orbit showing a multi-loculated cystic mass with fluid levels indicating hemorrhage (Chocolate cyst)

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
