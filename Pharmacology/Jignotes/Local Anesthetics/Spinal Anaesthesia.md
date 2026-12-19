---
status: pending
tags: []
subject: Pharmacology
topic: Local Anesthetics
up: 366
---

# Spinal Anaesthesia

### Definition and Overview
**Spinal anaesthesia** is a widely used regional anaesthesia technique that involves the injection of a local anaesthetic into the subarachnoid space (also known as the intrathecal space). The anaesthetic directly acts upon the nerve roots present in the cauda equina rather than the spinal cord itself. 

*   **Site of Injection:** The injection is typically performed below the lower end of the spinal cord. It is safely administered in the L2-L3 or L3-L4 intervertebral space in adults (since the cord ends at the lower border of L1), and the L4-L5 space in children (cord ends at the lower border of L3).

> [!warning] Diagram Alert
> Anatomy of the spinal cord showing the termination of the cord at L1/L2 and the correct needle placement for a lumbar puncture in the subarachnoid space

### Anatomy: Structures Encountered During Lumbar Puncture
When performing a [[lumbar puncture]] to deliver spinal anaesthesia, the needle passes through several distinct anatomical layers from the outside in:
1.  Skin
2.  Subcutaneous tissue
3.  Supraspinous ligament
4.  Interspinous ligament
5.  Ligamentum flavum
6.  Dura mater
7.  Arachnoid mater

> **Mnemonic for structures pierced during lumbar puncture:**
> **S**ome **S**mart **S**tudents **I**nitiate **L**earning **D**uring **A**naesthesia
> (* **S**kin, **S**ubcutaneous tissue, **S**upraspinous ligament, **I**nterspinous ligament, **L**igamentum flavum, **D**ura mater, **A**rachnoid mater*)

### Mechanism and Differential Blockade
Spinal anaesthesia creates a unique zone of **differential blockade** due to the varying sensitivities of different nerve fibres. 
*   **Autonomic fibres** (preganglionic) are the most sensitive to the local anaesthetic.
*   **Somatic sensory fibres** have intermediate sensitivity.
*   **Somatic motor fibres** are the least sensitive.

As a result of this differential sensitivity, the level of blockade varies:
*   The level of **sympathetic block** is approximately *two segments higher* than the sensory block.
*   The level of **motor paralysis** is approximately *two segments lower* than the sensory block.

### Factors Determining the Level of Blockade
The cephalad spread and the segmental level of anaesthesia achieved in the [[cerebrospinal fluid]] (CSF) are influenced by multiple factors:
*   **Volume and force of injection**.
*   **Specific gravity (baricity) of the drug solution:** Solutions can be hyperbaric (mixed with glucose, usually 7.5% or 10%), hypobaric (mixed with distilled water), or isobaric.
*   **Posture of the patient:** The level of anaesthesia can be heavily influenced by whether the patient is lying prone, lateral, or in a tilted head-down posture, especially before the drug becomes "fixed" to the nerve roots (usually within 10 minutes).

### Drugs Used for Spinal Anaesthesia
Commonly used local anaesthetics for this route include:
| Drug | Concentration / Formulation | Duration of Action | Clinical Note |
| :--- | :--- | :--- | :--- |
| **Lignocaine** | 1.5%–5% Heavy (in 7.5% or 10% glucose) | 60–90 min (Short) | Used for short procedures; can cause transient neurological symptoms. |
| **Bupivacaine** | 0.5% Heavy (in 8% glucose) | 90–150 min (Intermediate-to-Long) | Most commonly used for prolonged surgical blocks. |
| **Tetracaine** | 0.25%–0.5% | 210–240 min (Long) | Often used with adrenaline to further prolong block duration. |
| **Ropivacaine** | 0.75% | 90–120 min | Associated with less cardiotoxicity compared to Bupivacaine. |

*Note: The addition of a vasoconstrictor like adrenaline or systemic [[opioid analgesics]] (e.g., [[fentanyl]]) can increase the duration or intensity of the block.*

### Indications and Advantages
**Indications:** 
Spinal anaesthesia is preferred for surgical procedures below the level of the umbilicus.
*   Orthopaedic surgeries of the lower limbs and pelvis (e.g., fracture settings).
*   Lower abdominal surgeries (e.g., appendicectomy, hernia repairs).
*   Pelvic and perineal operations (e.g., prostatectomy).
*   Obstetric procedures, including caesarean section.

**Advantages over General Anaesthesia:**
*   Safer alternative that avoids the loss of consciousness.
*   Provides excellent [[Excitation-Contraction Coupling#Muscle Relaxation|muscle relaxation]] and profound analgesia.
*   Better tolerated by poor-risk patients, including those with cardiac, pulmonary, or renal diseases, as well as patients with [[diabetes mellitus]].

### Complications
**Intraoperative Complications:**
*   **Hypotension and [[bradycardia]]:** This is the most common intraoperative complication. It results from a sympathetic blockade that causes vasodilation, venous pooling, and decreased venous return to the heart. Management includes raising the foot end of the bed, fluid infusion, and administering sympathomimetic vasopressors like ephedrine or mephentermine.
*   **Respiratory paralysis:** Often secondary to ischemia of the respiratory center (due to severe hypotension) rather than direct paralysis of the phrenic nerve (which controls the diaphragm).
*   **Nausea and vomiting:** Frequently triggered by traction on abdominal viscera.

**Postoperative Complications:**
*   **Post dural puncture headache (PDPH):** The most common postoperative complication, caused by the seepage of cerebrospinal fluid leading to reduced intracranial pressure. Minimized by utilizing a fine-bore needle.
*   **[[Urinary retention]]:** Caused by the blockade of the pelvic autonomic outflow.
*   **Neurological symptoms:** Transient pain or paraesthesias in the back/legs (more common with lignocaine).
*   **[[Cauda equina syndrome]]:** A very rare but severe complication resulting in prolonged loss of bowel and bladder sphincter control, potentially due to neurotoxicity, infection, or direct trauma.
*   **Septic meningitis:** Extremely rare due to modern sterile techniques.

### Contraindications
*   Absolute: Raised intracranial tension, uncooperative patient, severe [[shock]], bleeding disorders or [[Clotting Factors|coagulopathy]], and sepsis at the local injection site.
*   Relative: Spinal deformities, [[Sepsis|septicemia]], severe valvular heart disease (e.g., [[aortic stenosis]], [[Heart Disease in Pregnancy#Mitral Stenosis|mitral stenosis]]), recent [[Myocardial Infarction)|myocardial infarction]], and progressive central nervous system disorders.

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
