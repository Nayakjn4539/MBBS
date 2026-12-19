---
status: pending
tags: []
subject: Biochemistry
topic: Transport Mechanisms
up: 54
---
# Important ABC proteins

### **ATP-Binding Cassette (ABC) Transporters**

ABC proteins represent a major class of primary active transport molecules that utilize the energy of [[adenosine triphosphate]] (ATP) hydrolysis to move various substrates across cellular membranes against their concentration gradients.

#### **Structural and Functional Characteristics**
*   **Core Structure:** All ABC transporters fundamentally share a four-domain architecture: 
    *   **Two Nucleotide-binding domains (NBDs):** Highly conserved sequences across all ABC proteins that act as the ATP-driven molecular motor.
    *   **Two Transmembrane domains (TMDs):** Contain multiple transmembrane helices that determine the substrate specificity. 
*   **Polypeptide Arrangement:** In some cases, all four domains are expressed on a single long polypeptide chain. In other cases, the ABC transporter is assembled from two separate subunits, each contributing one nucleotide-binding domain and one transmembrane domain.
*   **Cellular Localization:** While many are located in the [[plasma membrane]], specialized types are also embedded within the [[endoplasmic reticulum]], mitochondrial membranes, and lysosomal membranes.
*   **Energetics:** The transport stoichiometry is tightly coupled, typically requiring the hydrolysis of approximately one ATP molecule per molecule of substrate transported.

> [!warning] Diagram Alert
> Structure of a typical ABC transporter showing the two nucleotide-binding domains (NBDs) and two transmembrane domains (TMDs) embedded within the lipid bilayer, depicting the ATP-driven transport mechanism.

---

### **Important ABC Proteins in Human Physiology**

| Protein Name | Alternate Name | Physiological Function | Clinical Significance |
| :--- | :--- | :--- | :--- |
| **ABCA1** | ATP-binding cassette transporter A1 | Mediates the efflux of cellular [[cholesterol]] and [[phospholipids]] to lipid-poor apolipoprotein A-I (Apo A-I). | Essential for [[reverse cholesterol transport]] and the formation of high-density lipoprotein ([[High Density Lipoprotein\|HDL]]). Defects lead to severe HDL deficiency (e.g., Tangier disease). |
| **ABCG1** | ATP-binding cassette transporter G1 | Works in tandem with ABCA1 to facilitate further cellular cholesterol efflux to mature HDL particles. | Crucial for maintaining cellular lipid homeostasis and protecting against [[atherosclerosis]]. |
| **CFTR protein** | Cystic fibrosis transmembrane conductance regulator | Functions atypically as an ATP-gated chloride channel (Clâ») rather than an active pump. | Mutations cause [[cystic fibrosis]]. Evolution has eliminated its active pumping capability but preserved the ATP-dependent gating mechanism. |
| **P-glycoprotein** | MDR1 (Multidrug resistance protein 1) | Functions as a poly-specific drug efflux pump, actively removing xenobiotics and toxins from cells. | Responsible for the clinically challenging phenomenon of multidrug resistance in cancer cells, actively pumping chemotherapeutic agents out of the tumor cells. |

---

### **Clinical Spotlight: The Divergence of CFTR**
The CFTR protein is a unique evolutionary adaptation within the ABC transporter superfamily. While typical ABC proteins couple ATP hydrolysis to actively translocate a substrate across the membrane, the CFTR protein functions entirely as an ion channel for chloride ions. Evolution has stripped away the active pumping function but retained the nucleotide-binding domains to act as an ATP-gated switch regulating the opening and closing of the pore. 

### **Clinical Spotlight: P-glycoprotein and Multidrug Resistance**
The MDR1 gene product, P-glycoprotein, is recognized for its broad and highly poly-specific substrate binding. While it serves a protective physiological role in normal tissues (like the blood-brain barrier and intestinal epithelium) by expelling xenobiotics, its overexpression in neoplastic cells creates a formidable barrier to successful chemotherapy by actively clearing anti-cancer drugs out of the intracellular space.

> **Mnemonic:** **"ABC has 2+2"** 
> To remember the universal structure of **ABC transporters**: They always require **2 NBDs** (nucleotide-binding domains for ATP) and **2 TMDs** (transmembrane domains for substrate passage). 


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
