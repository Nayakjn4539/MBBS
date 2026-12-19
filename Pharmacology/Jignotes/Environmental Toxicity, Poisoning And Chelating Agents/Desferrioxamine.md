---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1380
---

# Desferrioxamine

### Mechanism of Action
Desferrioxamine (also commonly referred to as deferoxamine) is a highly selective and potent chelating agent primarily utilized to counteract iron toxicity. It acts by binding to free [[iron]] in the bloodstream and tissues to form a stable, water-soluble, and biologically inactive complex known as ferrioxamine. Once this complex is formed, the toxic effects of unbound iron are neutralized, and the complex is subsequently eliminated from the body. 

> [!warning] Diagram Alert
> Flowchart showing the binding of desferrioxamine to free iron to form the ferrioxamine complex and its subsequent excretion via the kidneys

### Clinical Indications
Desferrioxamine is medically indicated for both acute and chronic iron toxicity scenarios:
*   **[[Acute iron poisoning]]:** Administered as the primary specific antidote to rapidly bind and facilitate the excretion of excess iron.
*   **Chronic iron overload:** Utilized in the long-term management of conditions requiring frequent blood transfusions, such as transfusion-dependent thalassemia major, to prevent end-organ damage from iron deposition.

### Pharmacokinetics
*   **Metabolism:** Desferrioxamine undergoes metabolism in the bloodstream mediated by various plasma enzymes into currently unknown metabolites.
*   **Excretion:** Both the parent drug and its chelated iron complex are predominantly and rapidly excreted via the kidneys into the urine.

### Adverse Effects and Toxicity
Therapy with desferrioxamine, especially at high doses or during prolonged use, is associated with a broad spectrum of adverse effects:

| Category | Clinical Manifestations |
| :--- | :--- |
| **Allergic & Dermatological** | Pruritus, wheals, localized rash, and severe [[anaphylaxis]]. |
| **Neurological & Ocular** | Long-term or high-dose therapy can induce significant neurotoxicity, manifesting as auditory changes (hearing loss) and visual changes (including cataract formation). |
| **Pulmonary Syndrome** | Associated specifically with high-dose intravenous therapy (10 to 25 mg/kg/h). Characterized by tachypnea, hypoxemia, fever, and [[Pulmonary Eosinophilia\|eosinophilia]]. |
| **Systemic & Gastrointestinal** | General symptoms include dysuria, abdominal discomfort, diarrhea, leg cramps, fever, and [[tachycardia]]. |

### Contraindications and Precautions
*   **Renal insufficiency and Anuria:** Absolute contraindications. Because the inactive iron-desferrioxamine complex must be renally excreted, patients without adequate urine output cannot clear the chelated toxin. 
*   **Pregnancy:** The drug carries potential risks to the fetus and should be administered to a pregnant patient only if clearly and urgently indicated (e.g., life-threatening maternal acute iron poisoning).

### Mnemonic for Desferrioxamine (Deferoxamine) Toxicity
To remember the major side effects and clinical cautions, use the mnemonic **DEFER**:
*   **D** - **D**eafness & Diminished vision (neurotoxicity / cataract formation)
*   **E** - **E**osinophilia & hypoxemia (pulmonary syndrome at high doses)
*   **F** - **F**lushing, fever, and fast heart rate (tachycardia)
*   **E** - **E**xcreted entirely by kidneys (Avoid in anuria/renal insufficiency)
*   **R** - **R**ashes & allergic reactions (anaphylaxis)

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
