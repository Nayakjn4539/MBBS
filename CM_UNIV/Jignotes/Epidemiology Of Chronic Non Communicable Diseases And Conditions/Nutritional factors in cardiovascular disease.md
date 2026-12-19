---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 214
---

# Nutritional factors in cardiovascular disease

### Nutritional Factors in Cardiovascular Disease (CVD)

Diet and nutrition play a paramount role in the onset, progression, and prevention of cardiovascular diseases (CVD), particularly Coronary Heart Disease (CHD) and hypertension. An epidemiological triangular relationship is well-established between habitual diet, blood cholesterol-lipoprotein levels, and CHD.

#### 1. Dietary Fats and Lipids
The quantity and quality of dietary fat are the most significant nutritional determinants of cardiovascular health.
*   **Saturated Fatty Acids (SFAs):** Found primarily in animal fats (butter, ghee) and select plant oils (coconut, palm oil). SFAs increase total serum cholesterol and low-density lipoprotein (LDL) levels, directly accelerating atherogenesis.
*   **Polyunsaturated Fatty Acids (PUFAs):** Include essential fatty acids like *Linoleic acid* (n-6) and *Alpha-linolenic acid* (n-3). PUFAs are protective; they lower LDL cholesterol and increase high-density lipoprotein (HDL) cholesterol. 
    *   *Cardioprotective Mechanism:* Linoleic acid is a precursor to arachidonic acid, which metabolizes in the vascular endothelium to form **prostacyclin**. Prostacyclin locally inhibits platelet aggregation and prevents intravascular thrombus formation, opposing the action of thromboxanes.
*   **Monounsaturated Fatty Acids (MUFAs):** Oleic acid (found in groundnut, mustard, and olive oil) reduces LDL cholesterol without lowering the cardioprotective HDL cholesterol.
*   **Trans-Fatty Acids (TFAs):** Formed during the partial hydrogenation of liquid vegetable oils (e.g., *Vanaspati*). They are highly atherogenic as they simultaneously elevate LDL cholesterol and decrease HDL cholesterol.

#### 2. Dietary Carbohydrates and Fiber
*   **Complex Carbohydrates:** Populations consuming high-complex-carbohydrate diets have the lowest rates of CHD. 
*   **Dietary Fiber:** Exerts a strong protective effect. Soluble fibers (like gums and pectins found in fruits and legumes) bind to bile salts in the intestine, preventing their reabsorption and effectively lowering serum cholesterol levels. Fiber also delays glucose absorption, attenuating insulin spikes.
*   **Refined Sugars:** High intake of sucrose contributes to obesity and hypertriglyceridemia (elevated VLDL), compounding cardiovascular risk.

#### 3. Minerals: Sodium and Potassium
*   **Sodium (Salt):** There is a strong, consistent correlation between high dietary sodium intake and the incidence of hypertension. A high salt intake (>7-8 g/day) directly raises blood pressure, while primitive societies ingesting <60 mmol/day exhibit virtually no hypertension.
*   **Potassium:** Dietary potassium acts as a natural antagonist to sodium's biological effects, promoting vasodilation and helping lower blood pressure. An ideal dietary Sodium:Potassium ratio is 1:1.

#### 4. Alcohol Consumption
*   High alcohol intake (> 75 grams/day) is an independent risk factor for both hypertension and overall cardiovascular mortality. It also promotes obesity and dyslipidemia.

---

### The "Prudent Diet" (WHO Dietary Goals)
To prevent the epidemic of CVDs, the WHO Expert Committee recommends specific dietary goals, often termed the **"Prudent Diet"**.

| Nutritional Component | Recommended Dietary Goal |
| :--- | :--- |
| **Total Dietary Fat** | 15 – 30% of total daily energy intake, |
| **Saturated Fats (SFAs)** | < 10% of total energy intake, |
| **PUFAs** | 6 – 10% of total energy intake |
| **Trans-Fatty Acids** | < 1% of total energy intake |
| **Dietary Cholesterol** | < 300 mg per day (or < 100 mg/1000 kcal), |
| **Salt (Sodium Chloride)** | < 5 grams per day, |
| **Free Sugars** | < 10% of total energy intake |
| **Fruits and Vegetables** | $\ge$ 400 grams per day |

---

### Mnemonic for Nutritional Risk Factors in CVD
Remember the word **CARDIO** to recall the main dietary culprits to avoid:
*   **C** - **C**holesterol (High dietary intake & saturated fats)
*   **A** - **A**lcohol (Heavy consumption >75g/day)
*   **R** - **R**efined sugars (Lack of complex dietary fiber)
*   **D** - **D**eficient Potassium (Na:K imbalance)
*   **I** - **I**ncreased Salt (> 5g/day)
*   **O** - **O**besity-inducing diets (Hyper-caloric diets leading to excess weight)

---

### Clinical Relevance 
*   **Cholesterol/HDL Ratio:** In clinical practice, tracking the total cholesterol to HDL ratio is an excellent predictor of cardiovascular risk. A ratio of **< 3.5** is the recommended clinical goal for primary CHD prevention.
*   **Rule of Halves in Hypertension:** Remember that poor dietary habits silently cause hypertension, which is an "iceberg disease." Half of the hypertensives in the community are undiagnosed, half of the diagnosed are untreated, and half of the treated are inadequately controlled. Dietary modification (salt restriction, weight loss) is the *first line of management* before initiating pharmacotherapy.

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of dietary arachidonic acid to prostacyclins (which inhibit platelet aggregation) versus thromboxanes (which promote platelet aggregation), highlighting the cardioprotective biochemical pathway of essential polyunsaturated fatty acids.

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
