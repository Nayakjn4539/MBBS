---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 379
---
# Renal Dysplasia
Renal dysplasia refers to the abnormal or incomplete development of the renal parenchyma. The most severe and classic clinical presentation of this developmental anomaly is the Multicystic dysplastic kidney (MCDK). It is often associated with early urinary tract obstruction during fetal development, leading to severely altered kidney architecture. 

#### Pathophysiology and Etiology
*   **Embryological Defect:** Arises from abnormal differentiation of the metanephric mesenchyme and ureteric bud.
*   **Role of Obstruction:** It is frequently associated with severe in utero obstruction of urinary drainage (e.g., due to posterior urethral valves or ureteral atresia). 
*   **Structural Changes:** Characterized by multiple non-communicating cysts of varying sizes separated by dysplastic parenchyma. 
*   **Loss of Anatomy:** There is an absence of a normal pelvicalyceal system and normal renal tissue. The affected kidney has absolutely no functional capacity.
*   **Epidemiology:** Mostly sporadic. Unilateral disease is more common in boys and more frequently involves the left kidney.

#### Clinical Presentation and Classification 
The clinical course heavily depends on whether the dysplasia is unilateral or bilateral.

| Feature | Unilateral Renal Dysplasia (MCDK) | Bilateral Renal Dysplasia |
| :--- | :--- | :--- |
| **Viability** | Highly compatible with normal life. | Incompatible with life. |
| **Amniotic Fluid** | Normal [[amniotic fluid]] levels (due to functioning contralateral kidney). | Severe [[oligohydramnios]] due to lack of fetal urine production. |
| **Lung Development** | Normal lung development. | Lethal pulmonary hypoplasia. |
| **Clinical Syndrome** | Often asymptomatic; detected on antenatal ultrasound or presents as a palpable abdominal mass. | Results in [[Agenesis of Kidneys#Potter Sequence\|Potter sequence]] (Potter's syndrome). |
| **Contralateral Kidney** | Frequently shows compensatory hypertrophy. High risk of associated anomalies. | Both kidneys are dysplastic/agenetic. |

#### Associated Anomalies
In unilateral multicystic dysplastic kidney, the opposite "normal" kidney frequently (up to 15% of cases) exhibits other [[congenital anomalies]] of the genitourinary tract. These must be actively ruled out:
*   [[Vesicoureteric reflux]] (VUR)
*   Pelviureteric junction obstruction (PUJ obstruction)
*   Extrarenal anomalies are also seen in about 15% of patients.

> **Mnemonic for Potter sequence (Bilateral Renal Agenesis/Dysplasia)**
> **POTTER**:
> **P**ulmonary hypoplasia
> **O**ligohydramnios
> **T**wisted face (typical Potter facies with low-set ears, flat nose, micrognathia)
> **T**wisted skin (wrinkly skin)
> **E**xtremity deformities (clubbed feet, limb contractures due to compression)
> **R**enal agenesis / Renal dysplasia

#### Diagnostic Evaluation
Evaluation is aimed at confirming the diagnosis, assessing the function of the dysplastic kidney, and screening the contralateral kidney for associated malformations.

*   **[[Ultrasonography]] (Antenatal and Postnatal):** 
    *   The primary modality of choice. 
    *   Classic findings: Multiple [[renal cysts]] of variable sizes that do *not* communicate with each other. 
    *   Absence of an identifiable renal pelvis and lack of normal renal parenchyma.
*   **DMSA scan (Dimercaptosuccinic acid scintigraphy):** 
    *   Used to confirm that the dysplastic kidney is completely non-functional (no isotope uptake).
    *   Highly useful to detect any cortical scarring in the contralateral kidney (often secondary to VUR).
    *   *Note:* If the postnatal ultrasound is highly reliable and characteristic, a DMSA scan may be deemed unnecessary by some centers.
*   **Micturating cystourethrogram (MCU):** 
    *   Indicated to rule out concomitant vesicoureteric reflux in the contralateral functional kidney or to investigate for posterior urethral valves.

> [!warning] Diagram Alert
> flowchart showing the diagnostic approach and management of a neonate with suspected multicystic dysplastic kidney

#### Management and Prognosis

**Conservative Management**
*   **Monitoring:** The standard of care is conservative observation. Children require serial ultrasound monitoring (usually 6-monthly initially).
*   **Involution:** The cystic kidney typically undergoes spontaneous, progressive involution and shrinks, often completely disappearing by 5 to 7 years of age.
*   **Compensatory Growth:** The normal contralateral kidney undergoes compensatory hypertrophy to maintain normal overall glomerular filtration rate.

**Surgical Intervention**
*   **Nephrectomy:** Surgical removal is rarely indicated anymore. It may be considered only if the mass is causing severe mass-effect complications (e.g., respiratory compromise from massive size), recurrent infections, or refractory [[Systemic hypertension|hypertension]]. 
*   Risk of malignant transformation (e.g., into [[Wilm's tumours|Wilms tumor]]) is currently considered negligible, eliminating the need for prophylactic nephrectomy.

**Long-Term Follow-Up**
*   Patients require long-term surveillance for the development of hypertension, [[proteinuria]], or progressive [[chronic kidney disease]].
*   Renal impairment typically only occurs if the contralateral kidney lacks compensatory hypertrophy or has associated structural/functional defects.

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
