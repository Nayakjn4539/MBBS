---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 404
---

# Define Glycemic Index (GI) and classify foods based on GI with examples 1

### **<u>Definition of Glycemic Index (GI)</u>**

**Glycemic Index (GI)** is defined as the area under the two-hour blood glucose response curve (AUC) following the ingestion of a fixed portion of a test carbohydrate (*usually 50 g*) expressed as a *proportion (percentage)* of the AUC of a standard reference food (*either pure glucose or white bread*). 

> [!warning] Diagram Alert
> A line graph comparing the 2-hour blood glucose response curves (AUC) of a Low GI food demonstrating a flat, prolonged curve versus a High GI food demonstrating a sharp, high peak

### **<u>Classification of Foods Based on Glycemic Index</u>**

Foods are classified into three main categories based on their GI values. Foods with lower GI values favor the slow release of sugar into the small intestine and its gradual absorption into the blood, whereas high GI foods contain readily digestible and absorbable sugars.

| **GI Category** | **GI Value Range** | **Examples of Foods** |
| :--- | :--- | :--- |
| **Low GI** | $\le$ 55 | Most fruits and vegetables (*except potatoes, watermelon, and sweet corn*), whole grains, pasta foods, beans, lentils. |
| **Medium GI** | 56 – 69 | Sucrose, basmati rice, brown rice. |
| **High GI** | $\ge$ 70 | Corn flakes, baked potato, some white rice varieties (*e.g., jasmine rice*), white bread, candy bars, syrupy foods. |

### **<u>Mnemonics to Remember GI Examples</u>**

**For Low GI Examples ($\le$ 55):**
"*<u>F</u>at <u>V</u>ampires <u>B</u>ite <u>L</u>ittle <u>P</u>enguins*"
*   **F**ruits (most)
*   **V**egetables (most)
*   **B**eans
*   **L**entils
*   **P**asta

**For High GI Examples ($\ge$ 70):**
"*<u>C</u>razy <u>B</u>ears <u>W</u>ant <u>S</u>weet <u>C</u>andies*"
*   **C**orn flakes
*   **B**aked potato
*   **W**hite bread
*   **S**yrupy foods
*   **C**andy bars

### **<u>Clinical Relevance</u>**

*   **Diabetes Management:** The GI concept has immense practical utility in the medical nutrition therapy of patients with *Diabetes Mellitus*. Recommending low GI foods helps prevent sudden, sharp spikes in post-prandial blood glucose and insulin levels, reducing the workload on pancreatic beta cells.
*   **Obesity Control:** Diets emphasizing low GI foods prolong the rate of digestion and absorption, providing a feeling of prolonged satiety and delayed hunger. This is highly beneficial for *weight reduction and obesity control*.
*   **Cardiovascular Health:** Replacing high GI, refined carbohydrates with low GI, complex carbohydrates reduces cardiovascular risk profiles by favorably affecting lipid metabolism and preventing insulin resistance syndrome.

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
