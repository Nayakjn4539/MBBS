---
status: pending
tags: []
subject: Biochemistry
topic: Detoxification And Xenobiotics
up: 660
---
# Phase One reactions

### Overview of Xenobiotics and Detoxification

Xenobiotics (from the Greek *xenos* = stranger) are chemical compounds that are foreign to the human body. These include intentionally ingested substances like pharmacological drugs, as well as food additives, [[Preservation of Viscera and Sampling for Toxicology#Preservatives|preservatives]], pollutants, and chemical carcinogens. Additionally, certain bacterial metabolites produced in the gut (like indole, cadaverine, and tyramine) are treated as xenobiotics. 

The body must eliminate these compounds to prevent toxicity. Since most xenobiotics are highly lipophilic, they cannot be readily excreted by the kidneys and tend to accumulate in cellular membranes. To facilitate excretion, the body subjects these compounds to [[Biotransformation - Phase I|biotransformation]] (commonly called detoxification), which primarily occurs in the liver.

Biotransformation is divided into two distinct phases:
*   **Phase I reactions (Functionalization):** Introduce or unmask a polar functional group.
*   **Phase II reactions (Conjugation):** Attach a large, highly polar endogenous molecule (like [[glucuronic acid]] or [[glutathione]]) to the Phase I metabolite.

> [!warning] Diagram Alert
> Flowchart showing a lipophilic xenobiotic undergoing Phase I reactions (Oxidation, Reduction, Hydrolysis) to form a primary metabolite with a new functional group (-OH, -NH2, -COOH), followed by Phase II Conjugation to form a highly water-soluble excretory product

---

### Phase I reactions: The Functionalization Phase

The primary goal of Phase I reactions is to alter the foreign molecule by adding or exposing a reactive chemical group, such as a hydroxyl group (-OH), amino group (-NH2), sulfhydryl group (-SH), or carboxyl group (-COOH). This slight increase in polarity sets the stage for the subsequent Phase II reactions. 

*Mnemonic to remember Phase I mechanisms:* 
**ROH** (Think of the functional alcohol group "R-OH" created in Phase 1)
*   **R**eduction
*   **O**xidation (most common)
*   **H**ydrolysis 

#### 1. Oxidation
This is the most frequent and important Phase I reaction. It is primarily catalyzed by the Cytochrome P450 enzyme system (CYP450), a family of heme-containing enzymes located in the smooth [[endoplasmic reticulum]] of hepatocytes.

**Key features of the Cytochrome P450 enzyme system:**
*   Also known as mixed function oxidases (MFOs) or mono-oxygenases.
*   They require molecular oxygen ($O_2$) and [[NADPH]] as an electron donor.
*   **Reaction Formula:** $R-H + O_2 + NADPH + H^+ \rightarrow R-OH + H_2O + NADP^+$.
*   The CYP system is highly inducible by certain drugs (e.g., phenobarbital), which can lead to rapid metabolism and decreased efficacy of concomitantly administered medications like [[Warfarin Sodium|warfarin]].

**Other Non-CYP Oxidative Enzymes:**
| Enzyme Category | Function / Example |
| :--- | :--- |
| **Alcohol dehydrogenase** | Oxidizes alcohols to aldehydes (e.g., [[Alcohol - Acute and Chronic\|ethanol]] to acetaldehyde). |
| **Aldehyde dehydrogenase** | Oxidizes aldehydes to corresponding acids. |
| **Monoamine oxidases (MAO)** | Oxidative deamination of amines. |
| **Flavin-containing monooxygenases (FMO)** | Oxidize primary, secondary, and tertiary amines. |

#### 2. Reduction
Reduction reactions are less common than oxidations but play a vital role in metabolizing certain chemicals. 
*   Enzymes like azo reductases and nitro reductases target azo compounds and aromatic nitro compounds, reducing them to amines.
*   **Example:** Chloral (a hypnotic drug) undergoes reduction to yield trichloroethanol, which is then conjugated for excretion.
*   Compounds with disulfide (S-S) bonds are reduced to yield free sulfhydryl (-SH) groups.

#### 3. Hydrolysis
Foreign compounds containing ester bonds, amide bonds, or glycosidic bonds are subjected to hydrolytic cleavage.
*   **Enzymes involved:** Esterases, amidases, and glycosidases.
*   **Example 1:** [[Aspirin#Aspirin|Aspirin]] (acetylsalicylic acid) is hydrolyzed to salicylic acid and acetic acid.
*   **Example 2:** [[Atropine]] is hydrolyzed into tropic acid and tropin.

---

### Bioactivation (Toxication or Lethal Synthesis)

While the overarching goal of Phase I reactions is detoxification, these enzymatic modifications can occasionally transform a relatively inert substance into a highly reactive, toxic, or carcinogenic intermediate. This phenomenon is known as **bioactivation** or **toxication**.

**Clinical Examples of Bioactivation:**
*   **Acetaminophen toxicity:** In normal doses, [[acetaminophen]] undergoes glucuronidation and sulfation (Phase II). However, at toxic doses, these pathways saturate, and the drug is forced down a CYP450-dependent Phase I pathway (specifically CYP2E1), converting it into **N-acetyl-p-benzoquinoneimine (NAPQI)**. NAPQI is highly hepatotoxic, destroying liver proteins, [[lipids]], and [[nucleic acids]].
*   **Chemical carcinogens:** Pro-carcinogens like benzo[a]pyrene (found in tobacco smoke) are activated by epoxidation through CYP450 enzymes into potent, DNA-binding carcinogens.
*   **[[Alcohol - Acute and Chronic|Methanol poisoning]]:** Methanol is oxidized by alcohol dehydrogenase into formaldehyde, leading to severe toxicity and blindness.
*   **Prodrug activation:** Medicinally, bioactivation can be useful. Prodrugs are designed to remain inactive until metabolized by Phase I enzymes into their active therapeutic forms.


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
