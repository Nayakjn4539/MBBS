---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 401
---

# New Protein utilization

### **Net Protein Utilization (NPU)**

**Net Protein Utilization (NPU)** is defined as the proportion of ingested protein that is retained in the body under specified conditions for the maintenance and/or growth of tissues. 

It provides a *more complete expression of protein quality* than the simple amino acid score and is widely considered the **best indicator of protein quality** for recommending dietary protein requirements in a community.

#### **Formulae for Calculation**
There are two primary ways to calculate NPU:

**1. Based on Nitrogen Retention:**
NPU = (Nitrogen retained by the body / Nitrogen intake) × 100
*(Note: In calculating protein quality, **1 gram of dietary protein is assumed to be equivalent to 6.25 grams of nitrogen**)*.

**2. Based on Digestibility and Biological Value:**
NPU = (Biological Value × Digestibility Coefficient) / 100

> [!warning] Diagram Alert
> Flowchart showing the calculation of Net Protein Utilization from Nitrogen Intake, depicting how Biological Value and Digestibility Coefficient merge to form the final NPU

#### **Key Epidemiological Facts**
*   **Inverse Relationship with Requirement:** The daily dietary protein requirement varies inversely with the NPU of the consumed protein. If the NPU of a diet is low, the body's protein requirement is high, and vice versa.
*   **Indian Diets:** The NPU of the predominantly vegetarian Indian diet varies between **50 and 80**.
*   **Reference Protein:** Egg protein has all the nine essential amino acids in the right proportions. Its NPU is 96, but since it is considered the "Reference Protein", its quality is taken as 100 for comparison against other foods.

#### **NPU of Selected Food Items**
The table below highlights the NPU of commonly consumed foods:

| Food Item | Net Protein Utilization (NPU) |
| :--- | :--- |
| **Egg (Hen)** | **96** (Highest) |
| Milk (Cow) | 81 |
| Meat | 79 |
| Fish | 77 |
| Rice | 65 |
| Soyabean | 55 |
| Wheat | 51 |
| Groundnut / Pulses | 45–50 |

---

#### **Mnemonic to Remember NPU Rankings**
To remember the sequence of foods from highest NPU to lowest NPU:
**E**very **M**orning **M**y **F**at **R**at **S**teals **W**hite **P**eanuts.
*   **E**gg (96)
*   **M**ilk (81)
*   **M**eat (79)
*   **F**ish (77)
*   **R**ice (65)
*   **S**oyabean (55)
*   **W**heat (51)
*   **P**ulses/Peanuts (45-50)

---

#### **Clinical and Public Health Relevance**
*   **Combating Protein-Energy Malnutrition (PEM):** Understanding NPU is highly relevant in treating and rehabilitating children with severe acute malnutrition (Kwashiorkor and Marasmus). Diets at Nutritional Rehabilitation Centres are specifically engineered using high-NPU foods (like milk and eggs) to ensure maximum nitrogen retention for catch-up growth. 
*   **Supplementary Action of Proteins:** Because the NPU of plant-based foods (like wheat and pulses) is relatively low individually, doctors and nutritionists advise combining them (e.g., eating cereal and pulses together). This mutually makes up for their limiting amino acids (cereals lack lysine, pulses lack methionine), dramatically increasing the overall NPU and Biological Value of the meal.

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
