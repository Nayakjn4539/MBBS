---
status: pending
tags: []
subject: Biochemistry
topic: Transport Mechanisms
up: 45
---

# Secondary active transport

### Definition and Core Concept
Secondary active transport, also known as coupled transport or cotransport, is a mechanism of membrane transport where the movement of a substance *against* its concentration gradient is driven by the simultaneous movement of another substance (usually an ion like Na⁺ or H⁺) *down* its electrochemical gradient. 

Unlike [[primary active transport]], this system does not directly require the hydrolysis of [[adenosine triphosphate]] (ATP). Instead, it relies indirectly on energy. The driving ion's gradient is previously established and maintained by a primary active transporter, such as the [[sodium-potassium pump]] (Na⁺/K⁺-ATPase). 

> [!warning] Diagram Alert
> flowchart showing a primary active transport pump establishing a sodium gradient which then drives a secondary active transport carrier

### Mechanism of Action
1. **Gradient Establishment**: A primary active transporter uses ATP to pump an ion (e.g., Na⁺) out of the cell, creating a high extracellular concentration and a steep electrochemical gradient.
2. **Solute Binding**: The secondary active transporter protein binds both the driving ion (Na⁺) and the target molecule (e.g., glucose).
3. **Conformational Change**: The binding of the driving ion causes a conformational shift in the transporter protein, allowing the target molecule to bind and subsequently be translocated across the [[cell membrane]].
4. **Energy Transfer**: The thermodynamically favorable movement of the driving ion down its gradient provides the kinetic energy to "pull" or "push" the target molecule against its concentration gradient.

### Types of Secondary Active Transport
Based on the direction of movement of the two transported molecules, secondary active transport is classified into two main types:

#### 1. Symport (Cotransport)
In a symport system, the transporter carries two different solutes in the **same direction** across the [[plasma membrane]].
*   **Sodium-dependent glucose transporter (SGLT):** Found in the intestinal mucosa and the [[proximal convoluted tubule]] of the kidneys. It transports Na⁺ down its gradient and glucose against its gradient into the cell. 
    *   **SGLT1:** Found primarily in the intestine (absorbs dietary glucose/galactose).
    *   **SGLT2:** Found in the kidneys (reabsorbs filtered glucose).
*   **Sodium-amino acid cotransporter:** Facilitates the absorption of various amino acids from the intestinal lumen and renal tubules into the cells.
*   **Lactose-H⁺ symporter:** Found in *E. coli*, it utilizes a proton (H⁺) gradient to transport lactose into the bacterial cell.

#### 2. Antiport (Counter-transport / Exchange)
In an antiport system, the transporter moves two different solutes in **opposite directions** across the membrane.
*   **Chloride-bicarbonate exchanger (Band 3 protein):** Located in the [[ABO Blood Group System|erythrocyte membrane]], it transports HCO₃⁻ out of the cell in exchange for Cl⁻ entering the cell (the [[chloride shift]]), which is vital for carbon dioxide transport.
*   **Sodium-calcium exchanger (NCX):** Driven by the inward movement of Na⁺, it pumps Ca²⁺ out of cardiac and skeletal muscle cells to help maintain a low intracellular calcium concentration and facilitate muscle relaxation.
*   **Sodium-hydrogen exchanger (NHE):** Pumps H⁺ out of the cell while allowing Na⁺ to enter, playing a critical role in the regulation of intracellular pH.

> **Mnemonic to remember directions:**
> **S**ymport = **S**ame direction.
> **Anti**port = **Anti** (opposite) direction.

### Comparison of Transport Systems

| Feature | Symport | Antiport |
| :--- | :--- | :--- |
| **Direction of Solutes** | Both move in the same direction | Solutes move in opposite directions |
| **Energy Source** | Ion electrochemical gradient (indirect ATP) | Ion electrochemical gradient (indirect ATP) |
| **Example Carrier** | Sodium-glucose cotransporter | Chloride-bicarbonate exchanger |
| **Clinical Relevance** | Target of ORT for dehydration | Target for pH and fluid volume regulation |

### Clinical and Applied Significance

*   **[[Oral Rehydration Therapy]] (ORT):** Formulated with both sodium and glucose. The presence of both solutes allows the SGLT1 symporter in the intestinal epithelium to function effectively, driving the absorption of sodium, glucose, and subsequently water (by osmosis) to treat severe dehydration (e.g., in [[cholera]]).
*   **Phlorhizin Toxicity:** Phlorhizin is a competitive inhibitor of the sodium-dependent glucose transport system in the kidney. Exposure inhibits glucose reabsorption, resulting in renal glycosuria (glucose in the urine despite normal blood sugar levels).
*   **Gliflozins:** A class of pharmacological agents that specifically inhibit SGLT2 in the kidneys. By preventing glucose reabsorption, they induce controlled [[glycosuria]] and are used effectively in the management of [[type 2 diabetes mellitus]].
*   **Hartnup disease:** An autosomal recessive genetic disorder caused by a defect in the secondary active neutral amino acid transporter (specifically SLC6A19) in the apical membranes of the intestine and renal tubules. This leads to poor absorption and excessive renal excretion of neutral amino acids (like tryptophan), causing pellagra-like symptoms.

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
