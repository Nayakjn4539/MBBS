---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 130
---
# Thyroid Gland - De-Quervain's Thyroiditis


### Synonyms
*   Subacute Granulomatous Thyroiditis
*   Giant Cell Thyroiditis
*   Viral Thyroiditis
*   Pseudotuberculous Thyroiditis

### Definition
De-Quervain's Thyroiditis is a self-limiting, inflammatory condition of the [[thyroid gland]], characterized by pain, swelling, and systemic symptoms. It typically follows a viral infection and follows a predictable clinical course of transient hyperthyroidism followed by hypothyroidism and eventual recovery.

### Aetiology
The exact cause is viral or post-viral.
*   **Viral Trigger:** Often follows an upper respiratory tract infection (URTI). Implicated viruses include:
    *   [[Mumps virus]]
    *   [[Coxsackie virus]]
    *   [[Adenovirus]]
    *   [[Influenza virus]]
    *   [[Measles virus]]
*   **Genetic Predisposition:** Strong association with **HLA-B35**.

### Pathology
*   **Gross:** The gland is moderately enlarged, firm, and may be adherent to surrounding structures due to peri-thyroiditis.
*   **Microscopy:** 
    *   Destruction of the thyroid parenchyma.
    *   Infiltration by **neutrophils**, **lymphocytes**, and **histiocytes**.
    *   **Characteristic Feature:** Presence of **multinucleated giant cells** (foreign body type) surrounding fragments of colloid (hence the name "Giant Cell Thyroiditis").
    *   Formation of granulomas resembling tubercles (but no caseation).

### Clinical Features
The condition is most common in women aged 20-40 or middle-aged adults.

#### 1. Systemic Symptoms (Prodrome)
*   History of preceding sore throat or URTI.
*   Fever, malaise, and fatigue.
*   Myalgia (flu-like symptoms).

#### 2. Local Symptoms
*   **Pain:** Pain in the anterior neck is the cardinal symptom.
    *   It may radiate to the ear, jaw, or occiput.
    *   Aggravated by swallowing (odynophagia) or turning the head.
*   **Swelling:** A firm, tender, diffuse, or irregular enlargement of one or both thyroid lobes.

#### 3. Thyroid Function Phases
The disease typically progresses through four distinct phases over 3-6 months:

| Phase | Pathophysiology | Clinical Status | Duration |
| :--- | :--- | :--- | :--- |
| **1. Acute/Thyrotoxic** | Destruction of follicles releases stored pre-formed hormones (T4, T3) into circulation. | **Hyperthyroidism:** Palpitations, tremors, heat intolerance, sweating, nervousness. | 3-6 weeks |
| **2. Euthyroid** | Stored hormone is depleted; inflammation subsides. | Asymptomatic (transient). | 1-3 weeks |
| **3. Hypothyroid** | Follicular cells are damaged and cannot synthesize new hormone; stored hormone is exhausted. | **Hypothyroidism:** Lethargy, weight gain, cold intolerance. | Weeks to months |
| **4. Recovery** | Follicular regeneration occurs; pituitary-thyroid axis normalizes. | **Euthyroid:** Complete recovery in >90% of cases. | Permanent in rare cases |

> [!warning] Diagram Alert
> Graph showing the timeline of Thyroid Hormone levels (T3/T4) initially spiking (toxic phase), then dropping below normal (hypothyroid phase), and finally normalizing, inversely mirrored by TSH levels

### Diagnosis and Investigations

*   **Erythrocyte Sedimentation Rate (ESR):** Markedly elevated, often >90-100 mm/hour. This is a hallmark of the active phase.
*   **Thyroid Function Tests (TFTs):**
    *   *Thyrotoxic Phase:* Elevated T3 and T4, suppressed [[Thyroid-Stimulating Hormone|TSH]].
    *   *Hypothyroid Phase:* Low T3 and T4, elevated TSH.
*   **Thyroid Antibodies:** Usually absent or low titer. This helps differentiate it from [[Hashimoto Thyroiditis\|Hashimoto's thyroiditis]] or [[Graves Disease|Graves' disease]].
*   **Radioactive Iodine Uptake (RAIU):** 
    *   **Suppressed/Low Uptake (<5%):** This is the diagnostic key. The damaged follicular cells cannot trap iodine, even though serum hormone levels are high (due to leakage). This is distinct from Graves' disease where uptake is high.
*   **Ultrasonography:** Shows focal or diffuse hypoechoic areas with reduced vascularity (unlike the hypervascularity of Graves').
*   **FNAC:** Reveals giant cells, lymphocytes, and neutrophils.

### Differential Diagnosis

| Condition | Pain | ESR | RAI Uptake | Antibodies |
| :--- | :--- | :--- | :--- | :--- |
| **De-Quervain's Thyroiditis** | **Yes (Severe)** | **Very High** | **Low** | Absent |
| **Hashimoto's Thyroiditis** | No (Usually) | Normal/High | Variable | **Present (High titer)** |
| **Graves' Disease** | No | Normal | **High** | Present (TRAb) |
| **Acute Suppurative Thyroiditis** | Yes | High | Normal | Absent |
| **Hemorrhage into Cyst** | Yes (Sudden) | Normal | Cold nodule | Absent |

### Treatment
The disease is self-limiting. The main goal is symptom control.

#### 1. Symptomatic Relief (Pain and Inflammation)
*   **Mild cases:** NSAIDs (e.g., Aspirin, Ibuprofen) are the first line of treatment.
*   **Severe cases:** If pain is severe or unresponsive to NSAIDs, **Corticosteroids** (e.g., Prednisolone 40 mg/day tapered over weeks) provide dramatic and rapid relief of pain and swelling.

#### 2. Management of Thyrotoxicosis
*   **Beta-blockers:** (e.g., Propranolol 40-60 mg) are used to control adrenergic symptoms like palpitations and tremors.
*   **Note:** **[[Antithyroid drugs]]** (e.g., Carbimazole, Methimazole) are **NOT indicated** and ineffective because the hyperthyroidism is due to the release of pre-formed hormone, not the synthesis of new hormone.

#### 3. Management of Hypothyroidism
*   **Levothyroxine:** May be required transiently during the hypothyroid phase (50-100 Î¼g/day). It is withdrawn after 6-9 months to assess recovery.

### Course and Prognosis
*   Spontaneous recovery usually occurs within a few months.
*   Recurrence is rare (2%).
*   Permanent hypothyroidism occurs in <5-10% of cases.

---
### Mnemonics
*   **P-A-I-N** for **De-Quervain's**:
    *   **P**ain in neck (radiates to ear)
    *   **A**fter viral infection
    *   **I**ncreased ESR
    *   **N**o uptake on scan (Low RAIU)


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
