---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 230
---

# Cardiogenic Shock

Cardiogenic shock is a severe pathophysiological syndrome characterized by inadequate tissue perfusion and a profound decrease in [[cardiac output]]. It occurs primarily due to cardiac abnormalities that severely compromise the ability of the [[heart]] to pump [[blood]] effectively. It is a highly lethal condition, with mortality rates reaching up to 70% of affected patients.

### Etiology and Causes
The primary mechanism behind cardiogenic shock is drastically reduced myocardial contractility, which directly impairs cardiac output. 

**Mnemonic to remember the causes of Cardiogenic Shock: MATCH**
*   **M**yocardial infarction (The most common cause, leading to death of [[cardiac muscle]])
*   **A**rrhythmias (e.g., severe [[tachycardia]], ventricular fibrillation, or complete heart block)
*   **T**oxic states of the heart (Depression of the myocardium by toxins or severe [[Acute Limb ischemia|ischemia]])
*   **C**ongestive cardiac disease / [[Heart failure]] (Progressive deterioration of heart pumping ability)
*   **H**eart valve dysfunction (e.g., severe [[aortic stenosis]] or acute valvular regurgitation)

### Pathophysiology
The progression of cardiogenic shock is driven by a dangerous positive feedback loop that leads to rapid cardiovascular collapse:
1.  **Initial Insult:** A massive [[Myocardial Infarction)|myocardial infarction]] or severe arrhythmia suddenly drops cardiac output.
2.  **Decreased Perfusion:** The drop in cardiac output leads to a severe fall in systemic arterial pressure.
3.  **Coronary Ischemia:** The low [[blood pressure]] results in inadequate coronary blood flow to the myocardium.
4.  **Vicious Cycle:** The lack of oxygen and nutrients further weakens the ventricular muscle, decreasing myocardial contractility even more. This results in a further drop in cardiac output, worsening the ischemia and driving the patient into an irreversible stage of shock before standard compensatory mechanisms can stabilize the patient.

> [!warning] Diagram Alert
> flowchart showing the vicious cycle of cardiogenic shock where decreased cardiac output leads to decreased arterial pressure then decreased coronary blood flow and finally further decreased myocardial contractility

### Physiological Basis of Treatment and Management
Because a patient can die from cardiogenic shock before natural compensatory processes (like the [[Autonomic Nervous System|sympathetic nervous system]] reflex) can restore blood pressure to life-sustaining levels, immediate medical intervention is required.

#### 1. Pharmacological Support
*   **[[Dopamine Precursor - Levodopa|Dopamine]]:** Considered the drug of choice for cardiogenic shock due to three specific physiological benefits:
    1.  **Positive inotropic effect:** Stimulates cardiac receptors to increase myocardial contractility and cardiac output.
    2.  **Systemic vasoconstriction:** Elevates systemic blood pressure to maintain perfusion to vital organs.
    3.  **Renal vasodilation:** Unlike many other vasopressors, it maintains renal perfusion and preserves [[Kidney function tests|kidney function]].
*   **[[Digitalis]]:** Often administered immediately to strengthen the heart (increase contractility) if the ventricular muscle shows signs of acute deterioration.
*   **Blood Pressure-Raising Drugs:** Administered to artificially sustain arterial pressure, which is necessary to force adequate blood through the coronary arteries and break the vicious cycle of myocardial ischemia.

#### 2. Fluid Therapy
*   Infusion of whole blood or blood plasma may be used to sustain arterial pressure and increase [[venous return]]. If the blood pressure can be elevated sufficiently, coronary blood flow increases enough to prevent further deterioration of the cardiac muscle.

#### 3. General Shock Management Principles
*   **Avoid Over-Warming:** Although the patient's skin may feel cold, covering the body with heavy blankets should be avoided. Over-warming causes [[cutaneous vasodilation]], which pulls blood away from vital central organs and further decreases blood pressure, precipitating deeper shock.
*   **Avoid Sedatives:** Sedatives depress the [[central nervous system]] and can blunt necessary compensatory autonomic reflexes.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
