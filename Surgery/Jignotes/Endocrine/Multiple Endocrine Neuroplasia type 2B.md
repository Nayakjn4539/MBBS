---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 177
---

# Multiple Endocrine Neuroplasia type 2B

# Multiple Endocrine Neoplasia Type 2B (MEN 2B)

Multiple Endocrine Neoplasia (MEN) type 2B, previously known as MEN 3 or the **Wagenmann-Froboese syndrome**, is an autosomal dominant inherited syndrome characterized by a specific constellation of endocrine tumors and physical stigmata. It is distinct from MEN 2A primarily due to the absence of parathyroid hyperplasia and the presence of distinct phenotypic features.

### Etiology and Genetics
*   **Inheritance Pattern:** [[Autosomal dominant]].
*   **Genetic Defect:** Caused by a germline mutation in the RET proto-oncogene located on **chromosome 10**.
*   **Specific Mutation:** Most commonly associated with a mutation in the tyrosine kinase domain, specifically **exon 16 (M918T mutation)**.
*   **Nature:** It is the most aggressive variant of MEN syndromes.

---

### Clinical Features
MEN 2B is characterized by a specific triad of clinical findings, often accompanied by skeletal and gastrointestinal abnormalities.

#### 1. Medullary Thyroid Carcinoma (MTC)
*   **Incidence:** Occurs in almost **100%** of patients.
*   **Behavior:** This is the most aggressive form of medullary thyroid carcinoma. It occurs very early in life, often in infancy or early childhood.
*   **Pathology:** Usually multicentric and bilateral. Arises from the parafollicular C cells.
*   **Spread:** Early metastasis to lymph nodes and distant sites (liver, lungs, bones) is common.

#### 2. Phaeochromocytoma
*   **Incidence:** Occurs in approximately **50%** of patients.
*   **Characteristics:**
    *   Tumor of the [[adrenal medulla]].
    *   Often **bilateral** (>50% of cases).
    *   Almost always **benign** in the context of MEN syndromes.
*   **Symptoms:** Palpitations, headache, sweating, and episodic [[Systemic hypertension|hypertension]].

#### 3. Mucosal Neuromas and Physical Stigmata
Unlike MEN 2A, patients with MEN 2B have a characteristic physical appearance.
*   **Mucosal Neuromas:** Visible as bumpy/lumpy glistening nodules on the lips, tongue (anterior dorsal aspect), and buccal mucosa.
*   **Ocular Findings:**
    *   Neuromas on the eyelids/conjunctiva.
    *   Thickened corneal nerves (medullated corneal nerve fibers) seen on slit-lamp examination.
*   **Marfanoid Habitus:** Patients are tall and thin with long limbs (arachnodactyly), pectus excavatum, high arched palate, and joint laxity.
    *   *Note:* Unlike [[Marfan syndrome]], there are usually no aortic/lens abnormalities.

#### 4. Gastrointestinal Manifestations
*   **Intestinal Ganglioneuromatosis:** Diffuse proliferation of nerve tissue throughout the gut.
*   **Megacolon:** Can present as chronic constipation or congenital megacolon (mimicking Hirschsprung's disease).

> [!warning] Diagram Alert
> Illustration showing the phenotype of a MEN 2B patient: prominent lips with mucosal neuromas, marfanoid body habitus, and location of tumors in the thyroid and adrenal glands.

---

### Comparison: MEN 2A vs. MEN 2B

| Feature | MEN 2A (Sipple's Syndrome) | MEN 2B (MEN 3) |
| :--- | :--- | :--- |
| **Medullary Thyroid Carcinoma** | Present (100%), less aggressive | Present (100%), **Most Aggressive** |
| **Phaeochromocytoma** | Present (50%) | Present (50%) |
| **Parathyroid Hyperplasia** | **Present** (10-20%) | **Absent** / Very Rare |
| **Physical Phenotype** | Normal appearance | **Marfanoid habitus**, Mucosal neuromas |
| **Genetic Mutation** | RET proto-oncogene (Exon 634) | RET proto-oncogene (Exon 918) |

---

### Diagnostic Workup

#### Biochemical Screening
1.  **Medullary Thyroid Carcinoma:**
    *   Serum [[calcitonin]] (Basal and stimulated by pentagastrin or calcium).
    *   Carcinoembryonic antigen (CEA) levels.
2.  **Phaeochromocytoma:**
    *   24-hour urinary metanephrines and catecholamines (VMA).
    *   Plasma free metanephrines (most sensitive).
3.  **Parathyroid:**
    *   Serum Calcium and [[Parathyroid Hormone]] (PTH) (usually normal in MEN 2B, but checked to exclude MEN 2A).

#### Genetic Testing
*   **RET Proto-oncogene analysis:** Essential for confirmation and for screening family members.
*   Screening of first-degree relatives should be mandatory.

#### Imaging
*   **Neck:** Ultrasound/CT for thyroid mass and cervical lymphadenopathy.
*   **Adrenals:** CT/MRI to rule out phaeochromocytoma.
*   **General:** MIBG scan or DOTA-PET scan for metastatic workup.

---

### Management Strategy

#### 1. Order of Treatment
If a patient has both MTC and Phaeochromocytoma, the **Phaeochromocytoma must be treated first**.
*   *Reason:* Surgery for thyroid without controlling the adrenal tumor can precipitate a hypertensive crisis and arrhythmia due to catecholamine surge during anesthesia.

#### 2. Management of Phaeochromocytoma
*   **Preparation:** Alpha-blockade (e.g., [[phenoxybenzamine]]) followed by Beta-blockade to control blood pressure and heart rate.
*   **Surgery:** Adrenalectomy (usually laparoscopic). If bilateral, bilateral adrenalectomy is performed with lifelong steroid replacement.

#### 3. Management of Medullary Thyroid Carcinoma (MTC)
*   **Surgical Resection:** Total thyroidectomy with central lymph node compartment dissection is the treatment of choice.
*   **Prophylactic Surgery:** Due to the extreme aggressiveness of MTC in MEN 2B:
    *   Prophylactic thyroidectomy is recommended **before 1 year of age** (infancy) in children carrying the genetic mutation.
*   **Follow-up:** Monitor serum calcitonin and CEA levels to detect recurrence.

---

### Mnemonic
**MEN 2B** = **2 P's, 1 M, 3 M's** (Alternative mnemonic)
*   **P**haeochromocytoma
*   **P**arafollicular cells (MTC)
*   **M**edullary Thyroid Carcinoma
*   **M**ucosal Neuromas
*   **M**arfanoid Habitus
*   **M**egacolon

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
