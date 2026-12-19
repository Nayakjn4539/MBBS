---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 380
---
### **Obstructive Uropathy**
**Definition and Overview**
Obstructive uropathy refers to functional or mechanical obstruction to the normal flow of urine anywhere along the urinary tract. It is an important cause of irreversible renal damage and [[chronic kidney disease]] in childhood. The obstruction leads to proximal dilatation (such as hydronephrosis) and predisposes the child to infection and progressive injury to the renal parenchyma.

**Common Lesions**
*   Pelviureteric junction obstruction (PUJ obstruction)
*   Vesicoureteric junction obstruction
*   Posterior urethral valves
*   [[Paediatric urology#Ureterocele|Ureterocele]]

**Clinical Features**
*   **Antenatal Diagnosis**: Often suspected on antenatal ultrasonography showing unilateral or bilateral hydronephrosis, thick-walled bladder, or [[oligohydramnios]].
*   **Postnatal Presentation**:
    *   Dribbling of urine or a poor, weak urinary stream.
    *   Unexplained fever and/or recurrent [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTIs).
    *   Palpable abdominal mass (e.g., an enlarged kidney or distended bladder).
    *   Hematuria (rare, usually post-trauma).
*   **Consequences of Chronic Obstruction**:
    *   Dysfunction of distal tubules leading to impaired urinary concentration and acidification.
    *   Clinical symptoms include polyuria, polydipsia, failure to thrive, [[refractory rickets]], and systemic acidosis.
    *   Can progress to [[acute kidney injury]] or irreversible [[Acute renal failure|renal failure]].

---

### **Pelviureteric Junction (PUJ) Obstruction**
Stenosis or obstruction at the junction of the renal pelvis and the [[ureter]]. It is the most common cause of hydronephrosis in children. It may be unilateral or rarely bilateral, and is more common in boys. It is frequently associated with an ectopic kidney, malrotated kidney, or horseshoe kidney.

**Etiology**
*   Idiopathic intrinsic abnormality (muscle defect).
*   Angulation and adhesions at the PUJ.
*   Aberrant crossing vessels (e.g., lower polar crossing vessels).
*   Ureteral stenosis or hypoplasia.
*   Secondary to severe [[vesicoureteric reflux]] (VUR) causing tortuosity and kinks in the ureter.

**Clinical Presentation**
*   Asymptomatic renal lump or flank mass.
*   Intermittent upper abdominal or flank pain, sometimes with nausea and vomiting (*Dietl's crisis*).
*   Recurrent UTIs or [[hematuria]].

**Investigations**
*   **[[Ultrasonography]]**: The primary screening modality. Shows a dilated renal pelvis and calyces without ureteric dilatation.
*   **Diuretic renogram (DTPA or MAG3 scan)**: Used to assess split renal function and drainage. Demonstrates an enlarged renal pelvis with a persistent rising curve (impaired drainage) that does not improve despite the administration of intravenous [[furosemide]]. 
*   **Intravenous pyelography (IVP)**: Shows renal pelvis dilatation with an abrupt cut-off at the PUJ (rarely needed now with the advent of nuclear imaging).

**Management**
*   Mild cases with preserved renal function are followed up with serial ultrasounds and renograms.
*   **Surgical treatment**: Pyeloplasty (e.g., *Anderson-Hynes pyeloplasty*) is indicated if the split renal function of the affected kidney is impaired (typically <40%), if there is a progressive decline in function, or if there are symptoms like pain, recurrent UTIs, or massive hydronephrosis.
*   **Nephrostomy / Nephrectomy**: Preoperative percutaneous nephrostomy drainage may be used in infected or giant hydronephrosis. Nephrectomy may be required for a kidney with extremely poor function that does not improve despite temporary drainage.
---
### **Posterior Urethral Valves (PUV)**
PUV is the most common cause of distal urinary tract obstruction in boys. It is caused by abnormal tissue leaflets in the prostatic urethra which severely impede urine flow.

**Clinical Features**
*   **Antenatal**: Severe obstruction in utero may lead to oligohydramnios and subsequent pulmonary hypoplasia (Potter's sequence), bilateral hydroureteronephrosis, and a thick-walled bladder.
*   **Postnatal**: Dribbling, abnormal or poor urinary stream, palpable distended bladder, and recurrent UTIs.
*   May present with [[renal dysplasia]] and varying degrees of renal dysfunction or chronic kidney disease right from birth.

**Investigations**
*   **Ultrasonography**: Demonstrates bilateral hydronephrosis, dilated ureters, and a thickened, trabeculated urinary bladder.
*   **Micturating cystourethrogram (MCU)**: The gold standard for diagnosis. Shows a dilated posterior urethra and a filling defect representing the valves at its junction with the anterior urethra. The bladder is enlarged and may show diverticula and trabeculations. Secondary VUR is seen in many cases.

**Management**
*   Initial stabilization with decompression of the urinary tract via a feeding tube or urinary catheter. Correction of electrolyte and fluid imbalances.
*   **Surgical treatment**: Endoscopic fulguration (ablation) of the valves as early as possible.
*   If the urethra is too small for endoscopic instruments, temporary urinary diversion via a vesicostomy or bilateral ureterostomies is performed.
*   **Long-term follow-up**: Essential as up to one-third of boys develop progressive kidney disease. Bladder dysfunction (neuropathic bladder) is common, causing delayed continence, incontinence, and high storage pressures. It may require anticholinergics or clean intermittent catheterization.
---
### **Other Obstructive Lesions**
#### **Ureterocele**
*   A congenital condition where the terminal part of the ureter balloons or distends within the bladder to form a cystic pouch, often with a pinhole orifice.
*   Commonly associated with partially or completely duplicated systems (duplex ureter), particularly in girls. The ureter draining the upper pole inserts ectopically and is commonly obstructed by the ureterocele.
*   **Symptoms**: Recurrent UTIs, abdominal pain, dribbling incontinence (if ectopic insertion into the vagina), or [[urolithiasis]].
*   **Treatment**: Endoscopic deroofing or puncture of the ureterocele.

#### **Phimosis**
*   Inability to retract the prepuce (foreskin) over the glans penis due to congenital adhesions.
*   Normal in young infants (up to 2 years) and usually resolves spontaneously. 
*   **Indications for treatment**: Recurrent balanoposthitis, forceful/difficult urination (ballooning of the foreskin), [[Paediatric urology#Paraphimosis|paraphimosis]], or recurrent UTIs.
*   **Treatment**: Topical steroids or surgical circumcision.

---
> [!warning] Diagram Alert
> Flowchart detailing the diagnostic approach to a child presenting with poor urinary stream, recurrent UTIs, and antenatal hydronephrosis, leading to MCU and ultrasound to differentiate between PUV, PUJ obstruction, and other causes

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
