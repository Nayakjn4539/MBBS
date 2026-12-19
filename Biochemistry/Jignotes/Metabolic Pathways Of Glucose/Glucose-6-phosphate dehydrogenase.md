---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 319
---

# Glucose-6-phosphate dehydrogenase

### Overview of Glucose-6-phosphate dehydrogenase

Glucose-6-phosphate dehydrogenase (G6PD) is a crucial cytoplasmic enzyme that catalyzes the first and rate-limiting step of the [[Hexose monophosphate shunt]] (also commonly known as the [[Energetics of HMP Shunt Pathway|HMP shunt]] or [[Energetics of HMP Shunt Pathway\|Pentose phosphate pathway]]).

*   **Reaction:** It oxidizes Glucose-6-phosphate into 6-phosphoglucono-lactone.
*   **Coenzyme:** It uses NADP+ as a hydrogen acceptor, concurrently generating reduced [[NADPH]].
*   **Cellular Location:** It operates in the cytosol of various organs and is highly active in the liver, adipose tissue, [[adrenal cortex]], lactating mammary glands, and [[Red Cells|erythrocytes]].

> [!warning] Diagram Alert
> flowchart showing the oxidation of glucose-6-phosphate to 6-phosphoglucono-lactone by glucose-6-phosphate dehydrogenase with the concurrent reduction of NADP+ to NADPH

### Regulation of Glucose-6-phosphate dehydrogenase

*   **Inhibition:** The enzyme is strongly inhibited by NADPH. This product inhibition acts as the primary negative feedback control for the oxidative phase of the HMP shunt.
*   **Induction:** The synthesis and activity of G6PD are induced by the hormone [[insulin]].

### Clinical Significance: [[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD Deficiency]]

G6PD deficiency is the most common enzyme deficiency in humans, affecting approximately 400 million people worldwide. 

#### Genetics and Epidemiology
*   **Inheritance Pattern:** It is an X-linked recessive trait, meaning it predominantly affects males.
*   **Evolutionary Advantage:** Heterozygous carriers of the mutated gene have an increased resistance against [[malaria]] (specifically caused by Plasmodium falciparum). The malarial parasite relies on the HMP shunt products within the host's erythrocytes for its optimal growth.

#### Pathophysiology
*   Mature erythrocytes lack mitochondria and rely exclusively on the HMP shunt for the generation of NADPH.
*   NADPH is strictly required to reduce [[glutathione]] via the enzyme [[glutathione reductase]].
*   Reduced glutathione (GSH) is essential to neutralize [[oxidative stress]] and reverse the harmful oxidation of cellular [[hemoglobin]] by [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] and superoxide radicals.
*   In G6PD deficiency, the lack of NADPH leads to depleted reduced glutathione, making the red blood cells highly susceptible to structural damage and lysis when exposed to oxidative agents.

> [!warning] Diagram Alert
> flowchart illustrating the link between G6PD deficiency reduced NADPH levels depleted reduced glutathione and subsequent red blood cell hemolysis due to oxidative stress

#### Triggers for [[Auto-immune hemolytic anemia|Hemolytic Anemia]]
Patients are generally asymptomatic until exposed to an oxidative stressor. Acute attacks of hemolytic anemia can be precipitated by:
1.  **Infections:** Bacterial or viral infections.
2.  **Drugs:** Ingestion of highly oxidizing drugs such as antimalarials (e.g., [[primaquine]]) and [[sulfonamides]].
3.  **Dietary:** Ingestion of uncooked fava beans (a condition historically referred to as Favism).

> **Mnemonic to remember G6PD triggers:** 
> **"FISA"** 
> **F**ava beans
> **I**nfections
> **S**ulfa drugs
> **A**ntimalarials

#### Clinical and Laboratory Findings

| Feature | Description |
| :--- | :--- |
| **Clinical Presentation** | Acute hemolytic anemia, profound [[jaundice]] (often presenting as [[neonatal jaundice]]), and [[Cyanosis in newborn\|cyanosis]] secondary to Met-hemoglobinemia. |
| **Peripheral Blood Smear** | Presence of Heinz bodies (which are clumps of precipitated, oxidized hemoglobin) and [[Glucose-6-phosphate dehydrogenase\|bite cells]]. |
| **Biochemical Markers** | Normal liver enzymes (AST/ALT) but significantly elevated [[lactate dehydrogenase]] (LDH) due to the rapid RBC destruction. |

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
