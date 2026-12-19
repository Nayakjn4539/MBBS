---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 209
---

# Cardiac Reserve

**Definition**
Cardiac reserve refers to the maximum percentage that the [[cardiac output]] can increase above the normal resting level. It serves as a vital physiological indicator of the heart's ability to augment its pumping capacity to meet increased metabolic demands, such as during physical exercise or stress. 

> [!warning] Diagram Alert
> graph illustrating cardiac output curves showing normal resting cardiac output and the percentage increase representing the cardiac reserve in healthy individuals versus heart failure patients

### Normal Values and Variations

The normal resting cardiac output is approximately 5 L/min. The cardiac reserve dictates how much more the heart can pump when maximally stimulated.

| Individual / Clinical State | Approximate Cardiac Reserve | Clinical Manifestation |
| :--- | :--- | :--- |
| **Healthy young adults** | 300% to 400% | Can perform vigorous exercise without cardiovascular compromise. |
| **Well-trained athletes** | 500% to 600% | Exceptionally high tolerance for strenuous exercise due to physiological [[cardiac hypertrophy]] and increased stroke volume. |
| **Mild cardiac impairment** | 100% to 200% | Can perform normal daily activities but will experience fatigue or shortness of breath with strenuous exertion. |
| **Compensated heart failure** | 0% to <100% | Resting cardiac output is maintained, but any heavy exertion immediately triggers symptoms of acute heart failure. |
| **Decompensated heart failure** | <0% | The heart cannot even maintain a normal resting cardiac output. |

### Physiological Determinants of Cardiac Reserve

The cardiac reserve directly depends on the same parameters that govern cardiac output (Heart Rate × Stroke Volume):

1.  **Heart Rate (Chronotropy):** 
    *   Mediated by the [[Autonomic Nervous System|sympathetic nervous system]].
    *   During stress or exercise, the withdrawal of vagal tone and an increase in sympathetic stimulation can drive the heart rate from ~72 beats/min to 180–200 beats/min in young adults.
2.  **Preload (End-Diastolic Volume):**
    *   Governed by the Frank-Starling mechanism.
    *   Increased [[venous return]] (aided by the skeletal muscle pump and venoconstriction) stretches the myocardium, leading to a more forceful contraction.
3.  **Myocardial Contractility (Inotropy):**
    *   Increased by circulating [[catecholamines]] (e.g., [[epinephrine]]) and direct sympathetic neural input via beta-1 adrenergic receptors.
    *   Shifts the ventricular function curve upward and to the left.
4.  **Afterload (Systemic Vascular Resistance):**
    *   A massive decrease in [[peripheral resistance]] occurs during exercise due to vasodilation in active skeletal muscle, which facilitates a massive increase in cardiac output without excessively raising the workload on the heart.

*Mnemonic to remember the determinants of Cardiac Reserve:* **RATE**
*   **R**ate of the heart (Chronotropy)
*   **A**fterload (Vascular resistance)
*   **T**ension/Contractility (Inotropy)
*   **E**nd-diastolic volume (Preload)

### Clinical Significance & Pathophysiology

#### Compensated Heart Failure
In a patient with a moderate [[Myocardial Infarction)|myocardial infarction]], compensatory mechanisms (such as increased sympathetic nervous system activity and fluid retention by the kidneys) can restore the resting cardiac output to a normal baseline. This state is known as compensated heart failure. 
*   However, the heart is already operating near its maximal capacity just to maintain this baseline. 
*   Consequently, the **cardiac reserve is drastically reduced**.
*   If the patient attempts heavy exercise, the heart cannot increase its pumping capacity to the required levels, causing an immediate return of symptoms like [[Common Respiratory symptoms#Dyspnea|dyspnea]], fatigue, and [[Hemodynamic Pulmonary Edema|pulmonary edema]].

#### Diseases that Diminish Cardiac Reserve
Any condition that makes the heart a "hypoeffective pump" will reduce the cardiac reserve:
*   **[[Ischemic heart disease]] / Coronary artery disease** (Limits blood supply to the working myocardium)
*   **[[Valvular heart disease]]** (e.g., [[aortic stenosis]] creates a massive pressure overload; mitral regurgitation causes a volume overload)
*   **[[Myocarditis]]** (Inflammation weakens the [[cardiac muscle]])
*   **[[Congenital heart disease]]** 
*   **Severe hypertension** (Forces the heart to pump against an immense afterload)

### Clinical Testing of Cardiac Reserve
The cardiac reserve is practically evaluated using an **exercise stress test**. 
*   The patient exercises on a treadmill or stationary bicycle while their electrocardiogram (ECG) and blood pressure are monitored.
*   By assessing the patient's workload capacity before symptoms (like [[angina pectoris]] or severe dyspnea) or ECG changes (like ST segment depression) occur, the physician can estimate the remaining cardiac reserve.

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
