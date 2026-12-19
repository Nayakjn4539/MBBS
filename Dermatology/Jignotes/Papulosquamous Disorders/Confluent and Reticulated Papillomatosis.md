---
status: pending
tags: []
subject: Dermatology
topic: Papulosquamous Disorders
up: 30
---

# Confluent and Reticulated Papillomatosis

**Confluent and reticulated papillomatosis** is a rare papulosquamous disorder, also classically known as **Gougerot and Carteaud syndrome**. 

#### **Clinical Features**
The clinical presentation of this disorder is highly characteristic in its distribution and morphology:
*   **Site of Onset:** The eruption typically begins on the **intermammary area** (between the breasts) and the **upper lateral trunk**.
*   **Progression:** From the initial sites, the lesions slowly spread to involve the remainder of the **trunk**.
*   **Morphology:** The primary lesions present as slightly scaly **macules**.
*   **Color Variations:** The appearance often varies based on the patient's underlying skin tone:
    *   *White patients:* Lesions can range from skin-colored to faintly erythematous or hyperpigmented.
    *   *Pigmented patients:* Lesions usually show distinct **hyperpigmentation**.
    *   *Variant:* A specific nonpigmenting form characterized by fine, **white scale** has also been described.
*   **Symptoms:** The lesions may be completely asymptomatic, or patients may experience severe **pruritus** (itching).

> [!warning] Diagram Alert
> Clinical photograph illustrating hyperpigmented, slightly scaly macules coalescing into a reticulated pattern on the intermammary chest and upper trunk

#### **Etiology and Associations**
While the exact pathogenesis is not entirely understood, several important associations have been identified:
*   **Microbiology:** An **actinomycete** bacterium, specifically named **Dietzia papillomatosis**, has been successfully isolated from the lesional skin of affected patients.
*   **Genetics:** **Familial cases** have been reported, suggesting a potential genetic susceptibility.
*   **Systemic Associations:** Isolated cases have been documented in association with systemic conditions such as **[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]** and **15q tetrasomy syndrome**.

#### **Summary of Key Features**

| Clinical Aspect | Characteristic Findings |
| :--- | :--- |
| **Primary Lesion** | Slightly scaly **macules** |
| **Initial Location** | **Intermammary trunk**, **upper lateral trunk** |
| **Associated Organism** | ***Dietzia papillomatosis*** |
| **Associated Conditions** | **Hypothyroidism**, **15q tetrasomy syndrome** |

#### **Mnemonic for Quick Recall**
Remember **"CARP"** to recall the high-yield facts:
*   **C** - **C**hest onset (**intermammary area**)
*   **A** - **A**ctinomycete (*Dietzia papillomatosis*)
*   **R** - **R**eticulated and slightly scaly **macules**
*   **P** - **P**igmented (often hyperpigmented) / **P**ruritus (can have severe itching)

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
