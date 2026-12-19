---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 199
---

# Stearic Acid

### Chemical Identity and Structure
Stearic acid is a common and highly abundant Saturated fatty acid found in both animal and plant fats. It is characterized by a completely saturated, unbranched aliphatic chain terminating in a carboxyl group.

*   **Common Name:** Stearic acid
*   **Systematic Name:** n-Octadecanoic acid
*   **Numeric Designation:** 18:0 (indicating 18 carbon atoms and 0 double bonds)
*   **Chemical Formula:** $CH_3(CH_2)_{16}COOH$

> [!warning] Diagram Alert
> chemical structure of stearic acid showing a linear 18 carbon aliphatic chain with a terminal carboxyl group

### Physical Properties
Because it is a completely saturated, long-chain fatty acid, its hydrocarbon tails can pack closely together, resulting in distinct physical characteristics:
*   **Melting Point:** 69.6 °C. 
*   **State at Room Temperature:** Solid (waxy consistency).
*   **Solubility:** Highly hydrophobic and essentially insoluble in water, requiring transport via [[Lipoproteins]] or binding to [[Albumin|Serum albumin]] in the blood. 

### Biological Occurrence and Tissue Distribution
Stearic acid is one of the most abundant saturated fatty acids in humans, frequently esterified into complex lipids.
*   **[[Triglycerides]]:** Along with Palmitic acid (16:0) and Oleic acid (18:1), it is a major constituent of human body fat, making up approximately 5% of adipose tissue stores.
*   **[[Sphingomyelin]]:** While the myelin sheath contains sphingomyelin rich in longer chain acids (like lignoceric acid and nervonic acid), the sphingomyelin found in the gray matter of the brain contains primarily stearic acid.
*   **[[Phospholipids]]:** Commonly esterified at the sn-1 position of [[glycerophospholipids]] (such as [[Phosphatidylcholine]]) in cell membranes.

### Dietary and Clinical Significance
Unlike other saturated fats, stearic acid has a unique metabolic and clinical profile regarding cardiovascular risk.

*   **Cholesterol Impact:** While saturated fatty acids with 14 carbons (Myristic acid) and 16 carbons (Palmitic acid) are highly potent in raising plasma [[Cholesterol]] levels, stearic acid has little to no effect on increasing blood cholesterol. 
*   **Dietary Sources:** It is found abundantly in animal fats and certain plant products, famously in cocoa butter (chocolate). 

### Metabolism 
Like other long-chain fatty acids, stearic acid serves as a major energy source and a precursor for other lipids.
*   **Desaturation:** In the body, stearic acid can be enzymatically desaturated by a mixed-function oxidase (stearoyl-CoA desaturase) to form the monounsaturated Oleic acid (18:1 $\Delta^9$).
*   **Beta-Oxidation:** During fasting or high energy demand, stearic acid is transported into the [[mitochondria]] via the Carnitine shuttle. It undergoes 8 cycles of [[Beta-oxidation]] to yield 9 molecules of Acetyl-CoA, generating a massive amount of ATP.

### Summary of Key Features

| Feature | Description |
| :--- | :--- |
| **Chain Length** | 18 Carbons |
| **Degree of Unsaturation** | 0 (Fully Saturated) |
| **Systematic Name** | n-Octadecanoic acid |
| **Melting Point** | 69.6 °C |
| **Major Metabolic Product** | Oleic acid (via desaturation) |
| **Effect on LDL/Cholesterol** | Neutral (Does not significantly raise levels) |

**Mnemonic to remember common saturated fatty acids by length:**
**L**et **M**e **P**lease **S**leep!
*   **L**auric (12:0)
*   **M**yristic (14:0)
*   **P**almitic (16:0)
*   **S**tearic (18:0)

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
