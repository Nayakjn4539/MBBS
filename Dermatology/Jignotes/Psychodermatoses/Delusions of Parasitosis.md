---
status: pending
tags: []
subject: Dermatology
topic: Psychodermatoses
up: 315
---

# Delusions of Parasitosis

**Synonyms:** Ekbom syndrome, acarophobia, dermatophobia, parasitophobia, entomophobia, pseudoparasitic dysesthesia. Some consider Morgellons disease to be a synonymous or closely related condition.

Delusions of parasitosis is a psychiatric and dermatologic condition characterized by a firm, unshakeable fixation in a person's mind that they are suffering from a parasitic infestation of the skin, despite a lack of objective medical evidence. 

#### Clinical Presentation
*   **Primary Symptoms:** Patients complain of intense pruritus, or burning, stinging, biting, and crawling sensations that provoke severe anxiety.
*   **Intranasal Formication:** A specific crawling sensation of the nasal mucosa, which highly correlates with this diagnosis.
*   **Shared Delusions:** At times, close contacts or family members may share the exact same delusion, a phenomenon known as *folie à deux* (or folie à trois).
*   **Cutaneous Signs:** Physical findings vary widely from completely normal skin to severe self-induced trauma. Manifestations include:
    *   Excoriations
    *   Prurigo nodularis
    *   Frank ulcerations
*   **The Matchbox Sign (or Ziplock Sign):** This is a highly characteristic and virtually pathognomonic behavior. The patient aggressively picks at their skin to extract the "parasites" and brings small pieces of epithelial debris, granules, or fibers to the physician. These samples are meticulously collected and presented in small containers, paper tissue, or sandwiched between adhesive tape.

> [!warning] Diagram Alert
> Photograph demonstrating the "matchbox sign" or "ziplock sign" showing a small collection of skin debris/lint in a container, alongside a clinical image of an arm displaying neurotic excoriations and prurigo nodularis

#### Diagnostic Workup and Evaluation
The initial priority in evaluating these patients is to definitively rule out a true infestation (such as [[scabies]]) and underlying organic causes or systemic disorders. 

A skin biopsy is frequently performed during the workup; however, its primary utility in this scenario is often to provide psychological reassurance to the patient rather than to uncover an occult skin disease.

**Screening Laboratory Tests**
To systematically rule out organic causes mimicking formication or pruritus, a comprehensive panel is required. 

*Mnemonic to remember the lab workup:* **CLEAR SKIN**
*   **C** - Complete blood count (CBC)
*   **L** - [[Liver function tests]]
*   **E** - Electrolyte levels
*   **A** - Assessment of urine via urinalysis
*   **R** - [[Renal function tests]]
*   **S** - Serum glucose
*   **K** - Kinetics of iron (iron studies)
*   **I** - Investigation of thyroid ([[thyroid function tests]])
*   **N** - Nutritional vitamins (serum B12 and [[Folate|folate]])

#### Differential Diagnosis
Once true infestations and systemic medical illnesses are eliminated, the clinician must ascertain the root cause of the delusion. The differential diagnosis includes drug-induced states and primary psychiatric disorders.

| Category | Specific Etiologies / Considerations |
| :--- | :--- |
| **Substance-Induced Disorders** | Heavy history of therapeutic or recreational drug use must be excluded. Classic culprits include amphetamines, alcohol, and [[cocaine]] (which causes a sensation of "cocaine bugs"). [[Gabapentin]] has also been reported to induce delusions of parasitosis. |
| **Primary Psychiatric Conditions** | - [[Schizophrenia]] <br> - Monosymptomatic hypochondriacal psychosis <br> - Psychotic depression <br> - Dementia <br> - Depression with somatization |
| **Related Conditions** | - Morgellons disease (patients often present with identical complaints, emphasizing fibers emerging from the skin). |

#### Management Principles
Management is notoriously difficult because patients lack insight into the psychiatric nature of their disease.
1.  **Establish Trust:** Avoid direct confrontation regarding the delusion early on. Perform a thorough physical exam and the **CLEAR SKIN** lab panel to build a therapeutic alliance and objectively eliminate organic causes.
2.  **Skin Biopsy:** Consider a skin biopsy as a therapeutic tool for reassurance.
3.  **Pharmacotherapy:** While the sources primarily highlight diagnosis, the standard of care for primary delusional parasitosis involves antipsychotic treatment (often utilizing agents like pimozide or atypical antipsychotics).
4.  **Psychiatric Referral:** Co-management with a psychiatrist is ideal, though patients frequently resist this intervention, necessitating careful bridging by the dermatologist.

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
