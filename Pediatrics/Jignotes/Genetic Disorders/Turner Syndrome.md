---
status: pending
tags: []
subject: Pediatrics
topic: Genetic Disorders
up: 455
---

# Turner Syndrome

Turner syndrome is a common chromosomal disorder affecting phenotypic females, characterized by the complete or partial absence of one X chromosome. It is a major cause of [[short stature]] and primary ovarian failure in girls, with an incidence of approximately 1 in 2000 to 1 in 2500 live female births.

#### Genetics and Etiology
*   **Most common karyotype:** 45,X (accounts for ~50% of cases).
*   **[[Mosaicism]]:** 45,X/46,XX or 45,X/47,XXX (accounts for ~20% of cases).
*   **Structural abnormalities:** Deletion of the short arm of the X chromosome (Xp deletion) or isochromosome 46,X,i(Xq).
*   **Y-chromosome material:** A small proportion of patients have a mosaic pattern including Y-chromosome material (45,X/46,XY), placing them at a high risk for developing a [[gonadoblastoma]]. 
*   **Etiology:** Arises from a non-disjunction event, mostly paternal in origin. Unlike autosomal trisomies, the incidence is **not** associated with advanced maternal age. A large majority of 45,X fetuses are spontaneously aborted during the first trimester.

---

#### Clinical Manifestations
The phenotype of Turner syndrome is highly variable. While classic cases are identified at birth, milder mosaic cases may only present in adolescence with [[delayed puberty]] or in adulthood with infertility.

> [!warning] Diagram Alert
> Body map illustrating the classic phenotypic features of Turner syndrome from head to toe

**1. Age-Specific Presentation**
*   **Intrauterine period:** Increased nuchal translucency, cystic hygroma, fetal hydrops.
*   **Neonatal period/Infancy:** Congenital lymphedema (puffiness over the dorsum of the hands and feet), loose skin folds at the nape of the neck.
*   **Childhood:** Growth failure (almost universal), short stature, learning disabilities (especially spatial/mathematical), recurrent [[otitis media]].
*   **Adolescence/Adulthood:** [[Primary amenorrhea]], lack of secondary sexual characteristics, hypergonadotropic hypogonadism, infertility. Adult stature is usually below 145 cm without intervention.

**2. Systemic and Phenotypic Features**
| System | Characteristic Findings |
| :--- | :--- |
| **Craniofacial** | Prominent narrow and high-arched palate, small mandible ([[micrognathia]]), epicanthic folds, low set ears, low posterior hairline. |
| **Musculoskeletal** | Webbed neck, broad shield-like chest with widely spaced and hypoplastic nipples, increased carrying angle at the elbow (cubitus valgus), short fourth metacarpals and metatarsals, medial tibial exostosis. |
| **Cardiovascular** | Bicuspid aortic valve (most common), coarctation of the aorta (classic, most frequent major lesion), [[mitral valve prolapse]], partial anomalous pulmonary venous return (PAPVR), risk of aortic dissection. |
| **Renal & Genitourinary** | Horseshoe kidney, duplication of the renal pelvis, renal agenesis, streak ovaries (fibrous stroma replacing normal ovarian tissue), hypoplastic uterus. |
| **Endocrine** | [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]] (autoimmune), [[diabetes mellitus]], delayed puberty. |
| **Dermatological** | Multiple pigmented nevi, [[lymphedema]]. |

---

#### Diagnosis and Investigations
The diagnosis should be considered in any girl presenting with unexplained short stature, delayed puberty, or classic dysmorphic features. 

*   **Karyotyping:** The confirmatory and gold-standard test. Performed on peripheral blood lymphocytes.
*   **Hormonal Profile:** 
    *   Elevated [[follicle-stimulating hormone]] (FSH) and [[luteinizing hormone]] (LH) levels (especially apparent after 8–9 years of age). 
    *   Low serum [[estrogen]] levels. 
*   **Radiological Evaluation:**
    *   **Echocardiography (ECHO):** Crucial to rule out coarctation of the aorta and bicuspid aortic valve.
    *   **Pelvic [[Ultrasonography]]:** Reveals hypoplastic uterus and bilateral streak ovaries.
    *   **Abdominal Ultrasonography:** To rule out structural renal anomalies like horseshoe kidney.
*   **Other tests:** Baseline thyroid profile, fasting blood sugar or oral glucose tolerance test, and [[audiometry]] (to screen for [[sensorineural hearing loss]] and conductive hearing loss).

---

#### Management 
The management of a child with Turner syndrome requires a multidisciplinary approach involving pediatric endocrinologists, cardiologists, and psychologists.

*   **Growth Promotion:**
    *   **Recombinant human growth hormone (rhGH):** Recommended for treating short stature. Initiated as soon as growth failure is documented. May increase final adult height by 8–10 cm.
    *   **Oxandrolone:** A weak androgen that may be added to GH therapy in older girls to further boost height velocity.
*   **Pubertal Induction and Maintenance:**
    *   **Estrogen replacement therapy:** Initiated around 12-14 years of age to mimic normal puberty and prevent osteoporosis. Usually started at very low doses and gradually increased.
    *   **Cyclical Progesterone:** Added 6-12 months after starting estrogen, or when breakthrough bleeding occurs, to induce regular withdrawal bleeding and protect the endometrial lining.
*   **Surgical Management:**
    *   **Prophylactic gonadectomy:** Strictly indicated if Y-chromosome material is detected on the karyotype, due to the high risk of malignant transformation into a gonadoblastoma.
*   **Ongoing Surveillance:**
    *   Annual monitoring of blood pressure (risk of hypertension).
    *   Periodic echocardiography and MRI (for aortic root dilation/dissection).
    *   Annual screening for hypothyroidism (TSH, free T4) and [[celiac disease]].
    *   Regular dental and audiometry reviews.

---

#### Mnemonic for Turner Syndrome Features
**TURNER**
*   **T** - **T**all? No, Short stature
*   **U** - **U**nderdeveloped ovaries (streak ovaries)
*   **R** - **R**enal anomalies (horseshoe kidney)
*   **N** - **N**eck webbing & **N**ipples widely spaced
*   **E** - **E**dema of hands and feet (in neonates)
*   **R** - **R**eproductive failure (primary amenorrhea)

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
