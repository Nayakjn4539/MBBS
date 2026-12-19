---
status: pending
tags: []
subject: Physiology
topic: Biliary Secretion
up: 653
---

# Mechanism of Bile Secretion

The secretion of bile by the liver is a continuous, active process that occurs in two distinct stages: primary canalicular secretion by [[Bilirubin Metabolism|hepatocytes]] and secondary modification by cholangiocytes in the biliary ducts. Bile serves as a critical excretory fluid for lipid-soluble waste products and aids in the digestion and absorption of dietary [[lipids]].

#### 1. Primary Canalicular Secretion (Hepatocyte Phase)
The initial portion of bile is formed within the hepatocytes and secreted into the microscopic bile canaliculi that lie between adjacent liver cells. This fluid is rich in [[bile acids]], [[cholesterol]], and other organic constituents.

**A. Basolateral Uptake (From Blood to Hepatocyte)**
*   Bile acids returning from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] via the [[enterohepatic circulation]] are extracted from the sinusoidal blood.
*   This uptake across the basolateral membrane of the hepatocyte is facilitated by specialized transport proteins:
    *   **NTCP** (Na+/taurocholate cotransporting polypeptide): Actively takes up conjugated bile acids.
    *   **OATP** (Organic anion transporting polypeptide): Takes up unconjugated bile acids, [[bilirubin]], and various xenobiotics.

**B. Intracellular Processing**
*   Once inside the hepatocytes, bile acids bind to cytosolic binding proteins.
*   Unconjugated bile acids are conjugated with the amino acids [[glycine]] or taurine to form water-soluble [[bile salts]].
*   Bilirubin is conjugated with [[glucuronic acid]] by the enzyme UDP-glucuronyl transferase to form bilirubin diglucuronide.

**C. Apical Secretion (From Hepatocyte to Canaliculus)**
Secretion across the apical (canalicular) membrane is an active process requiring [[adenosine triphosphate]] (ATP). It relies on specific ABC transporters (ATP-binding cassette transporters):
*   **BSEP (Bile Salt Export Pump):** Actively transports conjugated bile salts into the canaliculus. This is the primary driving force for bile flow (bile acid-dependent flow).
*   **MRP2 (Multidrug Resistance Protein 2):** Transports [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] and sulfated bile acids.
*   **MDR3 (Multidrug Resistance Protein 3):** Transports [[phosphatidylcholine]] (lecithin), which forms mixed micelles with bile salts and cholesterol to prevent stone formation and protect the biliary epithelium from the detergent effects of bile salts.
*   **ABCG5/ABCG8**: Secretes cholesterol into the canalicular lumen.

**D. Passive Permeation of Water and Electrolytes**
*   The active pumping of these osmotically active organic solutes into the enclosed canalicular space creates a strong osmotic gradient.
*   Water, sodium ions (Na+), calcium ions (Ca2+), and other [[Normal maintenance fluid and electrolyte requirements|electrolytes]] are passively pulled into the canalicular lumen, primarily through paracellular tight junctions. 
*   This makes the primary canalicular bile an isosmotic solution.

> [!warning] Diagram Alert
> Flowchart illustrating the basolateral uptake of bilirubin and bile salts from the sinusoids, intracellular conjugation in the hepatocyte, and active apical transport via BSEP, MRP2, and MDR3 into the bile canaliculus

#### 2. Secondary Ductular Secretion (Cholangiocyte Phase)
As the primary bile flows from the canaliculi into the bile ductules and larger bile ducts, its composition is significantly modified by the epithelial cells lining the ducts, known as cholangiocytes.

*   **Bicarbonate Secretion:** In response to the hormone [[secretin]] (released when acidic chyme enters the [[Parts of GI System|duodenum]]), cholangiocytes secrete a copious, watery fluid rich in bicarbonate ions (HCO3-).
*   **Mechanism:** Secretin increases intracellular [[Adenylyl Cyclase-cAMP System|cAMP]], which opens the CFTR (cystic fibrosis transmembrane conductance regulator) chloride channels. The efflux of chloride ions (Cl-) drives a Cl-/HCO3- exchanger, actively pumping bicarbonate into the ductal lumen. 
*   **Purpose:** This ductular secretion can more than double the total volume of bile. The highly alkaline fluid helps neutralize acidic gastric juice entering the small intestine.
*   **Scavenging:** Cholangiocytes actively reabsorb [[glucose]] and [[amino acids]] from the bile to prevent bacterial overgrowth within the biliary tree.

| Transport Protein | Location | Substrate/Function |
| :--- | :--- | :--- |
| **NTCP** | Basolateral membrane (Hepatocyte) | Uptake of conjugated bile acids from blood |
| **OATP** | Basolateral membrane (Hepatocyte) | Uptake of bile acids, bilirubin, xenobiotics |
| **BSEP** | Apical membrane (Hepatocyte) | Active secretion of conjugated bile acids into bile |
| **MRP2** | Apical membrane (Hepatocyte) | Active secretion of conjugated bilirubin |
| **MDR3** | Apical membrane (Hepatocyte) | Secretion of phosphatidylcholine (lecithin) |
| **CFTR** | Apical membrane (Cholangiocyte) | Secretion of Cl- to drive bicarbonate exchange |

#### 3. Storage and Concentration in the Gallbladder
Between meals, the sphincter of Oddi is closed, and bile is diverted into the gallbladder for storage.
*   The gallbladder epithelium actively reabsorbs Na+, Cl-, and water.
*   This concentrates the organic constituents (bile salts, bilirubin, cholesterol) by 5- to 15-fold.
*   Because bile salts group together into mixed micelles, they act as a single osmotically active particle, allowing concentrated gallbladder bile to remain isotonic.
*   The fluid becomes slightly more acidic as sodium is exchanged for protons via Na+/H+ exchangers.

> **Mnemonic for Hepatocyte Apical Transporters:**
> **B**etter **M**ake **M**ore **C**holesterol!
> *   **B** = **BSEP** (Bile Salts)
> *   **M** = **MRP2** (Metabolites like Bilirubin)
> *   **M** = **MDR3** (Membrane lipids/Lecithin)
> *   **C** = **ABCG5/8** (Cholesterol)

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
