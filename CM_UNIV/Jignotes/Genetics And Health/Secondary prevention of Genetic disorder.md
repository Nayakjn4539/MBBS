---
status: Exam2
tags: []
subject: Community medicine
topic: Genetics And Health
up: 541
---

# Secondary prevention of Genetic disorder

### <u>**Secondary Prevention of Genetic Disorders**</u>

Secondary prevention of genetic disorders aims to halt the progress of a genetic disease at its incipient stage and prevent complications. Because the genetic transmission itself may be difficult to prevent completely, early diagnosis and prompt medical or surgical treatment form the cornerstone of this level of prevention. 

By detecting the defect early, appropriate measures can be taken to reduce or eliminate the phenotypic expression of the genetic disorder.

**Mnemonic to remember the core approaches:**
**D**octors **P**refer **S**creening **R**egularly
*   **D** – **D**etection of genetic carriers
*   **P** – **P**renatal diagnosis
*   **S** – **S**creening of newborn infants
*   **R** – **R**ecognizing pre-clinical cases

---

#### **1. Detection of Genetic Carriers**
It is now possible to identify healthy carriers (heterozygotes) of numerous genetic disorders, particularly inborn errors of metabolism.
*   *Duchenne Muscular Dystrophy (X-linked):* Female carriers can be detected by elevated levels of serum creatine kinase (in about 80% of carriers).
*   *Other recognizable carrier states:* Haemophilia, Phenylketonuria (PKU), and Galactosaemia.
*   *Limitation:* In some conditions (like alkaptonuria), no method has yet been found to distinguish carriers.

#### **2. Prenatal Diagnosis**
Advanced techniques have made it possible to diagnose chromosomal anomalies, structural defects, and metabolic disorders *in utero*. This allows parents the option of therapeutic abortion if severe defects are detected. 

*   **Amniocentesis:** Performed early in pregnancy (around 14–16 weeks) when abortion of an affected fetus is still feasible. Fetal cells from amniotic fluid are cultured and karyotyped to diagnose chromosomal anomalies, and biochemical analysis detects metabolic defects.
*   **Chorionic Villus Sampling (CVS):** Allows earlier prenatal diagnosis at 9 to 11 weeks of pregnancy to determine chromosomal status.
*   **Maternal Serum Alpha-Fetoprotein (AFP):** Widespread screening tool used to detect neural tube defects. 
*   **Ultrasound (Sonography):** Used to visualize the fetus and directly detect structural and congenital abnormalities.

> [!warning] Diagram Alert
> Flowchart illustrating the timeline of prenatal diagnostic interventions from 9 weeks (CVS) to 16 weeks (Amniocentesis)

##### **Table: Indications and Methods for Prenatal Diagnosis**

| **Indications for Prenatal Diagnosis** | **Diagnostic Methods Used** |
| :--- | :--- |
| Advanced maternal age (≥ 35 years) | Cytogenetics (Amniocentesis, CVS) |
| Previous child with chromosomal aberration or neural tube defect | Cytogenetics (Amniocentesis, CVS) |
| Parents with known chromosomal translocation | Cytogenetics (Amniocentesis, CVS) |
| Biochemical / Metabolic disorders | Protein assay, DNA diagnosis |
| Congenital anomalies | Sonography, Fetoscopy |
| Need to determine sex (for sex-linked diseases) | Cytogenetics (Amniocentesis) |

#### **3. Screening of Newborn Infants**
Neonatal screening aims to detect infants with treatable genetic and metabolic abnormalities so that intervention can begin before irreversible damage occurs. Routine biochemical screening usually involves heel-prick blood samples collected on filter paper (Guthrie card) 5–10 days after birth.

*   **Phenylketonuria (PKU):** Guthrie test detects raised serum phenylalanine. Low phenylalanine diet prevents severe mental retardation.
*   **Congenital Hypothyroidism:** Screened via radioimmunoassays of T4 or TSH from cord blood. Prompt medical treatment in the first 1-2 months of life prevents severe mental retardation.
*   **Congenital Dislocation of the Hip:** Physical manipulation (Ortolani/Barlow tests) done at 6-14 days and monthly until 4 months. Early diagnosis allows simple correction before the child begins to stand.
*   **Other conditions routinely screened:** Sickle cell disease (via hemoglobin electrophoresis), Cystic fibrosis, Duchenne muscular dystrophy, and G6PD deficiency.

#### **4. Recognizing Pre-Clinical Cases**
Identifying individuals who have the genetic trait before the disease manifests clinically helps in timely prevention of complications.
*   *Phenylketonuria:* Heterozygotes detected by a phenylalanine tolerance test.
*   *Diabetes Mellitus:* Glucose tolerance test in siblings/relatives of diabetics reveals impaired glucose tolerance early.
*   *Acholuric Jaundice (Hereditary Spherocytosis):* Can be revealed in asymptomatic relatives via blood tests.
*   *Gout:* A raised serum uric acid level arouses early suspicion in relatives of a gout patient.

---

### **Clinical Relevance and Prompt Treatment**
The ultimate goal of secondary prevention is to institute *appropriate medical or surgical treatment* to prevent mortality or severe morbidity. 
*   **Medical interventions:** Supplying the missing protein (e.g., insulin in diabetes, anti-hemophilic globulin for hemophilia, repeated blood transfusions in thalassemia) or initiating appropriate dietary control (e.g., eliminating substrate intake that cannot be metabolized, like phenylalanine in PKU).
*   **Surgical interventions:** Procedures such as splenectomy in essential thrombocytopenic purpura, or timely surgery for children with congenital pyloric stenosis or retinoblastoma can be life-saving.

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
