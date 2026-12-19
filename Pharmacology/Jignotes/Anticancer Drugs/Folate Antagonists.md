---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1255
---
# Folate Antagonists

Folate antagonists are a class of antineoplastic agents classified under [[antimetabolites]]. They are structural analogs of [[Folic Acid|folic acid]] that interfere with the synthesis of [[nucleic acids]] (DNA and RNA) and proteins by disrupting folate-dependent metabolic pathways. They are highly specific to the **S phase** of the [[cell cycle]].

### Methotrexate (MTX)

[[Methotrexate]] is the prototype and most widely used drug in this class.

#### Mechanism of Action
*   **Target Enzyme:** Competitively binds to and inhibits the enzyme dihydrofolate reductase (DHFR).
*   **Biochemical Effect:** Prevents the conversion of dihydrofolate (FH2) to tetrahydrofolate (FH4). 
*   **Consequence:** Depletes the intracellular pool of active tetrahydrofolate, an essential methyl donor required for the de novo synthesis of purines and thymidylate (dTMP). 
*   **Ultimate Result:** Inhibition of [[DNA Replication|DNA synthesis]], [[Inhibitors of RNA Synthesis\|RNA synthesis]], and cell division, ultimately triggering [[apoptosis]] in rapidly dividing cells.

> [!warning] Diagram Alert
> flowchart showing folic acid metabolism to THF, highlighting the site of DHFR inhibition by methotrexate and the bypassing mechanism via leucovorin

#### Pharmacokinetics
*   **Administration:** Available for oral administration, intramuscular injection, intravenous infusion, and intrathecal administration.
*   **Distribution:** Does not readily cross the Blood-Brain Barrier in therapeutic amounts. Therefore, the intrathecal route is utilized for treating CNS malignancies like leukemic meningitis.
*   **Elimination:** Undergoes minimal metabolism and is excreted primarily unchanged via the kidneys through [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and active tubular secretion.

#### Clinical Uses
*   **Oncology:** [[Acute lymphoblastic leukemia]] (ALL), [[choriocarcinoma]], [[Burkitt Lymphoma|Burkitt's lymphoma]], [[breast cancer]], [[osteosarcoma]], and head and neck cancers.
*   **Non-Neoplastic Conditions:** Acts as a disease-modifying antirheumatic drug (DMARD) for[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]], severe [[psoriasis]], and maintenance of remission in [[Crohn's disease]]. Also used for [[ectopic pregnancy]] termination.

#### Adverse Effects
*   **Myelosuppression:** Dose-limiting toxicity resulting in [[leukopenia]], [[Drug Induced Thrombocytopenia|thrombocytopenia]], and [[megaloblastic anemia]].
*   **Gastrointestinal:** Mucositis, stomatitis, nausea, vomiting, and severe gastrointestinal ulceration.
*   **Nephrotoxicity:** At high doses, MTX and its metabolites can precipitate in the renal tubules, causing [[acute renal failure]]. Prevention requires vigorous intravenous hydration and urine alkalinization (e.g., with [[sodium bicarbonate]]).
*   **Hepatotoxicity:** Chronic administration (even at low doses for RA or psoriasis) can lead to hepatic fibrosis and [[Primary Biliary Cirrhosis|liver cirrhosis]].
*   **Pulmonary toxicity:** Can cause an idiosyncratic interstitial pneumonitis.

> **Mnemonic for Methotrexate Toxicities: MTX**
> *   **M**yelosuppression / **M**ucositis / **M**egaloblastic anemia
> *   **T**oxicity to liver (Hepatotoxicity) & Lungs (Pneumonitis)
> *   e**X**creted via kidneys (Nephrotoxicity - requires hydration!)

#### Leucovorin Rescue
*   Leucovorin (also known as folinic acid or N5-formyl-THF) is the active coenzyme form of folic acid.
*   **Purpose:** Administered after high-dose methotrexate therapy to rescue normal, healthy cells from lethal toxicity. 
*   **Mechanism:** It bypasses the blocked dihydrofolate reductase enzyme, directly replenishing the intracellular folate pool and permitting normal DNA synthesis to resume.

#### Drug Interactions
*   **NSAIDs, [[Penicillins]], and Cephalosporins:** These drugs compete with MTX for the organic anion transporters in the proximal renal tubule. Co-administration decreases MTX clearance, leading to elevated serum levels and fatal methotrexate toxicity.

---

### Pemetrexed

[[Pemetrexed]] is a multi-targeted folate antagonist primarily utilized in specific solid tumors.

*   **Mechanism of Action:** Inhibits multiple folate-dependent enzymes. While it inhibits dihydrofolate reductase (DHFR), its primary target is thymidylate synthase (TS). It also inhibits glycinamide ribonucleotide formyltransferase (GARFT), completely shutting down both purine and pyrimidine synthesis.
*   **Clinical Uses:** Approved for the treatment of non-small cell lung cancer (NSCLC) and malignant pleural mesothelioma.
*   **Toxicity Mitigation:** Patients receiving pemetrexed must be pre-medicated with folic acid and [[Vitamin B12|vitamin B12]] supplements. This dramatically reduces the incidence of severe hematologic toxicity and gastrointestinal toxicity without compromising the drug's antineoplastic efficacy.

---

### Summary Table: Folate Antagonists Comparison

| Feature | Methotrexate | Pemetrexed |
| :--- | :--- | :--- |
| **Primary Target** | Dihydrofolate reductase (DHFR) | Thymidylate synthase (TS), DHFR, GARFT |
| **Key Indications** | [[Leukemia\|Leukemias]], [[Lymphoma\|lymphomas]], osteosarcoma, rheumatoid arthritis, psoriasis | Non-small cell lung cancer, mesothelioma |
| **Unique Toxicity Management** | [[Folate Antagonists#Leucovorin Rescue\|Leucovorin rescue]], urine alkalinization, hydration | Folic acid & Vitamin B12 supplementation |
| **Route of Elimination** | Predominantly renal (Active tubular secretion) | Predominantly renal |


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
