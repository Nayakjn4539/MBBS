---
status: pending
tags: []
subject: Dermatology
topic: Neurocutaneous Syndromes
up: 252
---

# Tuberous Sclerosis

### [[Tuberous Sclerosis Complex]] (TSC)

Tuberous Sclerosis Complex (also known as Bourneville disease or Epiloia) is a rare, multisystem genetic disorder characterized by the development of widespread benign tumors (hamartomas) in multiple organs, including the skin, brain, heart, kidneys, lungs, and eyes.

#### Genetics and Pathogenesis
*   **Inheritance:** [[Autosomal dominant]] inheritance, though approximately 50% of cases occur due to *de novo* (spontaneous) mutations.
*   **Genetic Mutations:** 
    *   **TSC1 gene** (located on Chromosome 9): Codes for the protein **Hamartin**.
    *   **TSC2 gene** (located on Chromosome 16): Codes for the protein **Tuberin**.
*   **Mechanism:** Both Hamartin and Tuberin act as a tumor suppressor complex that regulates the cell cycle by inhibiting the mammalian target of rapamycin (**mTOR pathway**). A defect in either gene leads to uncontrolled cell growth and tumor formation.

---

### Easy to Remember Mnemonics

> **The Classic "Vogt's Triad"**
> To remember the three primary historical hallmarks of the disease, use the classic triad:
> 1. **Epilepsy** (Seizures)
> 2. **Low Intelligence** (Mental Retardation)
> 3. **Adenoma Sebaceum** (Facial Angiofibromas)

> **Mnemonic: EPILOIA**
> The alternative name for the disease serves as a perfect mnemonic for the classic triad:
> *   **EPI**: **[[Epilepsy]]**
> *   **LOI**: **Low intelligence** 
> *   **A**: **Adenoma sebaceum**

*(Note: The complete clinical triad is only present in a minority of patients, but remains highly tested in board exams).*

---

### Cutaneous Manifestations

Skin lesions are frequently the earliest recognizable signs of the disease. 

> [!warning] Diagram Alert
> Clinical photographs comparing Ash-leaf macules under Wood's lamp, facial Adenoma Sebaceum, Shagreen patch, and periungual Koenen's tumors.

| Lesion Name | Clinical Description | Key Associations & Locations |
| :--- | :--- | :--- |
| **Ash-leaf macules** | Dull, hypopigmented, lanceolate macules (oval/rounded at one end, pointed at the other). | **Earliest skin lesion**, present at birth. Best visualized under a **Wood's lamp**. |
| **Adenoma sebaceum** | Symmetric, reddish-brown, dome-shaped papules with telangiectasia. *(Misnomer: they are actually facial **angiofibromas**)*. | Located in the malar area, nasolabial folds, nose, and chin. Appear and increase during adolescence. |
| **Shagreen patch** | Firm, leathery, cobblestoned, yellow-brown plaque resembling pig skin. | Typically located in the lumbosacral region. Histologically composed of connective tissue (**collagenomas**). |
| **Koenen's tumors** | Small, pink, sausage-shaped fleshy growths emerging from under the nail folds (**periungual fibromas**). | May distort the underlying nail plate. |
| **Confetti macules** | Multiple, tiny (1-2 mm) hypopigmented macules. | Minor skin manifestation; typically scattered over the extremities. |
| **Oral Lesions** | Gingival fibromas and dental enamel pits. | Often asymptomatic but characteristic. |

---

### Systemic Manifestations

Tuberous Sclerosis Complex is a systemic disease. Extracutaneous involvement is responsible for the major morbidity and mortality.

| Organ System | Characteristic Lesions & Manifestations |
| :--- | :--- |
| **Central Nervous System** | **Epilepsy** (present in 75%), mental retardation (50%). Formations include **cortical tubers**, subependymal nodules, and **subependymal giant cell astrocytoma** (SEGA). |
| **Renal** | Multiple, bilateral **[[angiomyolipoma]]** (benign tumors of blood vessels, muscle, and fat). Can cause spontaneous bleeding or renal failure. |
| **Cardiac** | **Rhabdomyoma** (benign tumors of the heart muscle). Often present in infancy and may spontaneously regress. |
| **Pulmonary** | **Lymphangioleiomyomatosis** (LAM), primarily affecting women, leading to cystic lung destruction and pneumothorax. |
| **Ophthalmic** | **Retinal hamartomas** (gliomas). Appear as peripheral "mulberry-like growths" on fundoscopy. Usually do not interfere with visual acuity. |
| **Skeletal** | Asymptomatic localized areas of bone sclerosis, typically in the skull, spine, and pelvis. |

---

### Diagnostic Evaluation

The diagnosis relies heavily on a combination of major and minor clinical criteria, alongside targeted imaging and genetic testing.

1. **Physical Examination:** Full body skin exam including a **[[Wood's lamp examination]]** to detect subtle Ash-leaf macules in infants.
2. **Ophthalmological Exam:** Slit-lamp examination and fundoscopy to detect retinal hamartomas.
3. **Neuroimaging:** **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]]** (MRI) or CT of the brain to detect calcified intracranial nodules, cortical tubers, or subependymal giant cell astrocytoma.
4. **Abdominal Imaging:** Renal ultrasound or CT to screen for angiomyolipoma.
5. **Genetic Testing:** Molecular analysis for **TSC1 gene** and **TSC2 gene** mutations (useful for confirming diagnosis or identifying mildly affected relatives).

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic criteria algorithm for Definite, Probable, and Possible Tuberous Sclerosis based on major and minor criteria.

---

### Management and Treatment

Management is multidisciplinary, targeting symptom control and tumor suppression.

#### 1. Medical & Targeted Therapy
*   **mTOR inhibitors** (**[[Everolimus]]**, **[[Sirolimus]]** / **Rapamycin**): These drugs directly target the underlying pathophysiological defect. 
    *   *Systemic use:* Approved for reducing the size of subependymal giant cell astrocytoma, renal angiomyolipoma, and controlling epilepsy.
    *   *Topical use:* Topical rapamycin is a highly effective, non-surgical alternative for clearing facial angiofibromas.
*   **Anticonvulsants:** Essential for seizure management.

#### 2. Surgical & Procedural Dermatology
*   **Angiofibromas:** Can be treated cosmetically with laser therapy (e.g., pulsed dye laser, CO2 laser), dermabrasion, shaving, or electrolysis. Recurrences are common, necessitating repeat treatments.
*   **Koenen's tumors:** Surgical excision if symptomatic or causing severe nail dystrophy.

#### 3. Important Clinical Cautions
*   **Avoid Cranial Irradiation:** Radiation therapy for treating cerebral astrocytomas is strictly contraindicated, as it carries a high risk of inducing malignant transformation into **glioblastoma**.
*   **Genetic Counseling:** Patients have a 50% risk of passing the mutated gene to offspring. Genetic counseling is highly recommended.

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
