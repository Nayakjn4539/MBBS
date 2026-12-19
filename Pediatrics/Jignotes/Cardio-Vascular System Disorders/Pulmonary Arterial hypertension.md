---
status: pending
tags: []
subject: Pediatrics
topic: Cardio-Vascular System Disorders
up: 356
---

# Pulmonary Arterial hypertension

### Definition
Pulmonary arterial hypertension (PAH) is defined as a resting mean pulmonary arterial pressure greater than 25 mm Hg, or a mean pulmonary arterial pressure following exercise that exceeds 30 mm Hg. It is a critical determinant of morbidity and mortality in diverse pediatric cardiac, lung, and hematologic diseases.

### Etiology and Classification
PAH in children can occur in an idiopathic form or secondary to other systemic or structural conditions. 
*   **Idiopathic PAH**: Rare in children. A small proportion of cases are linked to genetic mutations in the BMPR2 gene (bone morphogenetic protein receptor type 2), ACVRL1 gene (activin receptor-like kinase type 1), or endoglin.
*   **Secondary PAH**:
    *   **[[Congenital heart disease]]**: Conditions with increased pulmonary blood flow (e.g., large [[ventricular septal defect]], [[patent ductus arteriosus]]) leading to irreversible vascular changes and [[Heart Disease in Pregnancy#Eisenmenger Syndrome|Eisenmenger syndrome]].
    *   **Respiratory disease and upper airway obstruction**: Includes conditions like [[Down syndrome]] (associated with [[adenoids]] hypertrophy) and obstructive sleep apnea.
    *   **Connective tissue disease**.
    *   **Advanced [[Chronic Liver Disease|liver disease]]**: Causing hepatopulmonary syndrome or portopulmonary hypertension.

### Persistent Pulmonary Hypertension of the Newborn (PPHN)
Persistent pulmonary hypertension of the newborn (PPHN) is a specific neonatal condition where the pulmonary vascular resistance fails to fall after birth, remaining elevated and resulting in right-to-left shunting of blood through fetal circulatory pathways (like the [[patent foramen ovale]] and patent ductus arteriosus).

**Common Associations**
*Mnemonic to remember common PPHN associations: **MAC***
*   **M** - [[Meconium aspiration syndrome]] (MAS)
*   **A** - [[Perinatal asphyxia]]
*   **C** - Congenital diaphragmatic hernia (CDH)

**Diagnosis of PPHN**
*   **Oximetry**: A pre-ductal and post-ductal oxygen saturation difference of more than 10% provides a strong diagnostic clue.
*   **Hyperoxia test**: Used to differentiate from [[Congenital Heart disease#Cyanotic Congenital Heart Disease|cyanotic congenital heart disease]].
*   **Echocardiography**: The gold standard for diagnosis. It demonstrates high right ventricular pressure (calculated from the tricuspid regurgitation jet), right-to-left shunting across the patent foramen ovale and patent ductus arteriosus, and compromised right ventricular function.

**Management of PPHN**
*   **Supportive Care**: Maintenance of normothermia, minimal handling (avoidance of stress), optimal nutrition, and maintenance of adequate intravascular volume and systemic blood pressure via fluids and inotropes.
*   **Oxygenation and Ventilation**: Lung recruitment is vital; patients may require [[oxygen therapy]], invasive mechanical ventilation, or high-frequency oscillatory ventilation.
*   **Pulmonary vasodilator therapy**: Inhaled nitric oxide (iNO) is standard. In resource-limited settings, oral sildenafil (0.3–1 mg/kg in divided doses) can be utilized.
*   **Advanced Support**: Extracorporeal membrane oxygenation (ECMO) is reserved for severe, refractory cases.

### Clinical Manifestations (Older Children)
The clinical presentation depends largely on the severity of the hypertension and the resulting status of the right ventricle.
*   **Most Common Symptom**: **Exertional breathlessness** (dyspnea) caused by the inability of the right ventricle to increase [[cardiac output]] adequately during physical exercise.
*   **Other Symptoms**: Hemoptysis, atypical chest pain, [[Heart failure|congestive heart failure]], dizziness, [[syncope]], and [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].
*   **Cyanosis**: Typically absent unless the patient has developed Eisenmenger syndrome or possesses a right-to-left shunt via a patent foramen ovale.

> [!warning] Diagram Alert
> Algorithm for the step-by-step diagnostic evaluation and treatment escalation of pediatric pulmonary arterial hypertension

### Evaluation and Diagnosis
Before labeling a patient with idiopathic PAH, a comprehensive diagnostic workup is essential to rule out secondary causes. This includes screening for:
*   Congenital heart disease
*   Respiratory disease
*   Upper airway obstruction
*   Neurogenic causes (e.g., [[sleep apnea]])
*   Liver disease.

### Management of Pulmonary Arterial Hypertension
The primary therapeutic goal is to reduce pulmonary artery pressure and augment cardiac output without inducing systemic arterial hypotension.

**Pharmacotherapy**
*   **[[Phosphodiesterase type 5 inhibitors]]**: Medications like sildenafil and tadalafil prevent the breakdown of cGMP, thereby potentiating pulmonary vasodilation driven by endogenous [[nitric oxide]]. Highly effective for symptomatic patients, PPHN, and postoperative PAH.
*   **Endothelin-receptor antagonists (ERA)**: Oral agents such as bosentan, ambrisentan, and macitentan act as selective pulmonary vasodilators and improve survival and symptoms.
*   **Prostacyclin analogs**: Can be given intravenously/subcutaneously as continuous infusions, through inhalation, or via newer oral formulations like selexipag.

**Surgical Management**
*   For refractory cases, heart-lung transplantation or isolated [[lung transplantation]] may be performed. Widespread use is limited by donor availability, cost, and the scarcity of specialized centers.

### Prognosis
The overall outcome is heavily dictated by the underlying etiology and the preserved function of the right ventricle.
*   Patients with Eisenmenger syndrome generally have a better relative prognosis (approximate 80% 5-year survival) compared to the substantially lower mean survival associated with idiopathic PAH.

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
