---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 409
---

# Chronic Ischemic Heart Disease

Chronic Ischemic Heart Disease is a progressive form of cardiac disability characterized by the development of [[Heart failure|congestive heart failure]] as a consequence of accumulated ischemic myocardial damage and/or inadequate compensatory responses. It is frequently referred to as ischemic cardiomyopathy by clinicians. 

### Etiopathogenesis

The development of this condition is typically the end-stage result of prolonged or recurrent myocardial ischemia. 

*   **Prior Infarction:** In most instances, patients have a history of a prior [[Myocardial Infarction)|myocardial infarction]] (MI) and may have undergone previous coronary arterial interventions and/or bypass surgery. 
*   **Decompensation:** The condition usually appears post-infarction due to the functional decompensation of the hypertrophied noninfarcted myocardium that has been working in overdrive to compensate for the lost, necrotic muscle.
*   **Absence of Prior Infarction:** In some cases, severe obstructive coronary artery disease (CAD) can present directly as chronic congestive heart failure even in the absence of a documented prior infarction.
*   **Transplant Dependency:** The severity of the resulting heart failure is so profound that patients with Chronic Ischemic Heart Disease account for almost 50% of cardiac transplant recipients.

### Morphologic Features

The pathology of Chronic Ischemic Heart Disease reflects both the underlying vascular disease and the cumulative ischemic damage to the heart muscle.

**Gross Features:**
*   **Coronary Vasculature:** At autopsy, cases most commonly reveal critical atherosclerotic coronary narrowing (more than 75% compromised lumen).
*   **Distribution:** This critical stenosis typically involves one or more of the three major coronary arterial trunks.
*   **Acute Changes:** The narrowed vessels frequently show superimposed [[thrombosis]] or plaque-haemorrhage.
*   **Myocardial Changes:** The heart shows a combination of healed (old) and new myocardial infarcts. The non-infarcted regions of the heart demonstrate compensatory myocardial hypertrophy.

> [!warning] Diagram Alert
> Gross appearance of a heart section in chronic ischemic heart disease illustrating an enlarged left ventricle, thickened non-infarcted walls, and pale, firm areas of fibrous scarring from healed infarcts

### Clinical Features and Complications

The clinical presentation is dominated by the progressive inability of the heart to pump effectively, combined with the risks of active ischemic disease.

*   Progressive congestive heart failure.
*   History of or active [[angina pectoris]] and myocardial infarction.
*   High risk of fatal arrhythmias, primarily ventricular asystole or ventricular fibrillation, leading to [[sudden cardiac death]].

### Mnemonic for Chronic Ischemic Heart Disease

To remember the key pathophysiological features and findings, use the mnemonic **CHRONIC**:

*   **C** - **C**oronary artery narrowing (>75% occlusion)
*   **H** - **H**eart failure (progressive, congestive)
*   **R** - **R**eplacement by scars (healed infarcts)
*   **O** - **O**verworked non-infarcted muscle (hypertrophy)
*   **N** - **N**ew and old myocardial infarcts present
*   **I** - **I**schemic cardiomyopathy (clinical term)
*   **C** - **C**ompensatory mechanisms fail (decompensation)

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
