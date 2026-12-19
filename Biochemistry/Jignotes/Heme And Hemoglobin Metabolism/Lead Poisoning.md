---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 560
---

# Lead Poisoning

### Lead Poisoning and Heme Biosynthesis

#### Biochemical Pathogenesis
*   [[Lead]] is a highly toxic heavy metal that acts as a cumulative poison, heavily depositing in bones (90%), blood (9%), and the brain (1%).
*   It causes an acquired [[porphyria]] by directly inhibiting two critical metalloenzymes in the [[heme synthesis]] pathway:
    1.  **[[ALA dehydratase]]** (also known as **porphobilinogen synthase**): A zinc-containing cytosolic enzyme responsible for converting delta-aminolevulinic acid into [[porphobilinogen]].
    2.  **Ferrochelatase** (also known as **heme synthetase**): A mitochondrial enzyme responsible for incorporating [[iron]] into protoporphyrin IX to form [[heme]].
*   Lead exerts its toxic effect by combining with essential sulfhydryl groups (thiol groups) on these enzymes, rendering them inactive.

> [!warning] Diagram Alert
> Flowchart of the heme synthesis pathway highlighting the specific steps inhibited by lead, specifically the conversion of ALA to Porphobilinogen and Protoporphyrin IX to Heme

#### Metabolic Consequences
| Enzyme Inhibited | Accumulating Substrates | Decreased Products |
| :--- | :--- | :--- |
| **ALA dehydratase** | delta-aminolevulinic acid ([[Heme\|ALA]]) | Porphobilinogen (PBG) |
| **Ferrochelatase** | Protoporphyrin IX, Coproporphyrin | Heme |

*   The reduction in heme synthesis leads to the de-repression of **[[ALA synthase]]** (the rate-limiting enzyme), further exacerbating the accumulation of ALA.
*   Lead poisoning creates a vicious cycle with [[iron deficiency anemia]]: lead inhibits iron absorption, and a lack of iron reciprocally enhances the intestinal absorption of lead.
*   Lead strongly competes with [[calcium]]; one molecule of lead can inhibit the absorption of 1000 molecules of calcium.

#### Clinical Features
*   **Neurological:** The [[central nervous system]] is the principal target. Developing brains in children are highly susceptible, leading to mental retardation, learning disabilities, behavioral problems (hyperexcitability), [[seizures]], and [[cerebral palsy]]. In adults, it causes [[Urea Cycle|encephalopathy]], mania, confusion, and [[Inherited Peripheral Neuropathy\|peripheral neuropathy]].
*   **Gastrointestinal:** Severe abdominal colic (lead colic), nausea, and loss of appetite.
*   **Hematological:** Severe [[Definition and Classification of Anemia|anemia]] resulting from impaired hemoglobin synthesis and a decreased lifespan of [[Red Cells\|erythrocytes]].
*   **Oral:** A characteristic discoloration known as the **lead line** appears as a blue line along the gums.
*   **Renal:** Nephropathy and kidney damage can occur with acute or prolonged exposure.

#### Laboratory Diagnosis and Findings
*   **[[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral Blood Smear]]:** Characterized by **basophilic stippling** of erythrocytes. This stippling results from the agglutination of [[ribosomes]] and incompletely degraded RNA because lead also inhibits the enzyme **pyrimidine 5'-nucleotidase**.
*   **Blood Tests:** Elevated blood lead levels (>10 Âµg/dL is toxic in children, >70 Âµg/dL is a medical emergency), elevated erythrocyte protoporphyrin, and decreased [[hemoglobin]].
*   **Urine Tests:** Elevated excretion of ALA and coproporphyrin. Unlike [[acute intermittent porphyria]], porphobilinogen levels are typically not significantly elevated in lead poisoning.

#### Treatment and Management
Removal from the source of exposure is the primary intervention. Pharmacological treatment utilizes [[chelating agents]] that bind to lead and promote its excretion:

| Chelating Agent | Mechanism / Clinical Note |
| :--- | :--- |
| **Calcium disodium edetate** (EDTA) | Binds lead in the bloodstream to form a stable, excretable complex. |
| **[[Dimercaprol]]** (BAL) | Also known as British Anti-Lewisite; acts as an antidote by pulling metal ions from their enzyme combinations. |
| **[[D-penicillamine]]** | An oral chelating agent that promotes excretion. |
| **Dimercaptosuccinic acid** (DMSA) | A highly effective, though costly, oral antidote. |

> **Mnemonic for Lead Poisoning:**
> **L-E-A-D**
> **L** - **Lead lines** on gingiva / **L**earning disabilities
> **E** - **Encephalopathy** / **E**rythrocyte **basophilic stippling**
> **A** - **Abdominal colic** / **ALA dehydratase** inhibition / **Anemia**
> **D** - **Dimercaprol** & **D-penicillamine** (Treatment)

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
