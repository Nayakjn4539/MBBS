---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 459
---

# Sezary Syndrome

### **Definition and Pathogenesis**
*   **[[Sézary syndrome]]** is a rare and highly aggressive variant of **cutaneous T-cell lymphoma**.
*   It represents the leukemic phase of **[[mycosis fungoides]]**, which arises from a neoplastic proliferation of mature **CD4+ T cells**.
*   Initially, the malignant **[[T cells]]** infiltrate the skin, producing localized rashes, plaques, and nodules. When these neoplastic cells disseminate and spread to involve the systemic circulation, the condition is termed **Sézary syndrome**.

### **Clinical Features**
The disease is classically defined by a diagnostic triad:
1.  **Widespread exfoliative erythroderma**: Characterized by severe, diffuse reddening and scaling of the entire skin surface.
2.  **Generalized lymphadenopathy**: Diffuse enlargement of the **[[lymph nodes]]**.
3.  **Presence of Sézary cells**: These characteristic malignant lymphocytes are found infiltrating the **skin**, **lymph nodes**, and the **[[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]]**.

### **Morphology and Histopathology**
*   **[[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral Blood Smear]]**: Reveals the pathognomonic **Sézary cells**. These are atypical **[[lymphocytes]]** exhibiting distinctively folded, convoluted, or **cerebriform nuclei** (resembling the convoluted surface of the brain).
*   **Skin Involvement**: Neoplastic **CD4+ T cells** characteristically infiltrate the epidermis (a feature known as *epidermotropism*). The focal collections or aggregates of these malignant cells within the epidermis are classically referred to as **Pautrier microabscesses**.

> [!warning] Diagram Alert
> peripheral blood smear showing a sezary cell with its characteristic cerebriform or brain-like convoluted nucleus

### **Immunophenotype**
The neoplastic cells originate from mature **[[T lymphocytes]]** and express pan-T-cell markers. The characteristic immunophenotypic profile includes:
*   **Positive markers**: **CD2**, **CD3**, **CD4** (helper T-cell marker), and **CD5**.

### **Prognosis**
*   The clinical course and survival heavily depend on the stage of the disease. Patients in the early *erythrodermic phase* (patch or plaque stage) of **mycosis fungoides** may survive for many years.
*   However, once the disease progresses to the tumor phase, develops visceral involvement, or disseminates into the blood to manifest as **Sézary syndrome**, the prognosis becomes extremely poor. The average survival for patients with **Sézary syndrome** is generally limited to **1 to 3 years**.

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
