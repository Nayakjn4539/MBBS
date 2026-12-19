---
status: pending
tags: []
subject: Biochemistry
topic: Detoxification And Xenobiotics
up: 659
---

# Cytochrome P450

### Cytochrome P450 (CYP450)

#### Characteristics and Properties
*   The cytochrome P450 enzymes constitute a large superfamily of hemoproteins that act as monooxygenases (also known as mixed-function oxidases).
*   They are named for their characteristic absorption peak at 450 nm when exposed to [[carbon monoxide]] in a chemically reduced state.
*   **Subcellular Localization:** They are primarily located in the [[Cytoplasm and its organelles|smooth endoplasmic reticulum]] (microsomal fraction) of the liver, but are also found in the [[mitochondria]] of certain tissues like the adrenal gland.
*   **Structural Components:** They contain [[heme]] (iron porphyrin IX) as a prosthetic group, and the phospholipid [[phosphatidylcholine]] (lecithin) is an essential constituent for their enzymatic action.
*   **Genetics:** There are at least 57 cytochrome P450 genes in the human genome.

#### Reaction and Mechanism
*   These enzymes catalyze the insertion (monooxygenation) of one atom of molecular oxygen into a substrate, while the other oxygen atom is reduced to water.
*   The basic chemical reaction is: **RH + O2 + NADPH + H+ → R-OH + H2O + NADP+**.
*   The mechanism relies heavily on [[NADPH]] as the obligate coenzyme for providing reducing equivalents.

> [!warning] Diagram Alert
> Flowchart illustrating the general mechanism of the Cytochrome P450 monooxygenase reaction, including the transfer of electrons from NADPH through the reductase to the heme iron center

#### Cytochrome P450 Electron Transport Systems
The transfer of electrons from NADPH to the cytochrome P450 heme iron occurs via two main systems based on cellular location:
*   **Microsomal System ([[Endoplasmic Reticulum]]):** Electrons are transferred from NADPH to a flavoprotein called NADPH-cytochrome P450 reductase, which contains both FAD and FMN prosthetic groups, and then directly to the cytochrome P450.
*   **Mitochondrial System:** Found in organelles like the [[adrenal cortex]] for steroidogenesis, electrons are passed from NADPH to an FAD-containing reductase, then to an iron-sulfur protein called adrenodoxin, and finally to the cytochrome P450.

#### Nomenclature
*   **Family:** Designated by the prefix "CYP" followed by an Arabic numeral (e.g., CYP1, CYP2) for enzymes sharing greater than 40% amino acid sequence identity.
*   **Subfamily:** Designated by a capital letter (e.g., CYP3A) for enzymes sharing greater than 55% sequence identity.
*   **Isoform:** Identified by an additional trailing number (e.g., CYP3A4).

#### Biological Functions
##### 1. Metabolism of Xenobiotics (Phase I Reactions)
*   CYP450 enzymes hydroxylate a wide variety of xenobiotics (foreign compounds such as drugs, pollutants, [[pesticides]], and carcinogens).
*   These modifications make lipophilic (hydrophobic) compounds more water-soluble (hydrophilic), facilitating their excretion in urine or preparing them for Phase II conjugation reactions (e.g., with [[glucuronic acid]]).

##### 2. Metabolism of Endogenous Compounds
*   **Steroidogenesis:** Essential for the synthesis of [[steroid hormones]] from [[cholesterol]] (producing [[aldosterone]], [[cortisol]], [[testosterone]], and [[Cholesterol to steroid hormones|estradiol]]).
*   **Vitamin D:** Involved in the conversion of [[Vitamin D]] to its active metabolite, [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]].
*   **Lipid Metabolism:** Responsible for the oxygenation and metabolism of [[fatty acids]], [[prostaglandins]], and [[leukotrienes]].

#### Consequences of CYP450 Metabolism on Drugs
Biotransformation by CYP450 can result in three distinct pharmacological outcomes:
*   **Inactivation:** The active form of a drug is converted to an inactive form for elimination (e.g., the sedative [[Anticonvulsants#Diazepam|diazepam]] is metabolized to the inactive oxazepam).
*   **Activation:** An inactive prodrug is converted into its biologically active form (e.g., the allergy medication terfenadine is activated by CYP3A4 to the functional fexofenadine).
*   **Toxication / Carcinogenesis:** Inert compounds may be inadvertently converted into highly reactive, toxic, or carcinogenic molecules. 
    *   *Example 1:* Benzo[a]pyrene from cigarette smoke is converted by CYP1A1 into a potent carcinogen that binds to DNA.
    *   *Example 2:* [[Acetaminophen]] is metabolized by CYP2E1 into the highly toxic metabolite NAPQI (N-acetyl-p-benzoquinoneimine), which can cause severe liver cell necrosis.

#### Enzyme Induction and Inhibition (Drug Interactions)
*   Many CYP450 enzymes are inducible enzymes, meaning their synthesis can be upregulated by the administration of certain drugs or environmental factors.
*   **Inducers:** Drugs like phenobarbital induce CYP450 enzymes, which can dangerously accelerate the metabolism of concurrently administered drugs like the anticoagulant [[Warfarin Sodium\|warfarin]], rendering them less effective. Chronic consumption of [[Alcohol - Acute and Chronic|ethanol]] induces CYP2E1, increasing the risk of acetaminophen hepatotoxicity. The herbal remedy St. John's wort strongly induces CYP3A4.
*   **Inhibitors:** Inhibition of CYP450 enzymes prevents drug clearance, leading to toxic drug accumulations in the blood. For example, grapefruit juice inhibits CYP3A4, which can lead to dangerously high blood levels of drugs like [[atorvastatin]]. Azole antifungal agents (e.g., [[ketoconazole]]) and [[cimetidine]] are also potent clinical inhibitors.

#### Genetic Polymorphisms
*   There are significant genetic variations (polymorphisms) in the genes coding for CYP450 enzymes across the human population.
*   These mutations can create "poor metabolizers" or "ultrafast metabolizers," affecting drug efficacy and the incidence of adverse effects.
*   This forms the biochemical basis of [[Irinotecan#Pharmacogenomics|pharmacogenomics]], tailoring drug therapies based on individual genetic makeup.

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
