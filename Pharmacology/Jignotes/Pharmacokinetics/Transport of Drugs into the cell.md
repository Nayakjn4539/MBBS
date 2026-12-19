---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 11
---

# Transport of Drugs into the cell

### **Mechanisms of Drug Transport Across Biological Membranes**

For a drug to reach its target site, undergo drug absorption, distribute throughout the body, and eventually be eliminated, it must cross multiple biological membranes. The [[cell membrane]] is a semi-permeable lipid bilayer that regulates the transport of exogenous chemicals into the intracellular space. 

Drug transport mechanisms are broadly classified into four major categories based on their energy requirements and the use of carrier proteins.

#### **1. Passive Diffusion**
This is the most common mechanism of drug transport, accounting for the movement of the vast majority of drugs.
*   **Driving Force:** Drugs move *down* their concentration gradient (from an area of higher concentration to lower concentration).
*   **Energy Requirement:** None (no [[adenosine triphosphate]] is utilized).
*   **Saturability & Selectivity:** It is neither saturable nor carrier-mediated, meaning it is not subject to [[competitive inhibition]].
*   **Dependence on Physicochemical Properties:**
    *   **Lipid Solubility:** Highly lipid-soluble (lipophilic) and non-polar drugs dissolve freely in the cell membrane and cross rapidly.
    *   **Degree of Ionization:** Only the un-ionized fraction of a drug crosses the membrane. Highly ionized (polar/water-soluble) molecules are repelled by the lipid layer and depend on other transport mechanisms or pass through aqueous pores (if small enough).

> [!warning] Diagram Alert
> flowchart showing passive diffusion of un-ionized lipid-soluble drugs across the lipid bilayer compared to the repulsion of ionized water-soluble drugs

#### **2. Facilitated Diffusion**
*   **Driving Force:** Movement occurs *down* an electrochemical gradient.
*   **Energy Requirement:** None.
*   **Mechanism:** Requires specific transmembrane carrier proteins that undergo conformational changes to ferry the drug across the membrane.
*   **Characteristics:** Because it relies on limited carrier proteins, this process is highly selective, saturable at high drug concentrations, and susceptible to competitive inhibition by other structural analogs.
*   **Example:** The transport of [[Anti-Diabetic Drugs\|metformin]] into hepatocytes via the organic cation transporter 1 (OCT1) or the transport of [[Vitamin B1|thiamine]].

#### **3. Active Transport**
*   **Driving Force:** Drugs are pumped *against* their concentration gradient or electrochemical gradient.
*   **Energy Requirement:** Direct or indirect utilization of adenosine triphosphate (ATP) is required.
*   **Characteristics:** Highly selective, completely saturable, and subject to competitive inhibition.
*   **Subtypes of Active Transport:**
    *   **Primary Active Transport:** Energy is derived directly from the hydrolysis of ATP. This is mediated by the ATP-binding cassette (ABC) transporter superfamily. These often act as efflux pumps to expel drugs out of the cell.
    *   **Secondary Active Transport:** Energy is derived indirectly by utilizing an existing ion gradient (often Na+ or H+) created by primary active transporters (like the [[sodium-potassium pump]]). Mediated by the solute carrier (SLC) superfamily. 

#### **4. Endocytosis and Exocytosis**
Reserved for exceptionally large molecules that cannot cross via diffusion or transport proteins.
*   **Endocytosis (Pinocytosis):** The cell membrane invaginates, engulfs the drug molecule, and pinches off to form an intracellular vesicle. 
    *   *Example:* Cellular uptake of large [[Protein|proteins]], polypeptides, and [[Vitamin B12\|vitamin B12]] (when complexed with intrinsic factor).
*   **Exocytosis:** The reverse process where intracellular vesicles fuse with the cell membrane to secrete contents outward. 
    *   *Example:* Release of stored neurotransmitters like [[acetylcholine]] or [[norepinephrine]] from nerve terminals.

> [!warning] Diagram Alert
> sequential illustration showing the invagination of the cell membrane forming a vesicle during endocytosis

---

### **Factors Influencing Drug Transport**

The ability of a drug to cross into a cell is dictated heavily by patient physiological parameters and the drug's inherent properties.

| Factor | Effect on Drug Transport |
| :--- | :--- |
| **Molecular Size** | Smaller molecules (< 100-1000 Daltons) diffuse much faster. Bulky molecules like [[monoclonal antibodies]] cannot easily pass and require specialized transport or parenteral administration. |
| **Lipid-Water Partition Coefficient** | A higher ratio indicates higher lipophilicity, translating to more rapid and extensive passive diffusion across the lipid membrane. |
| **pH of the Medium** | Dictates the ionization state of the drug based on the Henderson-Hasselbalch equation. Acidic drugs remain un-ionized in acidic environments (e.g., gastric lumen) and basic drugs remain un-ionized in basic environments (e.g., small intestine). |
| **Surface Area** | A larger surface area (such as the microvilli of the small intestine) exponentially increases the rate of transport. |

> **Mnemonic for Ionization and Absorption:** 
> **LUNA**
> **L**ipid-soluble
> **U**n-ionized
> **N**on-polar
> **A**bsorbed
> *(Also remember: "Like absorbs Like" -> Weak acids are absorbed best in acidic media; weak bases are absorbed best in basic media).*

---

### **Clinical Significance of Efflux Transporters**

The transport of drugs *out* of cells is just as pharmacokinetically significant as their entry. The most prominent example is P-glycoprotein (P-gp), a primary active efflux transporter (ABC family) coded by the MDR1 gene.

*   **[[Intestinal Mucosa]]:** P-gp actively pumps absorbed drugs back into the gut lumen, limiting their oral bioavailability (e.g., [[digoxin]]).
*   **Blood-Brain Barrier:** It tightly restricts central nervous system exposure to potentially toxic xenobiotics. 
    *   *Clinical application:* [[Loperamide]] is a potent opioid, but P-gp continuously pumps it out of the [[central nervous system]], restricting its action strictly to the periphery (anti-diarrheal) without causing central respiratory depression or euphoria.
*   **[[Clinical Aspects of Neoplasia|Cancer Cells]]:** Overexpression of the multidrug resistance protein causes tumor cells to pump out chemotherapeutic agents, leading to target-site drug failure.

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
