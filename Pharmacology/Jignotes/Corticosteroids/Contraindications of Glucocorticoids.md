---
status: pending
tags: []
subject: Pharmacology
topic: Corticosteroids
up: 276
---

# Contraindications of Glucocorticoids

[[Glucocorticoids]] are powerful anti-inflammatory and immunosuppressive agents. However, their broad spectrum of metabolic and systemic actions leads to several serious adverse effects, making them contraindicated in a variety of clinical conditions. 

Contraindications are generally divided into **absolute contraindications** and **relative contraindications** (where the drug may be used in life-saving emergencies under strict medical cover).

#### Absolute Contraindications
*   **Herpes Simplex Keratitis:** Glucocorticoids suppress local immune responses and can accelerate corneal ulceration, potentially leading to corneal perforation and blindness.
*   **Systemic Fungal Infections:** Due to profound [[immunosuppression]], conditions like [[Histoplasmosis]] or untreated [[Candidiasis]] can rapidly disseminate and become fatal.
*   **Untreated Active Tuberculosis:** Steroids can cause massive dissemination of the tubercle bacilli. *(Note: They are only used in TB alongside adequate antitubercular therapy for specific indications like [[Tuberculous Meningitis]] or [[Miliary Tuberculosis]]).*
*   **Known Hypersensitivity:** Any prior anaphylactic reaction to a specific corticosteroid preparation.

#### Relative Contraindications (System-Wise)

**1. Gastrointestinal System**
*   **[[Peptic Ulcer Disease]] (PUD):** Glucocorticoids decrease the synthesis of protective gastric mucus and bicarbonate, increasing the risk of gastric bleeding and perforation. This risk is heavily magnified if the patient is concurrently taking NSAIDs.
*   **Active Intestinal Infections & Diverticulitis:** They can mask the classical signs of [[peritonitis]] or acute abdomen (e.g., masking pain and fever in bowel perforation).

**2. Endocrine and Metabolic System**
*   **[[Diabetes Mellitus]]:** Glucocorticoids stimulate [[gluconeogenesis]] in the liver, reduce peripheral glucose uptake, and induce [[Metabolic Syndrome|insulin resistance]], making blood sugar control extremely difficult.
*   **[[Cushing's Syndrome]]:** Administration will exacerbate the existing state of hypercortisolism.

**3. Cardiovascular and Renal Systems**
*   **[[Cardiovascular Diseases|Hypertension]]:** Due to their cross-reactivity with the mineralocorticoid receptor, steroids cause sodium retention and water retention, elevating [[blood pressure]].
*   **Congestive Heart Failure (CHF):** Fluid retention increases the cardiac preload and circulatory volume, worsening heart failure symptoms.

**4. Musculoskeletal System**
*   **[[Osteoporosis]]:** Steroids inhibit osteoblast activity, stimulate osteoclast activity, and decrease intestinal calcium absorption, leading to rapid bone loss and increased risk of fragility fractures (especially vertebral compression fractures).

**5. Central Nervous System**
*   **Psychosis and Severe Psychiatric Disorders:** High doses can induce mood alterations, euphoria, mania, depression, and frank steroid psychosis. 
*   **[[Epilepsy]]:** They can lower the seizure threshold, making seizure control more difficult in known epileptics.

**6. Ophthalmic System**
*   **[[Glaucoma]]:** They reduce the outflow of [[aqueous humor]], leading to a dangerous rise in intraocular pressure (IOP).
*   **Cataracts:** Prolonged therapy strongly predisposes patients to posterior subcapsular cataracts.

---

### Summary Table of Relative Contraindications

| System | Clinical Condition | Pharmacological Rationale |
| :--- | :--- | :--- |
| **Gastrointestinal** | Peptic Ulcer Disease | Decreased prostaglandin synthesis; loss of protective mucosal barrier. |
| **Endocrine** | Diabetes Mellitus | Increased gluconeogenesis; induced insulin resistance. |
| **Cardiovascular** | Hypertension, [[Heart Failure]] | Exacerbated sodium retention and extracellular fluid volume expansion. |
| **Musculoskeletal** | Osteoporosis | Decreased calcium absorption; increased [[bone resorption]]. |
| **Neurological** | Psychosis, Epilepsy | Direct CNS excitation; lowering of the seizure threshold. |
| **Immunological** | Latent Infections (e.g., TB) | Impaired [[Cell Mediated Immunity#Cell-Mediated Immunity\|cell-mediated immunity]] and [[Phagocytosis\|phagocytosis]]. |
| **Ophthalmic** | Glaucoma | Decreased drainage of aqueous humor leading to raised intraocular pressure. |

---

> [!warning] Diagram Alert
> flowchart showing the systemic adverse effects of glucocorticoids leading to specific clinical contraindications such as diabetes, osteoporosis, and peptic ulcers

### Easy to Remember Mnemonic

To remember the major contraindications/adverse effects of Glucocorticoids, just remember the word **STEROIDS**:

*   **S** - **S**tomach ulcers (Peptic Ulcer Disease)
*   **T** - **T**uberculosis and other systemic infections
*   **E** - **E**ye problems (Glaucoma, Herpes Simplex Keratitis, Cataracts)
*   **R** - **R**etention of salt & water (Hypertension, Congestive Heart Failure)
*   **O** - **O**steoporosis
*   **I** - **I**nsulin resistance (Diabetes Mellitus)
*   **D** - **D**isturbances of mood (Psychosis, Depression)
*   **S** - **S**evere viral/fungal infections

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
