---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 601
---

# Adenosine

## Overview and Classification
*   **Classification:** Generally classified as a **Class V antiarrhythmic** (or "miscellaneous" antiarrhythmic agent).
*   **Nature:** It is a naturally occurring endogenous purine nucleoside that functions as an important chemical mediator in the body.

## Mechanism of Action
*   **Receptor Binding:** Exerts its effects by binding to specific adenosine receptors (such as A1 receptors, A2A receptors, A2B receptors, and A3 receptors), which are [[G Proteins|G protein-coupled receptors]].
*   **Cardiac Effects:** 
    *   Activation of the receptor opens potassium channels, increasing the outward potassium current and causing cellular hyperpolarization.
    *   This profoundly depresses both sinoatrial (SA) node pacemaker automaticity and atrioventricular (AV) node impulse conduction.
*   **Vascular & Respiratory Effects:** It induces vasodilation and can provoke bronchoconstriction.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of Adenosine on cardiac conduction cells, detailing receptor binding, potassium channel opening, hyperpolarization, and subsequent AV node blockade

## Pharmacokinetics
*   **Duration of Action:** It is the **shortest acting antiarrhythmic** with an ultra-short half-life of approximately **1 to 10 seconds**.
*   **Elimination:** The drug is destroyed or taken up within seconds. It undergoes rapid uptake into cells via a cellular adenosine uptake protein into red blood cells and [[Mechanisms maintining Fluidity of Blood|endothelial cells]].
*   **Route of Administration:** Because it is degraded so rapidly, it *must* be administered as a **rapid intravenous (IV) push**. If administered orally, it is ineffective.
*   **Storage Precaution:** Adenosine formulations should **not be refrigerated**, as refrigeration causes the drug to lose its efficacy.

## Clinical Uses
*   **Supraventricular Arrhythmias:** It is the **Drug of Choice (DOC)** for the acute termination of paroxysmal supraventricular tachycardia (PSVT) or AV nodal reentrant tachycardia.
*   **Safety Profile:** Because of its extremely short duration of action, it is often preferred and considered safer than other AV node blockers like intravenous verapamil or beta-blockers for acute termination.

## Dosage
*   **Adults:** Initially given as a **6 mg** rapid IV push. 
*   **Children:** Dosed at **0.1 mg/kg** by rapid IV push.

## Adverse Effects
Due to the drug's rapid metabolism, side effects are extremely transient but can be highly uncomfortable for the patient.
*   **Flushing**: Occurs prominently due to its vasodilatory action.
*   **Respiratory:** Can cause **transient apnea** and significant **bronchoconstriction**.
*   **Cardiac:** Can occasionally precipitate [[atrial fibrillation]].

## Contraindications
*   **[[Bronchial asthma]] and Chronic obstructive pulmonary disease ([[Chronic Bronchitis|COPD]])**: Adenosine is strongly contraindicated in these patients due to the high risk of inducing severe bronchospasm.
*   **Atrial fibrillation**: Contraindicated as it may worsen the arrhythmia.

## Important Drug Interactions
*   **[[Methylxanthines]]**: Drugs such as theophylline, deriphylline, and caffeine are competitive **adenosine receptor antagonists**. Therefore, adenosine will have reduced efficacy and should be avoided in patients currently taking these medications.
*   **[[Dipyridamole]]**: Acts as a vasodilator and antiplatelet agent that blocks adenosine uptake into cells, thereby drastically increasing its plasma concentration and potentiating its effects.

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
