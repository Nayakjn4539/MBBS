---
status: pending
tags: []
subject: Dermatology
topic: Urticaria And Erythemas
up: 184
---

# Angioedema

### Overview and Definition
Angioedema is a severe, deep vascular reaction pattern characterized by the accumulation of fluid in the subcutaneous tissue and submucosa. Unlike [[urticaria]] (hives), which primarily affects the superficial dermis, angioedema involves deeper layers, leading to much more extensive and diffuse swelling. It may accompany urticaria or occur completely independently.

### Clinical Features
*   **Lesion Morphology:** The swelling is classically **non-pitting** and **non-pruritic** (unlike the intensely itchy wheals of urticaria).
*   **Distribution:** Commonly affects areas with loose connective tissue, especially the lips and eyelids. 
*   **Systemic Involvement:** 
    *   **Respiratory System (RS):** Bronchospasm, edema of the [[oropharynx]], which can lead to life-threatening difficulties in swallowing and breathing.
    *   **Cardiovascular System (CVS):** Hypotension and [[shock]] (especially in anaphylactic variants).
    *   **Gastrointestinal Tract (GIT):** Severe [[Chronic abdominal pain|abdominal pain]] or cramps due to bowel wall edema.

> [!warning] Diagram Alert
> Flowchart comparing the depth of tissue involvement between urticaria (superficial dermis) and angioedema (deep dermis, subcutaneous tissue, and submucosa)

---

### Etiological Classifications

#### 1. Allergic / Histamine-Mediated Angioedema
*   **Pathogenesis:** A Type I hypersensitivity reaction where mast cell degranulation releases [[histamine]] and other mediators, causing increased vascular permeability. 
*   **Clinical Clues:** Frequently accompanied by urticaria (wheals).
*   **Triggers:** Foods, drugs, insect stings, or idiopathic causes.

#### 2. ACE-Inhibitor Induced Angioedema
*   **Pathogenesis:** The use of ACE inhibitors (and less frequently, angiotensin II antagonists) blocks kininase II. This enzyme is responsible for the breakdown of kinins. The subsequent accumulation of tissue [[bradykinin]] enhances vascular permeability and triggers severe swelling.
*   **Epidemiology:** Black patients have an almost 5-times greater risk compared to white patients.
*   **Common Agents:** Lisinopril and [[enalapril]] produce this reaction more frequently than [[captopril]].
*   **Onset:** Usually occurs within the first week of starting therapy, but can unpredictably appear after months of established treatment.
*   **Clinical Course:** It is a dose-dependent phenomenon. Up to 45% of patients may require hospitalization, and 18% require intubation. Recurrent episodes in patients who continue the medication can be significantly more severe.

#### 3. Hereditary Angioedema (HAE)
*   **Inheritance:** [[Autosomal dominant]] disorder.
*   **Pathophysiology:** Caused by a deficiency or dysfunction of C1 esterase inhibitor ($C_1$ INH). 
    *   *Normal Function:* $C_1$ INH inhibits both the [[complement system]] and the kallikrein system.
    *   *Defective Function:* Leads to uninhibited activation of the kallikrein system, generating massive amounts of bradykinin. Bradykinin binds to $B_2$ receptors, drastically increasing vascular permeability.
*   **Clinical Presentation:**
    *   Recurrent episodes of non-pitting edema.
    *   Often precipitated by minor physical trauma or stress.
    *   **Crucial Diagnostic Clue:** *No wheals are present* (because the mechanism is bradykinin-mediated, not histamine-mediated).
    *   **Therapeutic Resistance:** Extremely dangerous because it is completely **non-responsive** to antihistamines, [[epinephrine]], and [[Topical and Systemic Corticosteroids|corticosteroids]].
*   **Screening Test:** Decreased C4 levels in the blood.

#### 4. Rare Variants
*   **Episodic Angioedema with Eosinophilia (Gleich syndrome):** Associated with severe cyclic angioedema and striking hypereosinophilia.
*   **Vibratory Angioedema:** An occupationally or recreationally induced physical angioedema (e.g., seen in a saxophonist).

---

### Diagnosis and Workup

| **Feature** | **Histamine-Mediated Angioedema** | **Bradykinin-Mediated (HAE / ACE-Inhibitor)** |
| :--- | :--- | :--- |
| **Associated Urticaria** | Usually present | Absent |
| **Pruritus** | Yes | No (often described as painful or tight) |
| **Response to Antihistamines** | Good | Poor / Non-responsive |
| **Response to Corticosteroids** | Good | Poor / Non-responsive |
| **C4 Levels** | Normal | Decreased (in HAE) |

---

### Management and Treatment 

#### Acute Allergic Angioedema & Anaphylaxis
1.  **Avoidance:** Immediately remove the offending substance or drug.
2.  **Pharmacotherapy:**
    *   Antihistamines ($H_1$ and $H_2$ blockers).
    *   Systemic glucocorticoids for generalized or severe reactions.
3.  **Emergency Management (Anaphylaxis):** Intramuscular epinephrine (0.3–0.5 mL of 1:1000 aqueous solution) is the immediate treatment of choice, alongside airway maintenance and supportive fluid resuscitation.

#### Hereditary Angioedema (HAE)
Since HAE is bradykinin-mediated, standard anaphylaxis protocols (epinephrine, steroids) fail. Targeted therapies are required:

*   **To increase $C_1$ esterase inhibitor levels:**
    *   Recombinant C1 esterase inhibitor
    *   [[Danazol]] (an attenuated androgen that increases hepatic production of $C_1$ INH)
    *   [[Blood|Fresh frozen plasma]] (contains $C_1$ INH)
*   **To block the Kallikrein system:**
    *   Ecallantide
    *   Lanadelumab
*   **To block Bradykinin receptors:**
    *   Icatibant (a targeted $B_2$ receptor inhibitor)

> **Mnemonic for HAE Treatment:**
> **C-D-F-I-E** (Can't Defeat Fluid In Edema)
> *   **C** = C1 esterase inhibitor
> *   **D** = Danazol
> *   **F** = Fresh frozen plasma
> *   **I** = Icatibant
> *   **E** = Ecallantide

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
