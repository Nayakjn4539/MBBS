---
status: pending
tags: []
subject: Biochemistry
topic: Transport Mechanisms
up: 44
---

### Primary Active Transport

Primary active transport is a carrier-mediated cellular mechanism that transports solute molecules across a biological membrane strictly against their concentration gradient or electrochemical gradient. This process strictly relies on the direct expenditure of metabolic energy, which is predominantly derived from the hydrolysis of [[adenosine triphosphate]] (ATP). 

#### Key Characteristics
*   **Energy Dependence:** Requires direct coupling to ATP hydrolysis.
*   **Direction of Transport:** Moves solutes from an area of lower concentration to an area of higher concentration (uphill transport). 
*   **Carrier Specificity:** Highly specific for the molecules being transported through transmembrane proteins.
*   **Mechanism:** Can operate as a uniport system (transporting a single solute) or as a cotransport system (transporting multiple solutes simultaneously, such as in an antiport fashion).

> [!warning] Diagram Alert
> overview of primary active transport mechanism across a lipid bilayer utilizing ATP hydrolysis

---

### Classification of Primary Active Transporters

Active transport proteins are broadly classified into four major families based on their structure, mechanism, and the types of molecules they transport.

#### 1. P-Type ATPases
These are multipass transmembrane proteins that undergo a transient, reversible phosphorylation (hence "P-type") on a specific amino acid residue during their catalytic cycle. 

*   **[[Sodium-Potassium Pump]] (Na+/K+-ATPase):** The most quintessential example of a P-type ATPase. 
    *   It maintains the high intracellular concentration of potassium ions and low intracellular concentration of sodium ions.
    *   **Mechanism:** Pumps **3 Na+ out** of the cell and **2 K+ into** the cell for every 1 molecule of ATP hydrolyzed.
    *   **Energy Expenditure:** This single pump can consume up to 30% of the total ATP expenditure of a resting cell.
*   **Calcium Pump (Ca2+-ATPase):** Another P-type transporter that actively pumps calcium ions out of the [[cytosol]] to maintain a very low intracellular Ca2+ concentration. Its activity is highly regulated by the calcium-binding protein [[calmodulin]].

> **Mnemonic:** 
> To remember the direction of the Sodium-Potassium pump, think of **"PUMP K IN"** (Pump Potassium IN).
> Alternatively: **3 N**a+ **O**UT (count the letters: N-A-O-U-T = 5 letters, but Na+ is 3 letters -> 3 out) and **2 K**+ **I**N (K-I-N = 3 letters, but K+ is 2 -> 2 in). 

#### 2. V-Type ATPases
*   The "V" stands for vacuolar. 
*   These are complex, multi-subunit proton pumps.
*   **Function:** They use ATP to pump protons into intracellular compartments (like [[lysosomes]], endosomes, and secretory vesicles), acidifying their interior. They are reversible ATP-driven pumps.

#### 3. F-Type ATPases
*   The "F" stands for factor.
*   These are structurally similar to V-type ATPases and are also reversible, ATP-driven proton pumps.
*   **Function:** Instead of using ATP to pump protons, they typically run in reverse in the [[mitochondria]] (as F1F0-ATP synthase), utilizing a proton gradient to synthesize ATP during [[Oxidative Phosphorylation|oxidative phosphorylation]].

#### 4. ABC Transporters (ATP-Binding Cassette)
*   A massive superfamily of membrane proteins that contain a highly conserved ATP-binding domain (the cassette).
*   **Mechanism:** They use the energy of ATP hydrolysis to drive the active transport of a wide variety of macromolecules, [[lipids]], and drugs across all cell membranes.

---

### Clinical Significance & Pathologies

Defects or pharmacological targeting of primary active transport systems play a major role in several diseases and therapies.

#### Pharmacological Inhibition
*   **[[Digitalis]] (Cardiac Glycosides):** A pharmacological agent used in heart failure that specifically inhibits the Na+/K+-ATPase. Inhibition leads to a buildup of intracellular Na+, which secondarily slows down the Na+/Ca2+ exchanger. This results in an accumulation of intracellular Ca2+, thereby increasing the force of myocardial contraction.

#### Genetic Mutations in ABC Transporters
Mutations in the genes encoding ABC transporters are responsible for a wide spectrum of hereditary diseases. 

| Disease | Defective Transporter | Pathological Consequence |
| :--- | :--- | :--- |
| **[[Cystic Fibrosis]]** | CFTR (Cystic Fibrosis Transmembrane Conductance Regulator) | A mutated ATP-dependent chloride channel leading to thick mucus in lungs and pancreatic insufficiency. |
| **[[High Density Lipoprotein\|Tangier Disease]]** | ABCA1 Transporter | Defect in efflux of [[cholesterol]] to Apo A-I. Leads to absent HDL, accumulation of cholesterol in phagocytes, and characteristic orange tonsils. |
| **Progressive Familial Intrahepatic Cholestasis (PFIC3)** | ABCB4 Gene (MDR3) | Impaired transport of [[phospholipids]] and [[bile acids]] across liver canaliculi, leading to severe liver disease. |
| **[[Dubin-Johnson Syndrome]]** | MRP2 (Multidrug Resistance Protein 2) | Defective transport of conjugated [[bilirubin]] into the bile, leading to conjugated [[Hereditary Hyperbillirubinemia\|hyperbilirubinemia]]. |

> [!warning] Diagram Alert
> mechanism of sodium potassium pump showing 3 Na moving out and 2 K moving in with ATP hydrolysis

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
