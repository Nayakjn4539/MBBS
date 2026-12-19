---
status: pending
tags: []
subject: Radiology
topic: Fluoroscopy And Contrast Studies
up: 225
---

# Micturating Cystourethrogram

# Micturating Cystourethrogram (MCU) 

**Micturating Cystourethrogram (MCU)**, also known as **Voiding Cystourethrogram (VCUG)**, is a dynamic fluoroscopic contrast study of the bladder and the urethra during the active phase of micturition (voiding). It provides critical real-time anatomical and functional information about the lower urinary tract. 

### Indications
MCU is the **Investigation of Choice (IOC)** for visualizing the posterior urethra and detecting vesicoureteric reflux. 
*   **Recurrent Urinary Tract Infections (UTIs):** Especially in infants and young children.
*   **Antenatal Hydronephrosis:** To rule out reflux or congenital obstructions.
*   **Posterior Urethral Valves (PUV):** Suspected in male neonates presenting with a poor urinary stream or a "Keyhole sign" on ultrasound.
*   **Vesicoureteric Reflux (VUR):** Diagnosis and grading of reflux severity.
*   **Bladder Abnormalities:** Evaluation of neurogenic bladder, diverticula, extrophy, or trauma (e.g., suspected fistulas like urethropcrineal or vesicovaginal).
*   **Urethral Strictures and Trauma:** Descending urethrography is typically part of the MCU to evaluate posterior urethral trauma or strictures.

### Contraindications
*   **Active/Untreated Urinary Tract Infection:** The procedure could disseminate the infection, leading to bacteremia or sepsis. Urine culture must be clear or the patient must be under adequate antibiotic cover before proceeding.

### Contrast Media Used
*   **Type:** Dilute water-soluble iodinated contrast medium. 
*   **Strength:** Typically 150 mg/ml iodine concentration. 
*   *Note on Barium:* Barium is strictly contraindicated in the urinary tract.

### Patient Preparation and Technique
Performing an MCU, especially in children, requires patience, a child-friendly environment, and careful attention to radiation protection.

1.  **Preparation & Catheterization:** The external urethral meatus is cleaned aseptically. A small feeding tube or Foley catheter (typically 6-8 French for children) is passed into the bladder. The bladder is emptied, and a baseline sample can be sent for culture. 
2.  **Filling Phase:** Dilute contrast is instilled into the bladder via gravity drip from a bottle. Fluoroscopic screening is kept to a minimum to reduce radiation.
3.  **Early Filling Images:** An initial anteroposterior (AP) supine image of the bladder is obtained. 
4.  **Late Filling Images:** As the bladder reaches capacity (strong desire to void), oblique views of the bladder base are taken to look for early reflux into the distal ureters.
5.  **Voiding Phase:** The catheter is removed (or voiding occurs around it in girls). Spot films of the urethra are actively taken during micturition. 
6.  **Post-Void Phase:** Final images of the renal fossae are taken to document whether reflux reached the kidneys, followed by a post-micturition bladder image to estimate residual volume.

### Important Imaging Projections During Voiding
The anatomical differences between the male and female urethra dictate the required radiographic positioning:
*   **Male Voiding:** Must be taken in a **45-degree oblique projection** (with the dependent hip partly flexed). *Explanation:* This opens out the urethra and prevents foreshortening, ensuring the entire length of the urethra is viewed without bony overlap.
*   **Female Voiding:** Taken in a **direct Anteroposterior (AP) or supine projection**. *Explanation:* The female urethra is short and straight, making the AP view sufficient.

### Key Pathologies and Radiological Signs

**1. Posterior Urethral Valves (PUV)**
*   *Explanation:* Anomalous mucosal folds obstructing the distal prostatic urethra, exclusively seen in males.
*   *MCU Findings:* Dilatation of the posterior (prostatic) urethra, a well-defined linear filling defect (the valve) obstructing urine flow, and a hypertrophied, trabeculated bladder. 

**2. Ureterocele**
*   *Explanation:* Cystic dilatation of the terminal intravesical ureter. 
*   *MCU/IVU Findings:* Presents as a **Cobra head**, **Adder head**, or **Spring onion** appearance. Seen as a thin, smooth radiolucent wall surrounded by contrast within the bladder.

**3. Vesicoureteric Reflux (VUR)**
*   *Explanation:* Incompetence of the vesicoureteric junction allowing retrograde flow of urine into the ureter and pelvicalyceal system.

### Grading of Vesicoureteric Reflux (VUR)
The International Reflux Study grading system on MCU is exam-critical:

| Grade | Radiological Findings on MCU | <br> Key Differentiating Feature |
| --- | --- | --- |
| **Grade I** | Reflux into the ureter only. | <br> Does not reach the renal pelvis. |
| **Grade II** | Reflux into the ureter, pelvis, and calyces. | <br> **No dilatation** of the collecting system. Normal fornices. |
| **Grade III** | Mild to moderate dilatation of the ureter and renal pelvis. | <br> Mild blunting of the fornices. |
| **Grade IV** | Moderate dilatation/tortuosity of the ureter and pelvis. | <br> Complete obliteration of sharp fornices, but **maintenance of papillary impressions**. |
| **Grade V** | Gross dilatation and tortuosity of the ureter, pelvis, and calyces. | <br> **Loss of papillary impressions** (clubbing of calyces). |

**Funny Mnemonic for VUR Grading:**
**U**ncle **P**aul **D**oes **B**lunt **O**bjects
*   **U** - **U**reter only (Grade I)
*   **P** - **P**elvis reached, no dilatation (Grade II)
*   **D** - **D**ilatation mild (Grade III)
*   **B** - **B**lunting of fornices, papillae preserved (Grade IV)
*   **O** - **O**bliteration of papillae completely (Grade V)

### Differentiating Urethral Investigations

| Clinical Scenario | Investigation of Choice (IOC) | <br> Rationale |
| --- | --- | --- |
| **Posterior Urethra** (e.g., PUV) | **Micturating Cystourethrogram (MCU)** | <br> Best visualized by *descending* contrast during active voiding. |
| **Anterior Urethra** (e.g., strictures, trauma) | **Retrograde Urethrogram (RGU)** | <br> Best visualized by *ascending* contrast injected directly into the meatus. |
| **VUR Follow-up** | **Radionuclide Cystography** | <br> Uses significantly less radiation than MCU, ideal for serial monitoring in children. |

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
