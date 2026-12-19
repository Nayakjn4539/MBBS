---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 211
---

# Bernes Hypothesis

**Core Concept**
Berne's hypothesis is a foundational principle in cardiovascular physiology that explains the intrinsic metabolic regulation of coronary blood flow. It postulates that [[adenosine]] acts as the primary chemical mediator linking myocardial oxygen demand to the regulation of coronary vascular resistance. 

**Mechanism of Action**
When the myocardium experiences an increase in metabolic rate or a state of [[hypoxia]] (inadequate oxygen supply), a specific biochemical cascade is triggered to protect the heart tissue:

1. **Increased Energy Consumption:** The cardiac muscle cells rapidly consume [[Adenosine Triphosphate|ATP]] to meet the heightened functional and metabolic demands.
2. **ATP Degradation:** Due to the oxygen deficit or high demand, ATP is progressively broken down into Adenosine Diphosphate and eventually into unphosphorylated adenosine.
3. **Cellular Release:** adenosine diffuses out of the cardiomyocytes and enters the surrounding [[Chemical acid-base buffer systems|interstitial fluid]].
4. **Vascular Action:** The adenosine binds to receptors on the smooth muscle cells of the adjacent coronary vessels.
5. **Compensatory Vasodilation:** This binding triggers profound vasodilation of the coronary vessels, thereby increasing coronary blood flow to restore the necessary oxygen supply-demand balance.

> [!warning] Diagram Alert
> flowchart showing the sequence of bernes hypothesis from hypoxia to atp breakdown to adenosine release and resulting coronary vasodilation

**Additional Vasodilatory Factors**
While the generation of adenosine is the central pillar of Berne's hypothesis, the heart does not rely on a single molecule. Other local metabolites and chemical factors act synergistically to contribute to coronary vasodilation during times of increased metabolic need. These include:
*   Potassium ions (K+)
*   [[Prostaglandins]] (PG)
*   Lactate
*   Substance P
*   [[Nitric oxide]] (NO)
*   Hydrogen ions (H+)
*   [[Carbon Dioxide Transport in Blood|Carbon dioxide]] (CO2) 

**Clinical Significance**
*   **Autoregulation:** The heart extracts a very high percentage of oxygen from the blood even at rest. Therefore, the only way to meet increased oxygen demand (like during exercise) is to increase blood flow. Berne's hypothesis explains this exact mechanism of coronary autoregulation.
*   **Reactive Hyperemia:** The accumulation of adenosine and other vasoactive metabolites explains reactive hyperemia—a phenomenon where a brief period of [[Acute Limb ischemia|ischemia]] is followed by a transient, marked increase in coronary blood flow once the occlusion is removed.
*   **[[Ischemic Heart Disease]]:** Understanding this pathway is vital in managing conditions like [[angina pectoris]] and [[Myocardial Infarction)|myocardial infarction]], where ensuring adequate coronary perfusion is critical to tissue survival.

**Mnemonic**
To remember the sequence and core mediator of Berne's hypothesis, think of **"A-D-E-N-O"**:
*   **A**TP breaks down
*   **D**epleted oxygen (hypoxia)
*   **E**nhances blood flow
*   **N**eeds of the heart are met
*   **O**pens vessels (vasodilation via **ADENO**sine)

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
