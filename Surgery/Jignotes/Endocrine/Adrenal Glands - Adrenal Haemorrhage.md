---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 153
---
# Adrenal Glands - Adrenal Haemorrhage


Adrenal haemorrhage is a rare but potentially catastrophic condition characterized by bleeding into the [[Adrenal Glands - Anatomy and Physiology|adrenal glands]]. It may occur unilaterally or bilaterally. Bilateral haemorrhage results in the destruction of the adrenal cortex, leading to acute [[adrenal insufficiency]] (Addisonian crisis), which is a medical emergency.

### Aetiology
The causes of adrenal haemorrhage can be traumatic, non-traumatic, or stress-induced.

*   **Severe Sepsis:** Specifically meningococcal septicaemia, leading to Waterhouse-Friderichsen syndrome.
*   **Trauma:**
    *   **Abdominal Trauma:** Severe blunt trauma or penetrating injuries to the torso.
    *   **Birth Trauma:** Mechanical stress during difficult delivery (more common in neonates).
*   **Coagulopathy:**
    *   Anticoagulant therapy.
    *   Thrombocytopenia.
    *   Disseminated Intravascular Coagulation ([[Disseminated Intravascular Coagulopathy|DIC]]).
*   **Adrenal Tumours:** Bleeding into a pre-existing mass (e.g., adrenal adenoma, adrenocortical carcinoma, or phaeochromocytoma).
*   **Stress:** Major surgical stress or severe illness causing adrenal infarction.

### Pathophysiology
The adrenal glands are particularly susceptible to haemorrhage due to their rich arterial supply (from the aorta, inferior phrenic, and renal arteries) contrasted with limited venous drainage (usually a single vein).

1.  **Stress Response:** In severe stress (sepsis/trauma), [[Adrenocorticotropic Hormone|ACTH]] secretion increases arterial blood flow to the adrenals.
2.  **Venous Congestion:** If venous outflow cannot match the arterial inflow, or if thrombosis occurs (e.g., in sepsis), pressure rises within the gland.
3.  **Haemorrhage:** Capillary rupture occurs within the cortex.
4.  **Insufficiency:** If bilateral, the destruction of the [[zona fasciculata]] and [[zona glomerulosa]] leads to a sudden loss of [[cortisol]] and [[aldosterone]], precipitating a crisis.

> [!warning] Diagram Alert
> anatomy of the adrenal glands showing the rich arterial supply versus the single adrenal vein, illustrating the bottleneck effect

### Waterhouse-Friderichsen Syndrome
This is the classic eponymous presentation of bilateral adrenal haemorrhage.

*   **Cause:** Fulminant septicaemia, most commonly *Neisseria meningitidis* (meningococcus), but can be caused by *Pseudomonas*, *H. influenzae*, or *E. coli*.
*   **Mechanism:** Bacterial endotoxins induce massive [[vasculitis]] and DIC, leading to adrenal infarction and haemorrhage.
*   **Outcome:** Rapidly fatal acute adrenal insufficiency unless treated immediately.

### Clinical Features
The presentation is often non-specific, leading to potential misdiagnosis as an acute abdominal emergency (e.g., peritonitis).

**Symptoms of Acute Crisis:**
*   **Shock:** Profound hypotension refractory to fluids and vasopressors.
*   **Abdominal Symptoms:** Severe abdominal pain, nausea, vomiting, and flank pain.
*   **Systemic Signs:** High fever, weakness, confusion, and lethargy.
*   **Cutaneous Signs:** In Waterhouse-Friderichsen syndrome, widespread **purpura** and petechiae are pathognomonic features due to DIC.

### Investigations
Diagnosis requires a high index of suspicion in the critically ill patient.

#### 1. Biochemical Profile
*   **Electrolytes:**
    *   **Hyponatraemia:** Due to loss of mineralocorticoid effect.
    *   **Hyperkalaemia:** Due to impaired potassium excretion.
    *   **Hypoglycaemia:** Due to cortisol deficiency.
*   **Hormonal Assay:**
    *   **Serum Cortisol:** Low or inappropriately normal in the setting of severe stress (normally should be very high).
    *   **Plasma ACTH:** Markedly elevated (loss of negative feedback).
    *   **Stimulation Test:** Failure of cortisol to rise after synthetic ACTH (Synacthen) administration confirms insufficiency.

#### 2. Imaging
*   **CT Abdomen:** The diagnostic modality of choice.
    *   **Acute phase:** Adrenals appear enlarged and hyperdense (due to blood).
    *   **Chronic phase:** Adrenals atrophy and may develop calcifications.
*   **MRI:** Useful to distinguish haematoma from a tumour if the patient is stable.

### Management
Acute adrenal haemorrhage with insufficiency is a medical emergency. Do not wait for cortisol results to initiate treatment if the clinical suspicion is high.

#### Immediate Resuscitation (The 'ABC' Approach)
1.  **Airway & Breathing:** Ensure oxygenation.
2.  **Circulation:** Aggressive IV fluid resuscitation with isotonic saline to correct hypovolaemia and hyponatraemia.
3.  **Hypoglycaemia:** Correct with IV dextrose.

#### Pharmacotherapy
| Intervention | Action |
| :--- | :--- |
| **Glucocorticoids** | **IV Hydrocortisone** (100 mg stat, followed by 100 mg q6h or continuous infusion). This is life-saving. |
| **Antibiotics** | Broad-spectrum antibiotics immediately if sepsis/meningococcemia is suspected. |
| **Mineralocorticoids** | **Fludrocortisone** (oral) is added once the patient is stable and can tolerate oral intake, as saline infusion covers mineralocorticoid needs initially. |

#### Surgical Intervention
Surgery is rarely indicated for spontaneous haemorrhage unless there is:
*   Exsanguinating haemorrhage (rupture into the retroperitoneum).
*   Evidence of an underlying adrenal tumour (e.g., phaeochromocytoma or carcinoma) causing the bleed. In such cases, adrenalectomy is performed once the patient is stabilized.

---
### Mnemonic: ADRENAL (Features of Crisis)
*   **A**bdominal pain
*   **D**ehydration / **D**elirium
*   **R**igid abdomen (mimics acute abdomen)
*   **E**lectrolyte abnormalities (â†‘K+, â†“Na+)
*   **N**ausea and vomiting
*   **A**rterial pressure drop (Hypotension/Shock)
*   **L**ow blood sugar (Hypoglycaemia)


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
