---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 219
---

# Define Glycemic Index (GI) and classify foods based on GI with examples

### Definition of Glycemic Index (GI)

<u>**Glycemic Index (GI)**</u> of a food is defined as the area under the two-hour blood glucose response curve (AUC) following the ingestion of a fixed portion of a test carbohydrate (usually 50 grams), expressed as a proportion (%) of the AUC of a standard reference food (either pure glucose or white bread). 

In simpler terms, it measures how quickly and significantly a specific carbohydrate-containing food raises blood sugar levels. 

### Classification of Foods Based on GI 

Foods are classified into three categories based on their GI values. Foods with complex carbohydrates and high fiber generally have a lower GI because they slow down the release of sugar into the small intestine, resulting in a reduced peak and a prolonged rate of absorption. 

| **GI Category** | **GI Range** | **Examples** |
| :--- | :--- | :--- |
| **Low GI** | **≤ 55** | Most fruits and vegetables (e.g., spinach, cabbage, mushroom, apples, pears, oranges), whole grains, beans, lentils, pasta foods, pearled barley. *(Exceptions: Potatoes, watermelon, and sweet corn)* |
| **Medium GI** | **56 – 69** | Sucrose, brown rice, basmati rice. |
| **High GI** | **≥ 70** | Corn flakes, baked potatoes, white bread, candy bars, syrupy foods, some white rice varieties (e.g., jasmine rice). |

### Mnemonics to Remember GI Examples 🧠💡

*   **Low GI (≤ 55):** **F**at **W**alruses **B**urp **P**asta & **L**entils
    *   **F**ruits (most)
    *   **W**hole grains
    *   **B**eans
    *   **P**asta
    *   **L**entils
*   **Medium GI (56 – 69):** **S**weet **B**rown **B**ears
    *   **S**ucrose
    *   **B**rown rice
    *   **B**asmati rice
*   **High GI (≥ 70):** **C**razy **P**otatoes **W**ill **S**pike **J**uice
    *   **C**orn flakes
    *   **P**otatoes (baked)
    *   **W**hite bread
    *   **S**yrupy foods/candies
    *   **J**asmine rice

### Clinical Relevance 🏥

1.  **Management of Diabetes Mellitus:** Low GI foods are highly recommended for diabetic patients because they attenuate the glycemic and insulin response. Replacing high GI foods with low GI alternatives helps prevent sudden spikes in post-prandial blood sugar, making tight glycemic control achievable.
2.  **Prevention of Beta-Cell Exhaustion:** High GI foods (like refined sucrose) are rapidly split into hexoses and absorbed, causing a sudden, marked elevation in blood glucose. This hyperglycemic stress forces the beta cells of the islets of Langerhans to work significantly harder, eventually leading to cellular exhaustion and precipitating type 2 diabetes mellitus. 
3.  **Obesity Control:** High GI and energy-dense foods create a strong predisposition to obesity because they fail to provide prolonged satiety, driving excess caloric intake. Low GI foods keep individuals fuller for longer, directly aiding in weight management and the control of obesity.
4.  **Role of Dietary Fiber:** The inclusion of dietary fiber in the diet (e.g., unrefined cereals, whole pulses, fruits with skins intact) acts as a physical barrier that slows gastric emptying and carbohydrate digestion, effectively lowering the overall GI of the meal and protecting against atherosclerosis and colon cancer.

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
