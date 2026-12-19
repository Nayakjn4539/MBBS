---
status: pending
tags: []
subject: Community medicine
topic: Genetics And Health
up: 543
---

### **Prevention of Genetic Diseases**

The prevention of genetic diseases relies on a multifaceted approach spanning from pre-conceptional planning to post-natal rehabilitation. The preventive and social measures can be broadly classified into four major levels of prevention.

**Mnemonic to remember the core strategies:** 
*“<u>**E**</u>very <u>**E**</u>xcellent <u>**G**</u>eneticist <u>**S**</u>eeks <u>**E**</u>arly <u>**R**</u>esults”*
1. **E**ugenics
2. **E**uthenics
3. **G**enetic Counseling 
4. **S**pecific Protection
5. **E**arly Diagnosis & Treatment
6. **R**ehabilitation

---

#### **1. Health Promotional Measures (Primary Prevention)**

**A. Eugenics**
Sir Francis Galton proposed the term *Eugenics* for the science aiming to improve the genetic endowment of the human population.
*   **Negative Eugenics:** Aims to reduce the frequency of hereditary diseases and disabilities in the community as low as possible. This is achieved by discouraging reproduction among individuals with serious hereditary diseases (e.g., through contraception, sterilization, or medical termination of pregnancy).
*   **Positive Eugenics:** Aims to improve the genetic composition by encouraging carriers of desirable genotypes to assume the burden of parenthood (e.g., via targeted demographic analyses, in-vitro fertilization, and egg transplants). 

**B. Euthenics**
Mere improvement of the genotype is useless unless the improved genotype is given access to a suitable environment. 
*   **Euthenics** refers to environmental manipulations that enable genes to express themselves optimally (e.g., providing environmental stimulation to mildly mentally retarded children to improve their IQ).

| Feature | Eugenics | Euthenics |
| :--- | :--- | :--- |
| **Focus** | Genetic manipulation | Environmental manipulation |
| **Strategy** | Pre-genetic improvisation | Post-genetic improvisation |
| **Examples** | Avoiding reproduction in defective traits | Special education, sanitation, housing |

**C. Genetic Counseling**
The most immediate and practical service that genetics renders to medicine. 

> [!warning] Diagram Alert
> Flowchart depicting the pathways and outcomes of Prospective vs. Retrospective Genetic Counseling

| Type of Counseling | Description | Clinical Utility |
| :--- | :--- | :--- |
| **Prospective** | Identifying heterozygous individuals by screening *before* marriage or pregnancy and explaining the risks of marrying another heterozygote. | True prevention of diseases like Sickle cell anemia and Thalassemia. |
| **Retrospective** | Advice sought *after* a hereditary disorder has already occurred within the family (e.g., birth of a mentally retarded child). | Prevention of subsequent affected births via contraception, pregnancy termination, or sterilization. |

**D. Other Genetic Preventive Measures**
*   **Avoiding Consanguineous Marriages:** Blood relatives marrying increases the risk of traits controlled by recessive genes (e.g., Albinism, Alkaptonuria, Phenylketonuria) and polygenes. Lowering consanguinity rates protects community genetics.
*   **Avoiding Late Marriages:** Advanced maternal age sharply increases the risk of chromosomal anomalies like Trisomy 21 (Down's syndrome). 
    *   *Clinical Data:* The risk of Down's syndrome for a mother at age 20 is **1 in 3,000**; by age 40, it skyrockets to **1 in 40**.

---

#### **2. Specific Protection (Primary Prevention)**

*   **Protection against Mutagens:** Protecting individuals (especially pregnant women) against mutagens like X-rays, ionizing radiations, and chemical mutagens. *Elective X-rays must be strongly avoided in the first trimester*.
*   **Prevention of Rh-Hemolytic Disease:** Administering **Anti-D globulin** to an Rh-negative mother carrying an Rh-positive fetus prevents isoimmunization. It is administered at 28 weeks of gestation and within 72 hours of delivery or abortion.

---

#### **3. Early Diagnosis and Prompt Treatment (Secondary Prevention)**

**A. Detection of Genetic Carriers**
Identifying healthy carriers of genetic disorders (inborn errors of metabolism) allows for early intervention.
*   *Example:* Female carriers of **Duchenne Muscular Dystrophy** (an X-linked disorder) can be detected by elevated levels of serum creatine kinase.

**B. Prenatal Diagnosis**
Allows the option of therapeutic abortion for severe defects.
*   **Amniocentesis:** Done optimally between **14–16 weeks** of pregnancy. Used for culturing fetal cells to detect chromosomal anomalies (e.g., Down's syndrome) and testing amniotic fluid for metabolic defects (e.g., Alpha-fetoprotein for neural tube defects).
*   **Chorionic Villus Sampling (CVS):** Allows earlier prenatal diagnosis at **9 to 11 weeks** of pregnancy to determine chromosome status.
*   **Ultrasound:** For visualizing structural anomalies.

**C. Screening of Newborn Infants (Neonatal Screening)**
Routine screening allows for immediate medical or dietary intervention, preventing irreversible damage.
*   **Phenylketonuria (PKU):** Screened via the **Guthrie test** (heel-prick blood sample collected 7–10 days after birth). *Treatment:* Phenylalanine-free diet.
*   **Congenital Hypothyroidism:** Measured via cord blood T4 or TSH levels. *Treatment:* Thyroid hormone replacement.

**D. Recognizing Pre-clinical Cases**
Detecting latent genetic diseases in relatives of known patients.
*   *Examples:* Phenylalanine tolerance test for PKU heterozygotes, Glucose tolerance test for siblings of diabetics, checking serum uric acid for gout suspects.

---

#### **4. Disability Limitation and Rehabilitation (Tertiary Prevention)**

When a genetic disease has already manifested, measures are taken to limit disability and integrate the patient into society.
*   **Medical/Surgical measures:** Reconstructive surgeries for spina bifida, administering antihemophilic globulin for hemophilia, or blood transfusions in thalassemia.
*   **Rehabilitation:** Providing physical, mental, and social restoration. Examples include establishing schools for the blind or deaf, providing orthotic devices, and specialized occupational therapy so the patient can lead a productive life. 

***Clinical Relevance:*** *Early intervention alters the prognosis of genetic disorders drastically. For instance, initiating a low-phenylalanine diet in a PKU-positive neonate completely prevents the severe mental retardation that would otherwise invariably occur.*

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
