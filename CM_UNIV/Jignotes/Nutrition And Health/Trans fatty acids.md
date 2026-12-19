---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 408
---

# Trans fatty acids

# **<u>Trans Fatty Acids (TFAs)</u>**

**Trans-fatty acids** are geometrical isomers of *Cis*-unsaturated fatty acids that adopt a configuration similar to saturated fatty acids. In a *cis* configuration, the hydrogen atoms attached to the carbon double bonds are on the same side, whereas in a *trans* configuration, the hydrogen atoms are located on opposite sides.

### **1. Formation and Production**
*   **Partial Hydrogenation:** They are primarily created during the industrial process of partial hydrogenation of polyunsaturated fatty acids (PUFAs). This process is used to solidify liquid oils and increase their shelf-life, but it removes the critical double bonds found in essential fatty acids.
*   **Thermal Oxidation:** Trans fatty acid formation also occurs naturally when cooking oil is subjected to repeated, high-temperature heating, such as when the same oil is used over and over again for deep frying.

### **2. Dietary Sources**
TFAs can be classified into natural and artificial sources, though artificial sources pose the greatest threat to public health.

| **Category** | **Common Food Sources** |
| :--- | :--- |
| **Artificial / Industrial Sources** | Partially hydrogenated vegetable oils (PHVO), Vanaspati (vegetable ghee), margarine. |
| **Processed & Junk Foods** | Deep-fried fast foods, cake mixes, energy bars, chips, crackers, whipped toppings, packaged cookies, candy, doughnuts, pies, and pastries. |
| **Natural Sources** | Animal foods such as butter, ghee, whole milk cream, fatty cheese, and fatty meats naturally contain small amounts of trans-fatty acids. |

> [!warning] Diagram Alert
> Chemical structure comparison showing Cis-fatty acid (hydrogen atoms on the same side) vs. Trans-fatty acid (hydrogen atoms on opposite sides)

### **3. <u>Clinical Relevance & Health Hazards</u>**
Trans fatty acids are considered one of the most dangerous types of dietary fats due to their profound negative impact on cardiovascular health. It takes years for trans fatty acids to be fully flushed from the human body. 

*   **Atherogenic Lipid Profile:** Metabolic studies demonstrate that TFAs render the plasma lipid profile *even more atherogenic than saturated fatty acids*. 
*   **Lipid Imbalance:** They uniquely disrupt blood lipids by not only **elevating LDL ("bad") cholesterol** but also by **decreasing HDL ("good") cholesterol**.
*   **Coronary Heart Disease (CHD):** By replacing saturated fatty acids with trans-fatty acids, the total/HDL cholesterol ratio significantly increases. This dramatically increases CHD risk factors and fatal CHD events.

### **4. Recommended Dietary Allowances & Guidelines**
*   **Strict Limitation:** The World Health Organization (WHO) and dietary guidelines strongly recommend that the intake of trans-fatty acids should be limited to **less than 1% of total daily energy intake**.
*   **Cooking Practices:** Avoid the use of partially hydrogenated vegetable oils (PHVO) as a medium for cooking or frying.

---

### **💡 Mnemonic to Remember the Evils of Trans Fats**
Remember the word **T-R-A-N-S** to quickly recall why they are so dangerous:

*   **T** — **T**akes years to be flushed from the body.
*   **R** — **R**aises LDL (Bad Cholesterol).
*   **A** — **A**therogenic profile is worsened (even more than saturated fats!).
*   **N** — **N**eutralizes/Lowers HDL (Good Cholesterol).
*   **S** — **S**tay strictly below **1%** of total energy intake.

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
