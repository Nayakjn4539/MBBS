---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 502
---

# Drug Induced Thrombocytopenia

# Drug-Induced Thrombocytopenia

### Overview
Drug-induced thrombocytopenia is a coagulation disorder characterized by a significant reduction in the platelet count following the administration of specific medications. It presents primarily as a bleeding diathesis and resolves upon the discontinuation of the offending agent. 

### Pathogenesis
The mechanisms by which drugs induce [[Drug Induced Thrombocytopenia|thrombocytopenia]] are broadly divided into two major categories:

#### 1. Bone Marrow Suppression (Non-Immune Mechanism)
*   Certain drugs directly suppress megakaryopoiesis in the bone marrow, leading to a decreased production of [[platelets]].
*   **Examples:** Chemotherapeutic agents (e.g., [[alkylating agents]], anthracyclines), [[thiazide diuretics]], and alcohol.
*   This toxic effect is typically dose-dependent and predictable.

#### 2. Immune-Mediated Destruction
*   The drug or its metabolite acts as a hapten and binds to a platelet membrane glycoprotein, creating a novel antigen or neoantigen.
*   The immune system mounts a response, producing drug-dependent IgG antibodies.
*   These antibodies bind to the platelet-drug complex, leading to premature destruction of the platelets by [[macrophages]] in the reticuloendothelial system (spleen and liver).
*   The platelet essentially acts as an "innocent bystander" that gets destroyed in the immunological crossfire.
*   **Examples:** Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine, sulfa compounds, [[D-penicillamine]], tolbutamide, [[acetazolamide]], and [[carbamazepine]].

### Common Implicated Drugs
To remember the common drugs causing immune thrombocytopenia, use the following mnemonic:

**Mnemonic: P-A-C-T-S**
*   **P** - Penicillamine / Phenytoin
*   **A** - Antibiotics (especially Sulfa compounds)
*   **C** - Carbamazepine / Chemotherapeutic agents
*   **T** - Thiazide diuretics / Tolbutamide
*   **S** - [[Aspirin (Acetyl Salicylic Acid)|Salicylates]]

### Heparin-Induced Thrombocytopenia (HIT)
Heparin-induced thrombocytopenia (HIT) is a unique, severe, and potentially life-threatening variant of drug-induced thrombocytopenia. Unlike other forms that cause bleeding, HIT paradoxically leads to a severe prothrombotic state.

> [!warning] Diagram Alert
> flowchart showing the sequence of events from heparin administration to the formation of PF4-heparin-IgG immune complexes leading to platelet activation thrombosis and subsequent thrombocytopenia

#### Pathogenesis of HIT
1.  **Initial Trigger:** Administration of unfractionated heparin (less common with low-molecular-weight heparin).
2.  **Antigen Formation:** Platelet factor 4 (PF4) is a normal protein stored in platelet alpha granules and released upon mild platelet activation. When administered, [[heparin]] binds to PF4, causing a conformational change that exposes a neoantigen.
3.  **Antibody Generation:** The patient's immune system produces IgG antibodies targeting this heparin-PF4 complex.
4.  **Platelet Activation:** The PF4-heparin-IgG immune complex binds to Fc receptors on the surface of circulating platelets. This cross-links the receptors, causing massive platelet activation and aggregation.
5.  **Thrombocytopenia:** The activated and antibody-coated platelets are rapidly cleared from the circulation by splenic macrophages, leading to a drop in the platelet count.
6.  **Thrombosis:** Widespread platelet activation leads to the release of more PF4 (perpetuating the cycle) and the formation of platelet-rich thrombi. Furthermore, antibodies can bind to PF4-like molecules on [[Mechanisms maintining Fluidity of Blood|endothelial cells]], causing endothelial injury and further promoting the coagulation cascade.

#### Clinical Features of HIT
*   **Onset:** Typically 5 to 14 days after starting heparin therapy.
*   **Thrombocytopenia:** A drop in platelet count by >50% from baseline.
*   **Thrombosis (White Clot Syndrome):** Paradoxically, patients present with severe thrombotic complications rather than bleeding.
    *   *Venous thrombosis:* [[Deep vein thrombosis]], [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]].
    *   *Arterial thrombosis:* Can cause limb ischemia (gangrene), stroke, or [[Myocardial Infarction)|myocardial infarction]].

### General Clinical Features of Drug-Induced Thrombocytopenia
*(Excluding HIT, which predominantly presents with thrombosis)*
*   Spontaneous appearance of petechiae (1-2 mm pinpoint hemorrhages).
*   [[Hemorrhagic Disorders|Purpura]] and large ecchymoses (bruises).
*   Bleeding from mucosal surfaces: epistaxis, bleeding gums, [[hematuria]], or melena.

### Laboratory Diagnosis

| Investigation | Findings in Drug-Induced Thrombocytopenia |
| :--- | :--- |
| **Complete Blood Count (CBC)** | Isolated decrease in platelet count (< 150,000/µL). Other cell lines usually normal unless there is generalized marrow suppression. |
| **Peripheral Blood Smear** | Reduced number of platelets. Normal red blood cell and white blood cell morphology. |
| **Bleeding Time (BT)** | Prolonged (due to reduced platelet count). |
| **Prothrombin Time (PT) / Activated Partial Thromboplastin Time (aPTT)** | Normal (coagulation factors are unaffected). |
| **Bone Marrow Aspiration** | Shows normal or increased numbers of megakaryocytes in immune-mediated destruction; decreased in marrow suppression. |
| **Specific Tests for HIT** | Demonstration of anti-PF4-heparin antibodies (via ELISA or serotonin release assay). |

### Treatment and Management
1.  **Immediate Cessation:** The most critical step is to immediately stop the administration of the suspected offending drug. Platelet counts typically begin to recover within days of withdrawal.
2.  **For HIT specifically:**
    *   Discontinue all forms of heparin immediately (including heparin flushes).
    *   Initiate alternative, non-heparin anticoagulation to manage the high risk of thrombosis.
    *   Preferred agents include [[direct thrombin inhibitors]] (e.g., argatroban, bivalirudin) or Factor Xa inhibitors (e.g., fondaparinux).
    *   Avoid platelet transfusions in HIT, as providing more platelets can fuel the prothrombotic fire.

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
