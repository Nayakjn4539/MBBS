---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1381
---

# Deferiprone

*Note: The provided sources briefly identify deferiprone as a chelating agent alongside [[desferrioxamine]] used for toxic metal elimination. The comprehensive pharmacological profile provided below contains information from outside of the given sources to ensure your notes are complete. You may want to independently verify this external information.*

### Classification
*   **Drug Class:** Chelating agent
*   **Target Toxin/Metal:** [[Iron]] (Fe)

### Mechanism of Action
*   **Iron Chelation:** Deferiprone is a bidentate oral iron chelator that binds to toxic free iron in the bloodstream and tissues.
*   **Complex Formation:** Three molecules of deferiprone bind to one ferric iron (Fe3+) ion to form a highly stable, water-soluble complex.
*   **Excretion:** The resulting iron-deferiprone complex is rapidly excreted by the kidneys into the urine, thereby reducing total body iron stores.
*   **Tissue Specificity:** It has a unique ability to penetrate cell membranes and is highly efficacious at removing toxic myocardial iron, subsequently transferring it to circulating transferrin or to other chelators like desferrioxamine.

> [!warning] Diagram Alert
> Flowchart illustrating the cellular mechanism of Deferiprone entering cardiomyocytes, binding intracellular free iron, and facilitating its renal excretion

### Clinical Indications
*   **Transfusional Iron Overload:** Primarily utilized in patients with Thalassemia major or [[Sickle cell anemia]] who require frequent blood transfusions.
*   **Alternative or Adjunctive Therapy:** Indicated when the first-line therapy, desferrioxamine (deferoxamine), is contraindicated, poorly tolerated, or inadequate. 

### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Route of Administration** | Oral (tablet or oral solution) |
| **Absorption** | Rapidly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]] |
| **Metabolism** | Rapidly metabolized in the liver, primarily via glucuronidation to an inactive 3-O-glucuronide metabolite |
| **Excretion** | Primarily renal (via urine) |
| **Half-life** | Relatively short (approximately 2-3 hours) |

### Adverse Effects
Understanding the toxicity profile is critical, as some effects can be life-threatening. 
*   **Hematological:**
    *   **[[Agranulocytosis]]** (severe and potentially fatal drop in white blood cells, <1% incidence).
    *   **[[Neutropenia]]** (ANC < 1500 cells/mm³).
*   **Gastrointestinal:** Nausea, vomiting, [[Chronic abdominal pain|abdominal pain]], and increased appetite.
*   **Musculoskeletal:** **Arthropathy** (joint pain and swelling, particularly in the knees and large joints).
*   **Hepatic:** Elevated liver enzymes (ALT/AST).
*   **Renal:** Chromaturia (reddish-brown discoloration of urine due to the excretion of the iron complex—benign but can be alarming to patients).

*Mnemonic to remember Deferiprone adverse effects:*
**D E F E R**
*   **D**istress (GI: Nausea/Vomiting)
*   **E**levated Liver enzymes
*   **F**atal Agranulocytosis / Neutropenia
*   **E**xcretion of red/brown urine (Chromaturia)
*   **R**heumatological (Joint pain/Arthropathy)

### Monitoring Parameters
*   **Absolute Neutrophil Count (ANC):** Must be monitored *weekly* due to the severe risk of agranulocytosis.
*   **Serum Ferritin:** Checked every 2-3 months to assess the overall efficacy of the iron chelation therapy.
*   **Cardiac Function:** MRI T2* imaging to specifically monitor myocardial iron concentration.
*   **Hepatic Function:** Baseline and regular monitoring of liver enzymes.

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
