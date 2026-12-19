---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 224
---

# Quetelet’s index and Corpulence index

### **Assessment of Obesity**

Obesity is a major public health problem evaluated using several anthropometric indices. Among these, **Quetelet’s Index** and the **Corpulence Index** are the most frequently used tools in epidemiological studies and clinical practice.

> [!warning] Diagram Alert
> Flowchart illustrating the assessment of obesity using Quetelet's Index (BMI) and Corpulence Index, including their formulas and cut-off values for classification

---

### **1. Quetelet’s Index (Body Mass Index - BMI)**

**Quetelet's index**, universally known as the **Body Mass Index (BMI)**, is the most widely accepted, simple, and rapid method to classify underweight, overweight, and obesity in adults. 

*   **Formula:** 
    It is defined as the weight in kilograms divided by the square of the height in meters. 
    **BMI = Weight (kg) / Height² (m²)**
*   **Key Features:**
    *   It is an **age-independent** index.
    *   It is the **same for both sexes**.
    *   It serves as a highly effective tool for continuous and graded assessment of comorbidity risks. 

#### **Classification of Adults According to BMI (Global/WHO)**
| **Classification** | **BMI (kg/m²)** | **Risk of Comorbidities** |
| :--- | :--- | :--- |
| **Underweight** | < 18.50 | Low (but risk of other clinical problems increased) |
| **Normal range** | 18.50 – 24.99 | Average |
| **Overweight** | $\ge$ 25.00 | |
| *Pre-obese* | 25.00 – 29.99 | Increased |
| *Obese class I* | 30.00 – 34.99 | Moderate |
| *Obese class II* | 35.00 – 39.99 | Severe |
| *Obese class III* | $\ge$ 40.00 | Very severe |

*(Note: For the Asian/Indian population, the normal range is strictly 18.50–22.99, and a BMI $\ge$ 25.0 is considered obese.)*

---

### **2. Corpulence Index**

The **Corpulence Index** is another simple metric used to determine if an individual's weight deviates excessively from what is physiologically appropriate for them. It compares the patient's existing weight directly against their ideal or desirable weight.

*   **Formula:**
    **Corpulence Index = Actual Weight / Desirable Weight**
*   **Normal Limits:** 
    The resulting value **should not exceed 1.2**. A value above 1.2 indicates marked overweight or obesity.

---

### **Clinical Relevance**
*   **Morbidity:** As BMI increases above 25, the risk of developing life-threatening and disabling conditions sharply rises. It is a positive risk factor for Type 2 Diabetes Mellitus, Hypertension, Coronary Heart Disease (CHD), Stroke, Gallbladder disease, Sleep apnea, and certain cancers (breast, colon, endometrial). 
*   **Mortality:** Increased corpulence and BMI dramatically lower life expectancy and elevate the risk of sudden death due to cardiovascular and renal diseases. 

---

### **Mnemonics to Remember**

**For Quetelet's Index (BMI):**
> ***"Weighing Kilos Makes Me Squared"***
> *   **Weighing Kilos:** Weight in **Kg**
> *   **Makes Me Squared:** **M**eters **Squared** (Height in m²)

**For Corpulence Index:**
> ***"CIA = AWesome / Dogs"***
> *   **CI:** **C**orpulence **I**ndex
> *   **A:** **A**ctual Weight 
> *   **D:** **D**esired Weight 
> * *(Just remember the CIA won't let you exceed the level of **1.2**!)*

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
