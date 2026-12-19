---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 314
---

# Contra-Indications of Contraceptives

### Major Medical Contraindications

The use of [[Hormone Replacement Therapy]] and [[Hormonal Contraceptives]] containing [[Estrogen]] and [[Progestins]] carries specific risks that necessitate avoiding their use in certain clinical conditions.

> [!warning] Diagram Alert
> Flowchart depicting the screening process and differentiating absolute vs. relative contraindications for combined oral contraceptive pills

#### 1. Cardiovascular and Cerebrovascular Conditions
*   **Thromboembolism and [[Thrombosis]]:** The Estrogen component in [[Oral Contraceptive Pills]] is directly responsible for increasing the risk of thromboembolism. Therefore, a history of or active thrombosis is an absolute contraindication for these agents.
*   **Cerebral stroke:** A history of cerebral stroke strictly contraindicates the use of these drugs due to the thrombogenic potential of the hormonal formulation.

#### 2. Hepatic Conditions
*   **Active liver disease:** The administration of Oral Contraceptive Pills is contraindicated in patients suffering from active liver disease because the liver extensively metabolizes these hormones, and compromised hepatic function can lead to severe toxicity and accumulation. 

#### 3. Neurological Conditions
*   **[[Migraine]]:** The presence of migraine is a clear contraindication for the use of Oral Contraceptive Pills. Hormonal fluctuations and the vascular effects of Estrogen can exacerbate migraine attacks and significantly increase the risk of ischemic vascular events.

#### 4. Hormone-Dependent Malignancies
*   **[[Breast Cancer]] and Uterine Cancer:** Exposure to exogenous Estrogen and Progestins is contraindicated in patients with a history of or active breast cancer or uterine cancer, as these therapies can stimulate the proliferation of hormone-responsive tumor cells.

#### Summary Table of Medical Contraindications

| System/Organ | Contraindicating Condition | Rationale / Implicated Component |
| :--- | :--- | :--- |
| **Cardiovascular** | Thromboembolism / Thrombosis | Driven primarily by the Estrogen component. |
| **Cerebrovascular** | Cerebral stroke | Increased risk of vascular occlusion. |
| **Hepatic** | Active liver disease | Impaired hormone metabolism. |
| **Neurological** | Migraine | Risk of exacerbation and severe vascular complications. |
| **Oncological** | Breast Cancer / Uterine Cancer | Hormones can fuel the growth of hormone-receptor-positive tumors. |

> **Mnemonic for Major Contraindications:**
> **T**ake **C**are **B**efore **M**aking **L**ove
> *   **T**hromboembolism / **T**hrombosis
> *   **C**erebral stroke
> *   **B**reast cancer
> *   **M**igraine
> *   **L**iver disease (Active)

### Drug Interactions Causing Contraceptive Failure

Certain medications act as potent enzyme inducers in the liver, accelerating the metabolism of Hormonal Contraceptives and rendering them ineffective. In patients requiring these drugs, hormonal contraception is relatively contraindicated or necessitates a change in the method of contraception (e.g., switching to non-hormonal barrier methods).

#### 1. Antiseizure Medications
Women of childbearing potential with [[epilepsy]] require careful assessment because several antiseizure medications increase the clearance of hormonal components. This metabolic induction causes contraceptive failure regardless of the delivery system used (e.g., contraceptive patch, vaginal ring, contraceptive implants, or Oral Contraceptive Pills).
*   **Implicated Drugs:** [[Phenytoin]], Phenobarbital, [[Carbamazepine]], [[Topiramate]], [[Oxcarbazepine]], [[Rufinamide]], and Clobazam.

#### 2. Antitubercular Therapy
*   **[[Rifampicin]] (Rifampin):** A powerful enzyme inducer used in [[Tuberculosis#Pulmonary Tuberculosis|pulmonary tuberculosis]] treatment regimens. Co-administration with Oral Contraceptive Pills drastically reduces the levels of Estrogen and Progestins, leading to the absence of withdrawal bleeding and a high risk of unwanted pregnancy.

#### 3. Antibiotics
*   **[[Erythromycin]]:** Co-administration with certain antibiotics such as erythromycin can also lead to Oral Contraceptive Pill failure, necessitating a change to alternative protective measures like condoms.

#### Summary Table of Drug Interactions

| Drug Class | Specific Drugs | Mechanism | Clinical Consequence |
| :--- | :--- | :--- | :--- |
| **Antiseizure Medications** | Phenytoin, Phenobarbital, Carbamazepine, Topiramate | Hepatic [[Gamma-glutamyl transferase\|enzyme induction]] | Contraceptive failure across all delivery forms. |
| **Antitubercular Drugs** | Rifampicin | Hepatic enzyme induction | Risk of unintended pregnancy during TB treatment. |
| **Antibiotics** | Erythromycin | Altered drug metabolism | Contraceptive failure. |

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
