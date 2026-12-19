---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 399
---

# Transposition of Great Arteries

*Note: Detailed pathological and clinical features of Transposition of the Great Arteries are not fully represented in the provided sources beyond its classification as a cyanotic congenital heart disease and its association with dextrocardia. The comprehensive details below include information from outside the provided sources to ensure a complete, exam-ready answer; please independently verify this supplementary information.*

### Transposition of Great Arteries (TGA)

**Definition**
Transposition of Great Arteries (TGA) is a major [[Congenital Heart disease#Cyanotic Congenital Heart Disease|cyanotic congenital heart disease]] characterized by discordant ventriculoarterial connections. In this condition, the aorta arises abnormally from the right ventricle, and the pulmonary artery arises from the left ventricle. 

**Epidemiology and Associations**
* One of the most common causes of neonatal cyanosis.
* Shows a higher incidence in males.
* Strongly associated with maternal diabetes.
* It can be seen in conjunction with dextrocardia; isolated dextrocardia is frequently associated with major structural anomalies such as transposition of the great arteries.

**Embryology and Pathogenesis**
* **Primary Defect:** The abnormality stems from the failure of the aorticopulmonary septum to take its normal spiral course during fetal heart development (due to abnormal neural crest cell migration).
* Instead of spiraling to connect the correct chambers to the correct vessels, the septum descends linearly.
* **Circulatory Consequence:** The systemic circulation and [[pulmonary circulation]] run in parallel, entirely closed circuits rather than in series. 
  * Deoxygenated blood returns to the right atrium, enters the right ventricle, and is pumped directly back into the systemic circulation via the aorta.
  * Oxygenated blood returns to the left atrium, enters the left ventricle, and is pumped directly back to the lungs via the pulmonary artery.
* **Survival Requirement:** This parallel arrangement is fundamentally incompatible with life postnatally *unless* there is a communication (shunt) between the two circuits to allow the vital mixing of oxygenated and deoxygenated blood.

**Compensatory Shunts (Lifesaving Connections)**
Patients survive the immediate postnatal period only if one or more of the following physiological shunts are present to allow mixing:
* [[Patent Foramen Ovale]] (PFO) or Atrial Septal Defect (ASD)
* [[Ventricular Septal Defect]] (VSD) - *Provides stable, continuous mixing*
* [[Patent Ductus Arteriosus]] (PDA) - *Often maintained therapeutically with Prostaglandin E1 infusions*

> [!warning] Diagram Alert
> flowchart showing the parallel circuits in transposition of great arteries versus normal series circulation, highlighting the critical role of asd, vsd, and pda in blood mixing

**Morphology**
* **Gross Appearance:** The aorta lies anterior and to the right of the pulmonary artery (in classic D-TGA). 
* **Ventricular Adaptations (Postnatal):**
  * **Right Ventricle:** Undergoes marked ventricular hypertrophy because it takes over the function of the systemic pump against high peripheral vascular resistance.
  * **Left Ventricle:** Becomes relatively thin-walled (atrophic) over time because it pumps against the much lower-resistance pulmonary vascular bed.

**Clinical Features**
* **Cyanosis:** Profound [[Cyanosis in newborn|cyanosis]] manifests immediately at birth or shortly after, particularly once the ductus arteriosus begins to close.
* **Hypoxia:** Unresponsive to supplemental oxygen therapy due to the parallel nature of the circulatory circuits.
* **Heart Failure:** Rapid progression to [[Heart failure|congestive heart failure]] symptoms if surgical correction is delayed.

**Diagnostic Findings**

| Investigation | Key Findings in Transposition of Great Arteries |
| :--- | :--- |
| **Chest Radiography** | Classic "Egg-on-a-string" appearance (narrow mediastinum due to anteroposterior alignment of the great vessels) |
| **Echocardiography** | Definitive diagnostic modality; visualizes the aorta arising from the right ventricle and pulmonary artery from the left ventricle |
| **Electrocardiogram** | Right ventricular hypertrophy and right axis deviation |

**Mnemonic**
*Remember the **"TGA parallel lines"**:*
**T**wo circuits (Parallel, not in series)
**G**reat vessels swapped
**A**lprostadil (PGE1) is the lifesaver (keeps the PDA open for mixing)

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
