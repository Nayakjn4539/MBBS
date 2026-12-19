---
status: pending
tags: []
subject: Pediatrics
topic: Cardio-Vascular System Disorders
up: 345
---

# Coarctation of Aorta

### Definition and Pathophysiology
Coarctation of the aorta is an [[Congenital Heart disease#Acyanotic Congenital Heart Disease|acyanotic congenital heart disease]] characterized by an area of constriction or narrowing in the [[thoracic aorta]], typically located in the distal aortic arch at the point where the ductus arteriosus inserts. 

*   **Hemodynamic Impact:** The constriction causes a mechanical obstruction to the forward blood flow to the lower half of the body, leading to a sudden increase in afterload for the left ventricle. 
*   **Collateral Circulation:** To re-establish blood flow to the distal segment, collateral arteries enlarge over time, prominently involving the intercostal arteries, internal mammary arteries, lateral thoracic arteries, and epigastric arteries.

> [!warning] Diagram Alert
> illustration showing the anatomical narrowing of the thoracic aorta and the development of collateral circulation bypassing the obstruction

### Etiology and Associations
While often occurring as an isolated congenital heart defect, it has several strong genetic and environmental associations:

| Category | Associated Condition / Factor |
| :--- | :--- |
| **Genetic Syndromes** | [[Turner syndrome]] (XO) - seen in ~35% of affected individuals. |
| **Cardiac Anomalies** | Bicuspid aortic valve, [[ventricular septal defect]] (VSD). |
| **Teratogenic Exposure** | Maternal use of [[sodium valproate]] or [[phenytoin]]. |

### Clinical Manifestations
The presentation of coarctation of the aorta exists on a continuum of severity and heavily depends on the patient's age and the functional status of the ductus arteriosus.

#### Infants (Severe Form)
In severe cases, the lower body's circulation is heavily dependent on the ductus arteriosus bypassing the obstruction. 
*   **Acute Collapse:** When the duct closes in the first few days to weeks of life, subtotal or complete obstruction occurs.
*   **Symptoms:** Sudden onset of poor feeding, breathlessness, poor color (grey or pale), and extreme lethargy. 
*   **Signs:** Severe [[metabolic acidosis]], [[hypoxia]], tachypnea, [[tachycardia]], cool extremities, absent femoral pulses, and [[Chronic Liver Disease|hepatomegaly]] due to rapidly ensuing left ventricular failure and [[cardiogenic shock]]. 
*   **Auscultation:** A summation gallop may be heard, with or without a definitive systolic murmur.

#### Older Children and Adults (Mild-to-Moderate Form)
Milder narrowing allows time for the body to adapt by developing a robust [[Pelvic Blood Vessels#Collateral Circulation|collateral circulation]] around the obstruction.
*   **Symptoms:** Often completely asymptomatic and detected during routine exams due to [[Systemic hypertension|hypertension]]. If symptomatic, patients may complain of intermittent claudication, pain and weakness in the legs, or dyspnea on running. Rarely presents with [[failure to thrive]] in younger children.
*   **Pulses:** Weak, delayed, or absent femoral pulses compared to strong brachial arteries. Radiofemoral delay is a classic sign but usually only becomes clearly appreciable as the child reaches adult size. 
*   **Blood Pressure:** Significant arm-leg gradient (hypertension in the upper extremities and normal/low blood pressure in the lower extremities).
*   **Auscultation:** A loud second heart sound and an ejection systolic murmur heard best over the back, at the left side of the spine. A continuous murmur may sometimes be heard under the clavicles or over the chest wall due to large collaterals.

> **Mnemonic for Coarctation of Aorta:** **COARC**
> **C** – **C**laudication (intermittent) / **C**ollateral circulation
> **O** – **O**bstructed thoracic aorta
> **A** – **A**bsent or delayed femoral pulses
> **R** – **R**adiofemoral delay / **R**ib notching
> **C** – **C**ongenital associations (Turner syndrome, bicuspid aortic valve)

### Investigations

*   **Electrocardiogram (ECG):** Shows evidence of left ventricular hypertrophy due to pressure overload. 
*   **Chest X-Ray:**
    *   May show a double aortic knuckle or a "reverse 3" indentation at the site of the coarctation.
    *   **Rib notching:** Seen along the inferior surface of the 3rd to 8th ribs, caused by dilated, pulsating intercostal arteries. This is typically a late sign, usually visible by 10 years of age.
    *   Cardiomegaly may be seen if left ventricular failure is present.
*   **Echocardiography:** The primary diagnostic modality. It confirms the exact anatomy of the narrowing, estimates the pressure gradient across the obstruction using Doppler, assesses left ventricular function, and excludes associated lesions like bicuspid aortic valve and ventricular septal defect.
*   **Advanced Imaging (CT/MRI):** Magnetic resonance angiography (MRA) or CT scans are particularly useful in older children and adults to define the precise anatomy, visualize the collateral circulation, and plan for intervention.

> [!warning] Diagram Alert
> chest x-ray highlighting the figure of 3 sign and inferior rib notching of the 3rd to 8th ribs

### Management

#### Emergency Management in Neonates
*   **Resuscitation:** This is a life-threatening medical emergency. Immediate stabilization is required.
*   **Prostaglandin E:** Administer an intravenous infusion (0.01–0.1 $\mu$g/kg/min) to reopen and maintain the patency of the ductus arteriosus, which bypasses the coarctation and restores systemic perfusion.
*   **Inotropic Support:** Agents like [[Dopamine Precursor - Levodopa|dopamine]] (5–20 $\mu$g/kg/min) are used to support the failing left ventricle.
*   **Surgical Repair:** Once the infant is stabilized and acidosis is corrected, prompt surgical intervention is mandatory. 

#### Management in Older Children and Adults
*   **Medical Management:** Careful control of hypertension. Blood pressure should be lowered cautiously to avoid precipitating [[Acute renal failure|renal failure]] from sudden hypoperfusion.
*   **Surgical Repair:** Excision of the coarctated segment with end-to-end anastomosis or patch aortoplasty has traditionally been the standard.
*   **Catheter Intervention:** Balloon angioplasty with the placement of a Goretex covered metal stent has become the treatment of choice in teenagers and adults, offering a less invasive alternative with excellent results.

### Complications and Long-Term Surveillance
Lifelong follow-up is required for all patients after repair due to significant long-term risks:
*   **Cardiovascular:** Restenosis at the repair site, development of an [[Blood Vessels|aortic aneurysm]] at the repair site, and persistent chronic systemic hypertension.
*   **Neurological:** Increased risk of intracerebral aneurysms. 
*   **Post-Operative:** Postcoarctectomy syndrome (abdominal pain and mesenteric arteritis following surgical relief of the obstruction).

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
