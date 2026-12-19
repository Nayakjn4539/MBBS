---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 406
---

# Limiting amino acid

### **Limiting Amino Acids**

The essential amino acid that is most deficient in a specific dietary protein compared to a reference protein (usually egg protein) is known as the **<u>limiting amino acid</u>**. Because it is present in the lowest quantity relative to the body's needs, it restricts the extent to which the protein can be utilized by the body for tissue synthesis.

#### **Common Foods and Their Limiting Amino Acids**

| Food Item | Limiting Amino Acid(s) |
| :--- | :--- |
| **Cereals** (e.g., Wheat, Rice) | Threonine and Lysine |
| **Pulses** (Legumes) | Methionine and Cysteine |
| **Maize** (Corn) | Tryptophan and Lysine |
| **Soyabean** | Methionine |

#### **Fun Mnemonics to Remember**
To easily remember which foods lack which amino acids, use these funny phrases:

*   **C**ereals ➔ **L**ysine & **T**hreonine 
    *(Mnemonic: "**<u>C</u>**ats **<u>L</u>**ike **<u>T</u>**homas")*
*   **P**ulses ➔ **M**ethionine & **C**ysteine 
    *(Mnemonic: "**<u>P</u>**olice **<u>M</u>**ust **<u>C</u>**atch")*
*   **M**aize ➔ **T**ryptophan & **L**ysine 
    *(Mnemonic: "**<u>M</u>**y **<u>T</u>**eacher **<u>L</u>**ied")*
*   **S**oyabean ➔ **M**ethionine 
    *(Mnemonic: "**<u>S</u>**uper **<u>M</u>**ario")*

#### **Supplementary Action of Proteins**
1. **The Concept:** No single plant-based food contains all essential amino acids in the correct proportions. However, when two or more vegetarian foods are consumed together, the deficiency of one is compensated by the other. This is known as the **<u>supplementary action of proteins</u>**. 
2. **The Classic Example:** The traditional Indian diet of *Cereals + Pulses* (e.g., Rice and Dal). Cereals are deficient in Lysine but rich in Methionine, whereas pulses are deficient in Methionine but rich in Lysine. Eating them together provides a complete, high-quality amino acid profile comparable to animal protein. 

#### **Amino Acid Score**
To mathematically assess the quality of a protein based on its limiting amino acid, we use the Amino Acid Score:
**Amino Acid Score** = *(mg of limiting amino acid in 1g of test protein / mg of the same amino acid in 1g of reference protein) × 100*.

#### **Clinical Relevance: Maize Diets and Pellagra**
*   **The Pathophysiology:** Maize is naturally deficient in the limiting amino acid **Tryptophan** and contains an unusually high amount of **Leucine**. 
*   **The Disease:** The human body converts tryptophan into Niacin (Vitamin B3), where *60 mg of Tryptophan = 1 mg of Niacin*. The dual insult of tryptophan deficiency and excess leucine interfering with this conversion leads to **<u>Pellagra</u>**.
*   **Clinical Picture:** Pellagra is famously characterized by the **4 D's**: **D**iarrhoea, **D**ermatitis (*Casal's necklace* on sun-exposed areas), **D**ementia, and eventually **D**eath.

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
