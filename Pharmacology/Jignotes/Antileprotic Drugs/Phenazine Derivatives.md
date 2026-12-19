---
status: pending
tags: []
subject: Pharmacology
topic: Antileprotic Drugs
up: 1051
---

# Phenazine Derivatives

### Phenazine Derivatives in Antileprotic Therapy

#### Prototype Drug
*   **[[Clofazimine]]** is the prototypical and clinically most significant pharmacological agent in the class of **phenazine derivatives**.

#### Clinical Utility and Indications
*   **First-Line Antileprotic:** Clofazimine is classified as a first-line drug for the treatment of **[[Leprosy]]** (also known as **Hansen's disease**).
*   **[[Multidrug Therapy]] (MDT):** It is an essential, core component of the standard MDT regimen.
    *   It is co-administered with **[[Rifampin]]** (the most cidal antileprosy agent) and **[[Dapsone]]** to ensure complete eradication of the pathogen and prevent the emergence of drug resistance.
    *   This triple-drug combination is typically administered over a prolonged period (e.g., a standard one-year course for multibacillary leprosy) to achieve a clinical cure and prevent disease relapse.
*   **Alternative Uses:** It is occasionally grouped with drugs utilized for **[[Tuberculosis]]** management; however, its efficacy against **[[Mycobacterium tuberculosis]]** infections is currently considered doubtful or unproven.

> [!warning] Diagram Alert
> Flowchart depicting the standard Multidrug Therapy (MDT) regimen components for Leprosy, showing the combination of Rifampin, Dapsone, and Clofazimine

#### Adverse Effects
The adverse effect profile of Clofazimine is highly characteristic and frequently tested. Major side effects include:
*   **Skin pigmentation:** The drug deposits in tissues and causes a noticeable discoloration of the skin, typically presenting as a red-brown to blackish pigmentation. 
*   **[[Ichthyosis]]:** Patients frequently develop excessively dry, rough, and scaly skin that resembles fish scales.

#### High-Yield Summary Table

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Phenazine derivatives |
| **Prototype Drug** | Clofazimine |
| **Primary Indication** | Leprosy (used in a fixed MDT regimen alongside Rifampin and Dapsone) |
| **Key Toxicities** | Skin pigmentation, Ichthyosis |

**Mnemonic**
To easily remember the unique side effects of the prototype phenazine derivative:
**C**lofazimine causes **C**olor changes (**Skin pigmentation**) and **C**racked, scaly skin (**Ichthyosis**).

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
