---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 574
---

# Lumbar puncture

### **Indications**
*   To obtain a [[cerebrospinal fluid]] (CSF) sample for the diagnostic evaluation of conditions such as meningitis, [[Acute Bacterial Meningitis|meningoencephalitis]], [[subarachnoid hemorrhage]], metastatic leukemia, or benign intracranial hypertension. 
*   Administration of intrathecal drugs.

### **Contraindications and Cautions**
*   **Absolute and Relative Contraindications:**
    *   Signs of raised intracranial pressure (ICP) or brain swelling (carries a high risk of fatal brainstem herniation).
    *   Suspicion of an intracranial or spinal mass lesion.
    *   Obstructive hydrocephalus.
    *   Abnormal clotting or bleeding diathesis (e.g., known bleeding disorder, prothrombin ratio/INR >2, or a platelet count of less than 40–50 x 10^9/L).
    *   Hemodynamic instability or a significantly reduced level of consciousness.
    *   Local infection or skin lesions at the intended puncture site.
    *   Congenital lesions in the lumbosacral region (e.g., meningomyelocele).

### **Preparation and Positioning**
*   **Positioning:** The child should ideally be restrained in the lateral decubitus position (left lateral position for a right-handed operator).
    *   The lumbar spine should be maximally flexed (knees drawn tightly to the chest).
    *   The plane of the child's back must be exactly perpendicular to the bed.
    *   An assistant should hold the child firmly behind the knees and at the shoulders. *Caution:* Avoid over-flexing the neck to prevent airway compromise, especially in infants.
*   **Site Selection:** The spinal cord ends at approximately the L1-L2 vertebral level. The preferred and safe sites for a lumbar puncture are the interspaces between **L3-L4** or **L4-L5**.
    *   *Landmark:* An imaginary plumb line joining the superior iliac crests intersects the spine at the L4-L5 interspace.
*   **Anesthesia:** Use a topical anesthetic cream (e.g., EMLA) on the skin if time permits. Alternatively, infiltrate the site with 1% [[lidocaine]] to provide local anesthesia (typically in children > 1 year of age).

### **Procedure Details**
> [!warning] Diagram Alert
> Positioning and anatomical landmarks for pediatric lumbar puncture
*   Maintain a strict aseptic technique (scrub up, clean the skin in widening circles with povidone-iodine and alcohol, wear sterile gloves, and use sterile drapes).
*   Use a short, fine lumbar puncture needle equipped with a tight-fitting stilette. 
    *   *Warning:* Never use a needle without a stilette. An open bore can core a plug of epidermis and implant it into the spinal canal, leading to the late development of spinal epidermoid tumours and subsequent paraparesis.
*   Grasp the needle firmly and insert it in the midline sagittal plane. Aim slightly cephalad (towards the patient's umbilicus).
*   Ensure the bevel of the needle is facing 'up' (parallel to the longitudinal fibers of the dura mater) to spread the dural fibers rather than cutting them, which reduces the risk of post-procedure CSF leakage.
*   Advance the needle slowly with a slight rotatory motion.
*   A 'pop' or sudden 'give' is usually felt as the needle pierces the ligamentum flavum and the dura mater.
*   Withdraw the stilette frequently during advancement to check for the appearance of cerebrospinal fluid. This prevents going too deep and transfixing the anterior venous plexus, which causes a "bloody tap".

### **CSF Collection and Post-Procedure**
*   If pressure measurement is required, connect a manometer immediately after the fluid appears.
*   Collect the cerebrospinal fluid by letting it drip naturally (never aspirate with a syringe) into sterile pots and a fluoride bottle (for glucose estimation). Collect about 1 mL (approx. 6 drops) per tube for:
    *   Microscopy, cell count, and Gram stain.
    *   Culture and sensitivity.
    *   Biochemistry (glucose and protein levels).
*   *Note:* Always measure random serum blood glucose simultaneously to accurately interpret the CSF glucose level.
*   Once collection is complete, securely reinsert the stilette before withdrawing the needle in one quick motion.
*   Apply firm pressure with a sterile cotton swab and cover the puncture site with an occlusive dressing.

### **Troubleshooting Tips**
*   **No CSF flow?** Gently rotate the needle 90 degrees or withdraw/advance it very slightly.
*   **Hitting bone?** Withdraw the needle to the subcutaneous tissue and adjust the angle or point of insertion.
*   **Still unsuccessful?** Ensure the needle is truly horizontal and the child is positioned perfectly with adequate flexion. Try moving to an adjacent intervertebral space.

### **Complications**
*   Brainstem herniation (if performed in the presence of raised ICP).
*   Infection (e.g., introducing skin flora leading to iatrogenic meningitis).
*   Leakage of cerebrospinal fluid leading to a post-dural puncture headache, nausea, and vomiting.
*   Local back pain at the puncture site.
*   Signs of meningeal irritation (can occur in approximately 25% of children).
*   "Bloody tap" resulting from advancing the needle too far and hitting the anterior venous plexus.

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
