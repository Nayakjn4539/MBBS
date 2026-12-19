---
status: pending
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 27
---

# Indicate the appropriate levels of prevention in the

### **Levels of Prevention**

**a) Pap smear for cervical cancer**
*   **Level of Prevention:** **<u>Secondary Prevention</u>**.
*   **Mode of Intervention:** *Early diagnosis and treatment*. 
*   **Explanation:** A Pap smear is a screening test used to actively search for unrecognized disease or precancerous lesions in apparently healthy women. By diagnosing the condition early, we can halt the disease process before it becomes irreversible.

**b) Provision of calipers for residual polio**
*   **Level of Prevention:** **<u>Tertiary Prevention</u>**.
*   **Mode of Intervention:** *Rehabilitation* (specifically, medical rehabilitation).
*   **Explanation:** The disease has already advanced and caused residual paralysis (late pathogenesis phase). Providing calipers helps in retraining the individual to the highest possible level of functional ability, minimizing the handicap and suffering.

**c) Hepatitis-B vaccination**
*   **Level of Prevention:** **<u>Primary Prevention</u>**.
*   **Mode of Intervention:** *Specific protection*.
*   **Explanation:** Vaccination is an action taken *prior* to the onset of the disease. It aims to remove the possibility of Hepatitis-B ever occurring by augmenting the host's specific defense mechanisms against the virus.

**d) Starting sports clubs for children**
*   **Level of Prevention:** **<u>Primordial Prevention</u>**.
*   **Mode of Intervention:** *Health promotion/Individual and mass education*.
*   **Explanation:** Primordial prevention is the purest sense of primary prevention where the focus is on preventing the very *emergence* or development of risk factors in a population. Starting a sports club encourages healthy lifestyles from childhood, preventing future risk factors like obesity, hypertension, or sedentary habits before they ever appear.

***

### **💡 Fun Mnemonic to Remember the Levels & Modes of Intervention**
Remember the sequence of interventions using this funny phrase: 
**"<u>H</u>arry <u>S</u>pends <u>E</u>very <u>D</u>ime <u>R</u>ecklessly"**

*   **H**ealth Promotion *(Primordial / Primary)*
*   **S**pecific Protection *(Primary)*
*   **E**arly Diagnosis & Treatment *(Secondary)*
*   **D**isability Limitation *(Tertiary)*
*   **R**ehabilitation *(Tertiary)*

***

### **🩺 Clinical Relevance**
Understanding these levels is crucial for a clinician planning community or individual interventions:
*   *If you are stopping the risk factor from even existing* $\rightarrow$ **Primordial** (e.g., banning junk food in schools).
*   *If the risk factor is there, but you are stopping the disease* $\rightarrow$ **Primary** (e.g., wearing masks, vaccines).
*   *If the disease is there, but you are catching it early to cure it* $\rightarrow$ **Secondary** (e.g., all screening tests, DOTS for TB).
*   *If the disease caused permanent damage, but you are restoring function* $\rightarrow$ **Tertiary** (e.g., reconstructive surgery in leprosy, physiotherapy).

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
