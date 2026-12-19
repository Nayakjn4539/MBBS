---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 600
---

# Flecainide

### Overview and Classification
Flecainide is a highly potent antiarrhythmic agent classified under the Class IC antiarrhythmic drugs. Other notable members of this specific subclass include [[propafenone]] and encainide.

### Mechanism of Action
Flecainide exerts its effects by altering the electrical properties of the myocardial cells:
*   **Channel Blockade:** It primarily blocks voltage-gated sodium channels in their open state and also exhibits blocking activity on potassium channels. 
*   **Depolarization:** It causes the maximum delay in Phase 0 depolarization among all Class I antiarrhythmic drugs. 
*   **Dissociation Kinetics:** It has a very slow rate of recovery (dissociation) from the [[Ion channels and pores|sodium channels]], taking greater than 10 seconds. 
*   **Repolarization:** Unlike Class IA or Class III agents, Flecainide has an insignificant effect on early repolarization and overall action potential duration.
*   **Refractory Period:** It produces a maximum effect on the refractory period of both normal cardiac cells and accessory pathways. 

> [!warning] Diagram Alert
> visual flowchart comparing the action potential curves of normal myocardial cells versus cells treated with class IC agents, specifically highlighting the pronounced phase 0 slope reduction

### Electrocardiogram (ECG) Changes
Because of its profound effect on cardiac conduction velocity without significantly altering repolarization time, Flecainide produces specific changes on an electrocardiogram:
| ECG Parameter | Effect of Flecainide |
| :--- | :--- |
| **[[PR interval]]** | Prolonged (due to blockade of AP propagation) |
| **QRS complex** | Markedly widened |
| **[[QT interval]]** | Normal / Unchanged |
*Table: Summary of ECG modifications induced by Flecainide.*

### Therapeutic Uses
Despite its potency, the clinical application of Flecainide is carefully considered due to its side effect profile:
*   **Wolff-Parkinson-White syndrome (WPW syndrome):** Flecainide is considered the drug of choice (DOC) for this condition because it heavily impacts the refractory period of the accessory pathway. *(Note: Pure AV node blockers such as [[digoxin]], beta-blockers, and [[calcium channel blockers]] are contraindicated in WPW syndrome as they increase conduction through the accessory pathway)*.
*   **Supraventricular arrhythmias and Ventricular arrhythmias:** It may be considered to maintain suppression of these arrhythmias, though its use is generally restricted to patients who do not respond to safer alternatives.

### Adverse Effects and Toxicity
*   **Proarrhythmic propensity:** The most critical adverse effect of Flecainide is its ability to induce or worsen [[cardiac arrhythmias]] (proarrhythmic effect). 
*   Because of the potential for these serious and life-threatening side effects, Class IC agents are less commonly used for routine arrhythmia suppression compared to other drug classes.

### Mnemonic for Flecainide
To remember the high-yield features of Flecainide, remember the acronym **FLEC**:
*   **F** - **F**ast sodium channels blocked in the open state.
*   **L** - **L**ong recovery time (>10 seconds).
*   **E** - **E**CG shows prolonged PR and QRS, but normal QT.
*   **C** - **C**hoice drug for WPW syndrome.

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
