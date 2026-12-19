---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 553
---
# ALA Synthase

### Overview of ALA Synthase
ALA synthase (Aminolevulinic acid synthase or ALAS) is the rate-limiting and committed enzyme in the heme biosynthesis pathway. It plays a central role in controlling the production of [[heme]], which is essential for the function of hemoproteins like [[hemoglobin]], [[myoglobin]], and [[cytochrome P450]].

*   **Reaction Catalyzed:** It catalyzes the condensation of succinyl-CoA (an intermediate of the [[Citric Acid Cycle|TCA cycle]]) and the amino acid [[glycine]] to form delta-aminolevulinic acid (ALA), releasing carbon dioxide and [[Co-enzymes\|coenzyme A]].
*   **Location:** The reaction takes place strictly within the [[mitochondria]]. 
*   **Coenzyme Requirement:** The enzyme has an absolute requirement for pyridoxal phosphate (PLP, the active form of [[vitamin B6]]).

*Mnemonic:* **"A Lass Needs B6"** to remember that **ALAS**ynthase requires Vitamin **B6** (PLP) to function.

> [!warning] Diagram Alert
> Biochemical reaction showing the condensation of Succinyl-CoA and Glycine into delta-aminolevulinic acid via ALA Synthase with PLP as a cofactor

---

### Isoforms of ALA Synthase
There are two distinct isoenzymes of ALA synthase encoded by different genes, which vary in their tissue distribution and regulatory mechanisms. 

*Mnemonic:* **"1 for All, 2 for Blood"** 
*   ALAS**1** is ubiquitous (found in **all** tissues).
*   ALAS**2** is specific to erythroid cells (red **blood** cell precursors).

| Feature | ALAS1 (Hepatic/Housekeeping Form) | ALAS2 (Erythroid Form) |
| :--- | :--- | :--- |
| **Tissue Expression** | Ubiquitous (expressed in all tissues); prominently studied in the liver | Exclusively expressed in [[Iron\|erythroid precursor cells]] in the bone marrow |
| **Feedback Inhibition by Heme** | Yes (Strongly repressed and inhibited by heme) | No |
| **Induction by Drugs** | Yes (e.g., induced by [[barbiturates]]) | No |
| **Regulation by Iron** | No | Yes (mRNA contains an iron response element) |
| **Associated Genetic Disorder** | No known symptomatic deficiencies (lethal if absent) | X-linked sideroblastic anemia (loss of function); X-linked protoporphyria (gain of function) |

---

### Regulation of ALA Synthase
The regulation of heme biosynthesis heavily depends on the control of ALA synthase. Because the enzyme has a very short biological half-life (about 60 minutes), its activity is primarily modulated by altering its synthesis and mitochondrial translocation.

#### 1. Regulation of ALAS1 (Hepatic)
*   **Feedback Repression and Inhibition:** Heme and its oxidized derivative hematin act as negative regulators. High intracellular levels of heme pool inhibit the transcription, translation, and mitochondrial translocation of ALAS1. Heme also directly acts as an allosteric inhibitor of the enzyme's activity.
*   **Drug Induction:** Many drugs (such as barbiturates, griseofulvin, and [[anticonvulsants]]) are metabolized in the liver by the cytochrome P450 system. The administration of these drugs heavily upregulates the synthesis of cytochrome P450, rapidly consuming intracellular heme. This depletion of the heme pool removes the feedback inhibition on ALAS1, leading to massive enzyme induction (gene derepression). 
*   **Glucose Effect:** A high cellular concentration of [[glucose]] prevents the induction of ALAS1. This is the biochemical rationale for administering intravenous glucose (along with hematin) to abort acute attacks in patients with hepatic porphyrias.

#### 2. Regulation of ALAS2 (Erythroid)
*   **Iron Regulation:** ALAS2 is not regulated by heme. Instead, its mRNA contains an iron response element (IRE) at its 5' end. Synthesis of the enzyme is stimulated only when intracellular [[iron]] levels are adequate, ensuring that porphyrin ring synthesis matches iron availability for final heme assembly. 

> [!warning] Diagram Alert
> Flowchart showing the feedback inhibition of ALAS1 by heme, its induction by cytochrome P450-metabolized drugs, and the glucose repression mechanism

---

### Clinical Significance and Associated Disorders

#### 1. Vitamin B6 Deficiency and Drug Interactions
Since ALA synthase requires pyridoxal phosphate as a coenzyme, a deficiency in vitamin B6 directly impairs [[heme synthesis]].
*   **Drug-Induced Impairment:** Drugs like [[isoniazid]] (INH), used for tuberculosis, can deplete vitamin B6 levels. This decreases the availability of PLP, reducing ALA synthase activity and potentially causing microcytic hypochromic anemia or sideroblastic anemia.

#### 2. X-Linked Sideroblastic Anemia
*   **Pathogenesis:** Caused by a loss-of-function mutation in the gene encoding ALAS2. 
*   **Characteristics:** Without functional ALAS2, erythroid precursor cells cannot synthesize adequate protoporphyrin. However, iron continues to be transported into the mitochondria of these cells. The iron accumulates, forming a ring around the nucleus, creating characteristic ringed sideroblasts visible on bone marrow biopsy.

#### 3. X-Linked Protoporphyria
*   **Pathogenesis:** A rare gain-of-function mutation in the ALAS2 gene.
*   **Characteristics:** Leads to an overproduction of protoporphyrin IX that outpaces the incorporation of iron, causing photosensitivity and liver damage.

#### 4. Role in Lead Poisoning
*   While [[lead poisoning]] primarily inhibits subsequent enzymes in the pathway ([[ALA dehydratase]] and ferrochelatase), the resulting severe drop in heme levels removes the feedback repression on ALAS1. 
*   This causes a compensatory overactivity of hepatic ALA synthase, leading to massive accumulation and urinary excretion of delta-aminolevulinic acid (ALA), which acts as a neurotoxin and contributes to the neurological symptoms of lead poisoning.

#### 5. Acute Porphyria Attacks
*   In patients with genetic defects in subsequent heme synthesis enzymes (e.g., [[Acute Intermittent Porphyria]] with defective porphobilinogen deaminase), exposure to inducing drugs (like barbiturates) dramatically upregulates ALAS1. 
*   Because the downstream pathway is blocked, toxic precursors (delta-aminolevulinic acid and [[porphobilinogen]]) accumulate, precipitating severe neurovisceral attacks (abdominal pain, neuropathy, psychiatric symptoms).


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
