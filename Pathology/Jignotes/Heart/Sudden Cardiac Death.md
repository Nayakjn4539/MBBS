---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 411
---

# Sudden Cardiac Death

### Sudden Cardiac Death (SCD)

**Sudden cardiac death (SCD)** is a devastating and unexpected complication of various cardiac and vascular diseases. It is a major cause of mortality, accounting for approximately 180,000 to 450,000 deaths annually in the United States alone.

#### Definition and Clinical Criteria
*   **Definition**: Unexpected death resulting from cardiac causes.
*   **Timeframe**: Occurs either completely without preceding symptoms or within **1 to 24 hours** of the onset of symptoms. 

#### Pathogenesis and Mechanisms
The immediate mechanism of death in the vast majority of SCD cases is a **lethal arrhythmia**. 
*   **Ventricular fibrillation** or **asystole** are the most common terminal electrical events. 
*   These fatal arrhythmias are usually triggered by electrical irritability of the myocardium, which often originates in areas distant from the major, specialized anatomical components of the cardiac conduction system.
*   *Non-arrhythmic mechanisms* include massive [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]] (e.g., a saddle embolus blocking the pulmonary trunk) leading to rapid electromechanical dissociation and sudden death.

> [!warning] Diagram Alert
> flowchart showing the sequence of events from coronary artery disease and myocardial ischemia, leading to electrical instability, fatal ventricular arrhythmias, and sudden cardiac death

#### Etiologic Classification

| Category | Specific Pathologies & Key Details |
| :--- | :--- |
| **[[Ischemic Heart Disease]] (IHD)** | • *Most common cause of SCD.* <br>• Caused by coronary atherosclerosis (fixed stenosis) or an **acute plaque change** (rupture, erosion) leading to acute myocardial ischemia. <br>• Chronic ischemia or healed scars from a prior [[Myocardial Infarction)\|myocardial infarction]] can also act as an arrhythmogenic focus. |
| **Cardiomyopathies** | • **[[Hypertrophic cardiomyopathy]] (HCM)**: Massively hypertrophied left ventricle causes focal ischemia and electrical instability. It is one of the *most common causes of SCD in young athletes*. |
| **Valvular Heart Disease** | • **Calcific aortic stenosis**: Causes left ventricular pressure overload and ischemia. <br>• **[[Mitral valve prolapse]] (MVP)**: Rarely causes SCD, but sudden death from ventricular arrhythmias can be the sole presentation in a tiny subset of patients. |
| **Myocardial Inflammation** | • **[[Myocarditis]]**: Inflammation of the heart muscle (viral, parasitic, or autoimmune) increases myocardial "irritability" and disrupts signal conduction. |
| **Conduction System Defects** | • **Channelopathies**: Genetic mutations in ion channels leading to primary electrical abnormalities. |
| **Vascular / Embolic** | • **Saddle embolus**: A massive pulmonary embolism occluding both the right and left pulmonary arteries. <br>• **Coronary vasospasm**: Induced by intense psychological stress or exogenous agents (e.g., cocaine, phenylephrine) resulting in prolonged vascular contraction and fatal ischemia. |

#### Morphologic and Autopsy Findings
Because SCD occurs rapidly, gross and microscopic manifestations of an acute insult may not have time to fully develop (e.g., classic signs of coagulative necrosis take 4-12 hours to appear). However, forensic and clinical autopsies typically reveal underlying chronic conditions:
*   **Coronary Arteries**: Critical atherosclerotic coronary narrowing (>75% compromised luminal cross-sectional area) in one or more of the three major coronary arterial trunks. 
*   **Plaque Morphology**: Often features of plaque hemorrhage or a superimposed coronary thrombosis.
*   **Myocardium**: Evidence of healed (old) and/or new myocardial infarcts, varying degrees of myocyte hypertrophy, and interstitial myocardial fibrosis which disrupts normal electrical pathways.

> **Mnemonic for Causes of Sudden Cardiac Death:**
> **"C H A V E S"**
> *   **C**oronary artery disease (Atherosclerosis/Ischemia - *most common*)
> *   **H**ypertrophic cardiomyopathy (*young athletes*)
> *   **A**rrhythmogenic conditions (Channelopathies)
> *   **V**alvular disease (Aortic stenosis, MVP)
> *   **E**mbolism (Massive Pulmonary Embolism)
> *   **S**pasm (Coronary vasospasm from cocaine/stress)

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
