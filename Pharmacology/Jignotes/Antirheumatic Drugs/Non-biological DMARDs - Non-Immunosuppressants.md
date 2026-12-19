---
status: pending
tags: []
subject: Pharmacology
topic: Antirheumatic Drugs
up: 189
---

# Non-Biological DMARDs - Non-Immunosuppressants

Disease-modifying antirheumatic drugs (DMARDs) are a diverse group of agents that reduce the disease activity of [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] and retard the progression of arthritic tissue destruction. While some non-biological (small molecule) DMARDs act as generalized immunosuppressants or cytotoxics (e.g., [[Methotrexate]], Leflunomide), others exert their disease-modifying effects through non-immunosuppressive mechanisms. 

## 1. Antimalarial Drugs (Hydroxychloroquine and [[Chloroquine]])
*   **Mechanism of Action**: These drugs act by trapping free radicals. They also suppress T lymphocyte responses and reduce leukocyte chemotaxis.
*   **Pharmacokinetics**: They are administered orally and are highly bound to tissue proteins. They preferentially deposit in melanin-containing tissues, especially the eye.
*   **Adverse Effects**: 
    *   **Ocular Toxicity**: Prolonged administration may cause corneal opacity and retinal damage. Routine ophthalmologic examination should be performed at least once a year for patients on these drugs.
    *   **Others**: Nausea, vomiting, and skin rashes.
*   **Clinical Use**: They are relatively safe in pregnancy and are used alone in patients with mild disease or in combination regimens with Methotrexate and/or [[Sulfasalazine]].

## 2. Sulfasalazine
*   **Mechanism of Action**: It is a prodrug that is cleaved by colonic bacteria into two active components: sulfapyridine and 5-aminosalicylic acid (5-ASA). The sulfapyridine moiety is primarily responsible for the therapeutic efficacy in rheumatoid arthritis, whereas the 5-aminosalicylic acid moiety is effective for local treatment of [[inflammatory bowel disease]].
*   **Adverse Effects**: Can cause gastrointestinal disturbances such as nausea and vomiting, as well as allergic reactions (due to the sulfa moiety).
*   **Clinical Use**: Widely utilized as a small-molecule DMARD in the management of rheumatoid arthritis and various forms of inflammatory bowel disease.

> [!warning] Diagram Alert
> flowchart showing the cleavage of sulfasalazine by colonic bacteria into sulfapyridine and 5-aminosalicylic acid

## 3. [[Minocycline]]
*   **Mechanism of Action**: It is a tetracycline antibiotic that also functions as a 5-lipoxygenase inhibitor.
*   **Clinical Use**: Classified as a small-molecule DMARD for the treatment of rheumatoid arthritis.

## 4. [[d-Penicillamine]]
*   **Mechanism of Action**: It functions as a chelating agent. 
*   **Clinical Use**: Historically used as a DMARD, but its use has largely declined in modern rheumatology practice due to its toxicity profile.

## 5. Gold Compounds (e.g., Auranofin)
*   **Mechanism of Action**: These are gold compounds that modify the disease process through complex anti-inflammatory mechanisms involving human macrophages.
*   **Clinical Use**: Their use is now mostly obsolete due to the availability of safer and more effective alternatives.

### Summary of Non-Immunosuppressant Small-Molecule DMARDs

| Drug Class / Agent | Mechanism of Action | Clinical Use / Remarks |
| :--- | :--- | :--- |
| **Hydroxychloroquine** | Antimalarial; traps free radicals | Mild rheumatoid arthritis; requires regular eye examinations |
| **Sulfasalazine** | Salicylate prodrug | Rheumatoid arthritis; also treats inflammatory bowel disease |
| **Minocycline** | Tetracycline antibiotic; 5-lipoxygenase inhibitor | Rheumatoid arthritis |
| **d-Penicillamine** | Chelating agent | Rheumatoid arthritis |
| **Auranofin** | Gold compound | Rheumatoid arthritis |

> **Mnemonic to remember all DMARDs:**
> **M E D I C A L S R Gold**
> *   **M** = Methotrexate
> *   **E** = [[Etanercept]] (Biologic)
> *   **D** = d-Penicillamine
> *   **I** = [[Infliximab]] (Biologic)
> *   **C** = Chloroquine / Hydroxychloroquine
> *   **A** = [[Adalimumab]] (Biologic)
> *   **L** = Leflunomide
> *   **S** = Sulfasalazine
> *   **R** = [[Rituximab]] (Biologic)
> *   **Gold** = Gold compounds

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
