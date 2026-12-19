---
status: pending
tags: []
subject: Pediatrics
topic: Genetic Disorders
up: 454
---

# Down Syndrome

### Down Syndrome ([[Chromosomal Abnormalities|Trisomy 21]])

Down Syndrome is the most common chromosomal disorder and genetic cause of [[Somatotropes|intellectual disability]], caused by the presence of an extra copy of chromosome 21. 

#### Epidemiology and Genetics
*   **Incidence:** Approximately 1 in 800 to 1 in 1000 live births.
*   **Risk Factor:** Advanced maternal age significantly increases the risk (e.g., 1:1550 at 15–29 years vs. 1:50 after 45 years).
*   **Cytogenetics/Pathogenesis:** 
    *   **Maternal meiotic non-disjunction (95%):** Failure of chromosomal separation during meiosis, leading to three free copies of chromosome 21.
    *   **Robertsonian translocation (4%):** Usually involves chromosomes 14 and 21, i.e., t(14;21) or t(21;21).
    *   **[[Mosaicism]] (1%):** Post-zygotic mitotic non-disjunction resulting in a mixture of normal (46) and abnormal (47) cell lines. Typically presents with a milder phenotype.

> [!warning] Diagram Alert
> flowchart showing the three genetic mechanisms of down syndrome (non-disjunction, translocation, mosaicism) and their respective percentages

#### Clinical Features (Phenotype)

**1. General & Central Nervous System**
*   Moderate to severe intellectual disability (average IQ is 60).
*   Profound neonatal hypotonia (floppy infant).
*   Delayed developmental milestones.
*   High risk of premature [[Alzheimer's disease]] in adulthood.

**2. Craniofacial Dysmorphism**
*   Brachycephaly with a flat occiput.
*   Flat facial profile and flat nasal bridge.
*   **Eyes:** Up-slanting palpebral fissures (mongoloid slant), prominent epicanthic folds, and Brushfield spots (speckled iris ring).
*   **Ears:** Small, low-set, and dysplastic ears.
*   **Mouth:** Open mouth appearance with a protruding, furrowed [[macroglossia]] (large tongue) and a narrow, short palate.

**3. Limbs and Skeleton**
*   Short, stubby hands and fingers.
*   **Simian crease:** Single transverse palmar crease.
*   **Clinodactyly:** In-curving of the 5th finger due to hypoplasia of the middle phalanx.
*   **Sandal gap:** Increased cleft between the 1st and 2nd toes.

#### Systemic Associations and Complications

| System | Associated Pathologies |
| :--- | :--- |
| **Cardiovascular** (>50% cases) | **Atrioventricular septal defect (AVSD) / Endocardial cushion defect** (Most common). Also [[Ventricular septal defect]] (VSD), Atrial septal defect (ASD), [[Pathology/Jignotes/Heart/Tetralogy of Fallot\|Tetralogy of Fallot]], and [[Patent ductus arteriosus]]. |
| **Gastrointestinal** | **Duodenal atresia** (presents with double bubble sign on X-ray). Increased incidence of Hirschsprung's disease and imperforate anus. |
| **Endocrine** | **[[Congenital hypothyroidism]]**, autoimmune thyroiditis, and tendency for obesity. |
| **Hemato-Oncology** | **Transient myeloproliferative disorder (TMD)** in neonates. High risk of leukemias (15-20x higher), notably **[[Acute lymphoblastic leukemia]] (ALL)** and **[[Acute myeloid leukemia]] (AML)**. Neonatal [[polycythemia]]. |
| **Musculoskeletal** | **Atlantoaxial instability** (10-30%), which can lead to spinal cord compression. |
| **ENT & Respiratory** | Glue ear, chronic [[serous otitis media]], and obstructive sleep apnea (due to large tonsils/adenoids and glossoptosis). |

*Mnemonic for major features of Down Syndrome:*
**DOWN**
**D**ecreased AFP / **D**uodenal atresia
**O**utward (upward) eye slant
**W**hite spots on iris (Brushfield spots)
**N**uchal translucency increased / **N**otable hypotonia

#### Screening and Diagnosis

**1. Antenatal Screening**
*   **First Trimester (11-14 weeks):** Ultrasound shows increased **nuchal translucency** and an absent nasal bone.
*   **Second Trimester Maternal Serum Screening (16 weeks):** 
    *   *Triple/Quadruple Test:* Characterized by **High hCG**, **High Inhibin A**, **Low [[Alpha Fetoprotein|Alpha-fetoprotein]] (AFP)**, and **Low unconjugated estriol**.
*   **Non-invasive prenatal screening (NIPS):** Next-generation sequencing evaluating maternal blood for fetal DNA with high predictive value.

**2. Antenatal Definitive Diagnosis**
*   **Chorionic villous sampling (CVS)** at 10–12 weeks.
*   **[[Amniotic Fluid|Amniocentesis]]** at 16–18 weeks for fetal karyotyping.

**3. Postnatal Diagnosis**
*   Clinical suspicion confirmed by **Karyotyping**.
*   Rapid tests like **[[Fluorescence in situ hybridization]] (FISH)** using specific probes for chromosome 21 allow confirmation within 24-48 hours.

> [!warning] Diagram Alert
> algorithm for antenatal screening and diagnostic confirmation of down syndrome

#### Management and Surveillance Protocol

A multidisciplinary approach is essential. The child requires regular follow-up to monitor for predictable complications:
*   **General:** Early stimulation, physiotherapy, occupational therapy, and speech therapy. Monitor height and weight on condition-specific growth charts.
*   **Cardiac:** Echocardiography at initial contact to rule out AVSD/VSD.
*   **Thyroid:** [[Thyroid function tests]] (T4 and TSH) in the neonatal period, every 6 months in infancy, and annually thereafter.
*   **Ophthalmology & Audiology:** Annual screening for cataracts, refractive errors, squint, and hearing loss.
*   **Orthopedic:** Lateral neck radiograph between 3-5 years (or prior to surgery/sports) to screen for atlantoaxial instability.
*   **Hematology:** Screen for leukemia (CBC) twice a year in the first year and monitor as needed.
*   **Counseling:** Sensitive, positive, and direct communication with parents regarding training, education, and social integration.

#### Genetic Counseling and Recurrence Risk
Recurrence risk counseling strictly depends on the cytogenetic analysis of the affected child:
*   **Non-disjunction (Trisomy 21):** Recurrence risk is ~1% (if maternal age is <35 years).
*   **Translocation Down Syndrome:** Karyotyping of parents is mandatory. 
    *   If the mother is the carrier of the balanced translocation (e.g., t(14;21)), the recurrence risk is ~10%.
    *   If the father is the carrier, the recurrence risk is 4-5%.
    *   If either parent carries a **t(21q;21q)** balanced translocation, the recurrence risk is **100%** for viable pregnancies.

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
