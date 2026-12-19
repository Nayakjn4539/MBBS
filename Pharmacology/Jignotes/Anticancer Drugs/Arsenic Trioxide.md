---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1295
---

# Arsenic Trioxide

### Arsenic Trioxide (ATO)

**Arsenic trioxide** (ATO) is a highly effective, targeted antineoplastic agent used primarily in the management of specific hematological malignancies. It is characterized by its unique mechanisms of inducing cellular differentiation and [[apoptosis]] in leukemic cells.

#### Clinical Indications
*   **Acute Promyelocytic Leukemia (APL):** ATO is the drug of choice and is highly effective for both newly diagnosed (low-risk) and relapsed APL characterized by the t(15;17) translocation. 
*   This translocation fuses the promyelocytic leukemia gene (PML) to the retinoic acid receptor alpha (RAR-$\alpha$).
*   It is frequently utilized in combination with **[[tretinoin]]** (All-trans retinoic acid or ATRA) to maximize complete response rates (which exceed 85% in relapsed patients).

#### Mechanism of Action
Arsenic trioxide exerts its cytotoxic and differentiating effects through multiple complex intracellular pathways:
1.  **Generation of [[Reactive Oxygen Species]] (ROS):**
    *   APL cells naturally possess high levels of ROS and are highly susceptible to further oxidative stress.
    *   ATO inhibits **thioredoxin reductase**, leading to a massive generation of ROS.
    *   It also directly inactivates **[[glutathione]]** and other sulfhydryl groups that normally scavenge free radicals, thereby aggravating oxidative damage to the tumor cells.
2.  **Degradation of Fusion Proteins:** ATO promotes the targeted degradation of the **PML-RAR$\alpha$ fusion protein**, effectively removing the block on normal leukocyte differentiation.
3.  **Induction of Apoptosis:** 
    *   Upregulates pro-apoptotic factors such as **p53**, **Jun kinase**, and **caspases** (activating the intrinsic apoptotic pathway).
    *   Downregulates antiapoptotic proteins, notably **bcl-2**.
    *   Binds to DNA binding domain mutants of p53, restoring wild-type transcriptional function to these mutant proteins.
4.  **Inhibition of Hedgehog signaling pathway:** ATO binds to transcription factors **GLI1** and **GLI2**, inhibiting hedgehog target gene expression.

> [!warning] Diagram Alert
> flowchart showing the multi-targeted mechanism of action of arsenic trioxide in acute promyelocytic leukemia cells including ros generation and pml-rar alpha degradation

#### Pharmacokinetics and Administration
*   **Route of Administration:** It is typically administered via a slow **intravenous infusion** (e.g., 0.15 mg/kg daily infused over 2 hours). 
*   **Duration of Therapy:** Given until remission is induced, up to a maximum of 2 months. Further consolidation treatments may be given after a gap.
*   **Half-life:** The elimination half-life ($t_{1/2}$) of ATO is 10 to 14 hours.

#### Adverse Effects and Toxicity
ATO therapy carries significant risks and requires stringent clinical monitoring. 

| System / Category | Specific Adverse Effects | Clinical Management & Monitoring |
| :--- | :--- | :--- |
| **Cardiovascular** | **QTc interval prolongation**, complete **[[atrioventricular block]]**, and **torsades de pointes** (potentially fatal). | Exclude patients with prolonged QTc or severe ventricular arrhythmias. Requires strict **electrocardiogram monitoring** and **electrolyte monitoring**. |
| **Hematological / Immune** | **Differentiation syndrome** (previously known as leukocyte maturation syndrome). Symptoms include pulmonary distress, effusions, fever, and dyspnea. | Life-threatening condition. Immediately treat with high-dose **[[Topical and Systemic Corticosteroids\|corticosteroids]]** (e.g., [[dexamethasone]]). |
| **Neurological** | **Encephalopathy**, specifically **Wernicke's encephalopathy**; dizziness; sensory disturbances; fatigue. | Administer parenteral **[[Vitamin B1\|thiamine]]**. |
| **Gastrointestinal** | Nausea, vomiting, abdominal pain. | Standard antiemetics and supportive care. |
| **Hepatic** | **Hepatotoxicity**. | Baseline and routine monitoring of hepatic function tests. |
| **Metabolic / Other** | **[[Diabetes Mellitus\|Hyperglycemia]]**, pruritus, malaise. | Monitor blood glucose. |
| **Oncogenic / Reproductive** | **Carcinogenesis** (risk of new primary malignancies) and **embryo-fetal toxicity** (teratogenicity). | Screen for secondary cancers; counsel both male and female patients to use highly effective contraception during and for 1 month after therapy. Avoid lactation. |

#### Easy to Remember Mnemonic
To easily recall the major adverse effects and clinical points of Arsenic Trioxide, use the mnemonic **ARSENIC**:
*   **A** - **Atrioventricular block** & Arrhythmias
*   **R** - **Reactive oxygen species** generation (key mechanism)
*   **S** - **Syndrome of differentiation** (treat with steroids)
*   **E** - **Encephalopathy** (Wernicke's, treat with thiamine)
*   **N** - **New primary malignancies** (carcinogenic)
*   **I** - **Intravenous infusion** with ECG monitoring
*   **C** - **Cardiac QTc prolongation**

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
