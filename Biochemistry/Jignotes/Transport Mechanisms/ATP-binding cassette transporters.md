---
status: pending
tags: []
subject: Biochemistry
topic: Transport Mechanisms
up: 50
---

# ATP-binding cassette transporters

ATP-binding cassette (ABC) transporters constitute a massive superfamily of integral membrane proteins that utilize the energy derived from ATP hydrolysis to drive the [[active transport]] of various molecules across cellular membranes. They are present in both the [[plasma membrane]] and the membranes of intracellular organelles (like the [[endoplasmic reticulum]], [[mitochondria]], and [[lysosomes]]).

#### Structural Organization
The architecture of ABC transporters is highly modular and highly conserved across species. The functional transporter typically requires four core domains:
*   **Two Transmembrane Domains (TMDs):** Each TMD typically consists of six transmembrane alpha-helices. The TMDs are highly variable and confer substrate specificity. They form the channel or passageway through the lipid bilayer.
*   **Two Nucleotide-Binding Domains (NBDs):** Also known as ATP-binding cassettes. These domains are located in the [[cytosol]] and contain highly conserved sequence motifs. They are responsible for binding and hydrolyzing [[Adenosine Triphosphate|ATP]] to power the transport process.

> [!warning] Diagram Alert
> Structure of an ABC transporter showing the two transmembrane domains spanning the lipid bilayer and the two cytosolic nucleotide-binding domains binding to ATP molecules

#### Mechanism of Action
1.  The substrate binds to a specific site on the transmembrane domains.
2.  Binding of ATP to the cytosolic nucleotide-binding domains induces a major conformational change in the transmembrane domains.
3.  This structural shift drives the transport of the substrate across the membrane against its concentration gradient or electrochemical gradient.
4.  Subsequent ATP hydrolysis and release of Adenosine Diphosphate and inorganic phosphate revert the transporter to its original resting conformation.
*   *Note:* Unlike P-type ATPases (e.g., [[sodium-potassium pump]]), ATP hydrolysis does *not* lead to the phosphorylation of the ABC transporter itself.

#### Classification and Physiological Roles
The human genome encodes at least 48 known members of the ABC transporter superfamily, which are broadly divided into seven sub-families designated **ABCA through ABCG**. They function in the influx or efflux of a diverse array of substrates:
*   [[Phospholipids]] and [[sphingolipids]]
*   [[Cholesterol]] and plant sterols
*   [[Bile salts]] and [[bile acids]]
*   Xenobiotics, chemotherapeutic agents, and toxins
*   [[Amino acids]], peptides, and [[Protein|proteins]]
*   Heavy metals and inorganic ions 

#### Highly Clinically Relevant ABC Transporters

*   **P-glycoprotein (MDR1 / ABCB1):** A critical member of the multidrug resistance (Mdr) family. It acts as an efflux pump for a wide variety of xenobiotics and hydrophobic drugs. Overexpression of the *MDR1* gene in tumor cells leads to rapid extrusion of anticancer drugs, resulting in refractory multidrug resistance in cancer chemotherapy.
*   **[[Cystic fibrosis|Cystic Fibrosis Transmembrane Conductance Regulator]] (CFTR / ABCC7):** A unique member of the superfamily. Evolution has stripped it of its active pumping ability; instead, it functions mechanically as an ATP-gated chloride channel. Defective CFTR leads to Cystic Fibrosis.
*   **Multidrug Resistance-Associated Proteins (MRPs):** Responsible for the cellular efflux of compounds conjugated to [[glutathione]], glucuronate, and sulfate. For example, MRP2 transports bilirubin glucuronides from the [[Bilirubin Metabolism|hepatocytes]] into the biliary tract.
*   **Sulfonylurea Receptor (SUR / ABCC8):** Functionally linked to an inward-rectifier potassium channel in pancreatic [[beta cells]]. It regulates glucose-induced [[insulin]] secretion and is the target of sulfonylurea drugs used in [[Type 2 Diabetes Mellitus]].
*   **ABCA1:** Mediates the efflux of unesterified cholesterol and phospholipids from peripheral cells to apolipoprotein A-I (apo A-I) in the formation of nascent [[High Density Lipoprotein|high-density lipoprotein]] (HDL).

#### Clinical Correlations & Associated Diseases

Mutations in various ABC transporter genes disrupt cellular homeostasis and are linked to several severe genetic diseases:

| Transporter Name | Substrate Transported | Associated Disease/Condition |
| :--- | :--- | :--- |
| **ABCA1** | Phospholipids / Cholesterol | [[High Density Lipoprotein\|Tangier disease]] (Familial HDL deficiency) |
| **CFTR (ABCC7)** | Chloride ions (Cl-) | Cystic Fibrosis |
| **ABCG5 / ABCG8** | Plant sterols | Sitosterolemia |
| **MRP2 (ABCC2)** | Bilirubin glucuronides | [[Dubin-Johnson syndrome]] |
| **BSEP (ABCB11)** | Bile salts | Progressive familial intrahepatic cholestasis (PFIC type 2) |
| **MDR3 (ABCB4)** | Long-chain [[phosphatidylcholine]] | Progressive familial intrahepatic cholestasis (PFIC type 3); Cholestasis of pregnancy |
| **ABCR (ABCA4)** | [[Phosphatidylethanolamine]] derivatives | Juvenile macular degeneration (Stargardt disease); [[Retinitis Pigmentosa and Night Blindness\|Retinitis pigmentosa]] |
| **TAP1 / TAP2** | Antigenic peptides | [[Ankylosing spondylitis]]; [[Celiac disease]]; Insulin-dependent diabetes mellitus |
| **ABC7** | [[Iron]] | Sideroblastic anemia with ataxia |

#### Mnemonics

To remember the major clinical conditions caused by ABC Transporter defects, use the mnemonic:
**"C**ertain **T**ransporters **D**rive **S**terols & **P**harmaceuticals"
*   **C** = Cystic Fibrosis (CFTR)
*   **T** = Tangier disease (ABCA1)
*   **D** = Dubin-Johnson syndrome (MRP2)
*   **S** = Sitosterolemia (ABCG5/8)
*   **P** = Progressive familial intrahepatic cholestasis (BSEP/MDR3) & P-glycoprotein (Drug resistance)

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
