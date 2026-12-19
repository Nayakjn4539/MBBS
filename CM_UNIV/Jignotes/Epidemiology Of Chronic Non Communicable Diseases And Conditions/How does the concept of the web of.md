---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 196
---

# How does the concept of the web of

The concept of the **Web of Causation**, proposed by _**MacMahon and Pugh**_, is a fundamental epidemiological model ideally suited for studying chronic non-communicable diseases like Coronary Artery Disease (CAD) and Myocardial Infarction. Unlike infectious diseases that follow a simple one-to-one "Germ Theory," chronic diseases have a _**multifactorial etiology**_ where a single, specific agent is often unknown, and the disease is the outcome of a complex interaction of multiple predisposing factors.

### **The Web in Action: Mapping Coronary Artery Disease**
The web of causation for CAD maps out how interconnected biological, behavioral, and environmental factors compound over time to cause the disease. 

*   **Root Causes (Lifestyle & Environment):** Abundance of food, lack of physical exercise, changing lifestyle, smoking, and emotional disturbances.
*   **Intermediate Phenotypes:** These root causes interact with aging and genetics to lead to systemic issues like obesity, hypertension, and hyperlipidemia.
*   **Pathological Changes:** These intermediate factors cause increased catecholamines, thrombotic tendencies, and structural changes in the arterial walls (coronary atherosclerosis).
*   **Final Outcome:** The atherosclerosis eventually leads to coronary occlusion, myocardial ischemia, and ultimately, a Myocardial Infarction.

> [!warning] Diagram Alert
> Flowchart depicting the Web of Causation for Myocardial Infarction, showing interconnected arrows from lifestyle factors like smoking, diet, and stress, converging into intermediate factors like obesity, hypertension, and hyperlipidemia, finally resulting in atherosclerosis, ischemia, and infarction

### **How the Web Helps in Understanding and Controlling CAD**

1.  **Identifies Multiple Intervention Points:** The intricate web provides a visual and conceptual model showing a wide variety of possible interventions that can be undertaken to reduce the occurrence of CAD. 
2.  **Demonstrates "Breaking the Chain":** The web does _not_ imply that the disease cannot be controlled unless *all* causes and chains are completely removed. It highlights that **eliminating or modifying just one critical link** (e.g., smoking cessation or controlling hypertension) may be sufficient to intercept the disease process.
3.  **Prioritizes Risk Factors:** In a multifactorial event, all individual factors do not carry equal weight. The web helps epidemiologists and clinicians quantify the relative importance of these factors (often expressed in terms of relative risk) to plan targeted, cost-effective interventions.

### **Classification of CAD Factors in the Web**

| **Modifiable Risk Factors (Can be altered)** | **Non-Modifiable Risk Factors (Immutable)** |
| :--- | :--- |
| <u>Cigarette smoking</u> | <u>Increasing Age</u> |
| <u>High blood pressure (Hypertension)</u> | <u>Male Sex</u> |
| <u>Elevated serum cholesterol / Hyperlipidemia</u> | <u>Family history of CAD</u> |
| <u>Diabetes mellitus</u> | <u>Genetic factors</u> |
| <u>Obesity</u> | <u>Personality (Type A behavior)</u> |
| <u>Sedentary habits / Physical inactivity</u> | |
| <u>Stress</u> | |

### **Mnemonic to Remember CAD Risk Factors**
To easily recall the major contributors to the CAD web, remember that a bad heart makes you lose your **MAD CHOPS** at life!

*   **M** – Male sex
*   **A** – Age (advancing)
*   **D** – Diabetes
*   **C** – Cholesterol (Elevated LDL)
*   **H** – Hypertension
*   **O** – Obesity
*   **P** – Physical inactivity
*   **S** – Smoking / Stress

### **Clinical Relevance**
The web of causation is the absolute foundation for the **Population Strategy and High-Risk Strategy** used in modern cardiovascular management. Clinicians utilize this concept every day in practice. By prescribing statins (targeting hyperlipidemia), administering anti-hypertensives (targeting blood pressure), and providing rigorous lifestyle counseling (targeting diet and exercise), physicians are effectively snipping the structural threads of the web *before* irreversible coronary occlusion and myocardial infarction can occur.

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
