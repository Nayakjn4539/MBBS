---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 395
---

# Discuss about inclusion of WHOLE CEREALS in diet

### **Nutritional Profile of Whole Cereals**
*   **Energy**: Cereals form the staple food and provide **70-80% of daily energy intake** in typical Indian diets. They provide about 350 kcal per 100 grams.
*   **Carbohydrates**: They are an excellent source of complex carbohydrates (starch), which act as the primary fuel for the body.
*   **Proteins**: Because they are consumed in large quantities, cereals contribute **more than 50% of the daily protein intake**. The protein content generally varies from 6% to 12%.
*   **Vitamins**: Whole cereals are rich sources of **B-group vitamins**, especially Thiamine (Vitamin B1), Riboflavin (Vitamin B2), and Niacin (Vitamin B3). 
*   **Minerals**: They contain significant amounts of calcium, phosphorus, and iron.

### **Why Whole Cereals over Refined Cereals?**
The commercial milling process strips the grain of its outer aleurone layer and germ, leading to a massive loss of essential nutrients.
*   Refined flours (like *maida*) and polished white rice lose up to **15% of protein, 75% of thiamine, and 60% of riboflavin and niacin**.
*   Therefore, **whole wheat flour (*atta*)**, under-milled rice, or parboiled rice are nutritionally vastly superior to highly polished/refined grains.

### **Health Benefits of Whole Cereals**
Whole cereals are excellent sources of **Dietary Fibre** (Non-Starch Polysaccharides or NSP), providing both insoluble and soluble fibers.
*   **Relieves Constipation**: Insoluble fiber increases fecal bulk, water-holding capacity, and decreases bowel transit time.
*   **Prevents Bowel Diseases**: Reduces the risk of diverticulosis and colon cancer.
*   **Attenuates Blood Glucose**: Soluble fibers slow down gastric emptying and flatten the glucose tolerance curve, aiding in **Diabetes management**.
*   **Lowers Cholesterol**: Fiber binds to bile salts, preventing their reabsorption, thus reducing serum cholesterol and the risk of **Coronary Heart Disease (CHD)**.
*   **Controls Obesity**: Adds bulk to the diet, contributing to early satiety and weight reduction.

### **Nutritional Drawbacks & Solutions**
While whole cereals are highly nutritious, they have some inherent nutritional limitations that can be easily overcome:

#### **1. Poor Protein Quality (Limiting Amino Acids)**
*   Cereal proteins are **biologically incomplete** as they are deficient in essential amino acids, namely **Lysine and Threonine**.
*   **Solution (*Supplementary Action of Proteins*)**: Pulses are rich in Lysine but deficient in Methionine. Eating a mixed diet of cereals and pulses (e.g., *Rice and Dal* or *Roti and Dal*) complements the amino acid profile, providing a high-grade protein comparable to animal protein.

#### **2. Presence of Anti-Nutritional Factors**
*   Whole cereals (especially the bran) contain **Phytic acid**.
*   Phytates bind to dietary **Calcium and Iron**, forming insoluble complexes (calcium phytate and iron phytate), drastically reducing their bioavailability and absorption in the gut.
*   **Solution**: Yeast fermentation (e.g., in bread making) destroys phytic acid via the enzyme phytase. Sprouting, soaking, and parboiling also reduce phytate content.

---

### **Summary Table: Cereals vs. Pulses**

| Nutrient / Property | Whole Cereals | Pulses |
| :--- | :--- | :--- |
| **Protein Quantity** | 6 - 12% | 20 - 25% |
| **Limiting Amino Acid(s)** | **Lysine & Threonine** | **Methionine & Cysteine** |
| **Rich Amino Acid** | Methionine | Lysine |
| **Major Dietary Contribution** | Energy (Starch) | Protein (Poor man's meat) |

---

### **Mnemonic**
To easily remember the limiting amino acids in Cereals and Pulses:
👉 **"Cereals Lack Thrills, Pulses Miss Cysteine"**
*   **Cereals**: **L**ack (**L**ysine), **Thrills** (**Thr**eonine)
*   **Pulses**: **M**iss (**M**ethionine), **Cysteine**

---

### **Clinical Relevance**
*   **Beriberi Prevention**: Populations subsisting mainly on highly polished white rice are highly prone to **Beriberi** (Thiamine deficiency). Promoting whole grains, under-milled, or parboiled rice prevents this entirely.
*   **Pellagra Risk**: People whose staple diet is exclusively maize or *jowar* (sorghum) are at high risk of **Pellagra** (Niacin deficiency). This is because maize is deficient in Tryptophan (the precursor to niacin) and *jowar* contains excess Leucine, which interferes with the endogenous conversion of Tryptophan to Niacin.

> [!warning] Diagram Alert
> Flowchart illustrating the supplementary action of proteins when cereals and pulses are combined to form a complete and biologically balanced amino acid profile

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
