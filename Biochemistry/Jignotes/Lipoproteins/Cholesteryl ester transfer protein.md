---
status: pending
tags: []
subject: Biochemistry
topic: Lipoproteins
up: 410
---

# Cholesteryl ester transfer protein

### Cholesteryl Ester Transfer Protein (CETP)

Cholesteryl ester transfer protein (CETP) is an essential plasma protein associated with High-density lipoprotein (HDL) in the blood. It plays a highly dynamic role in Lipoprotein metabolism by mediating the redistribution of lipids among circulating Plasma lipoproteins. 

#### Synthesis and Regulation
* **Site of Synthesis:** CETP is primarily synthesized and secreted by Hepatocytes (liver cells) and Adipocytes (fat cells).
* **Induction:** Its expression is significantly stimulated by diet-induced hypercholesterolemia.
* **Inhibition:** Apolipoprotein C-I (Apo C-I), a peripheral apoprotein found on the surface of lipoproteins, acts as a physiological inhibitor of CETP.

#### Mechanism of Action
The primary function of CETP is to facilitate the bidirectional exchange of nonpolar lipids between different Lipoproteins. 
* It transfers Cholesteryl esters (CE) *from* [[High Density Lipoprotein|HDL]] *to* Apo-B containing lipoproteins: Very-low-density lipoprotein (VLDL), Intermediate-density lipoprotein (IDL), and [[Low Density Lipoprotein\|Low-density lipoprotein]] (LDL). 
* In direct exchange, it transfers [[Triacylglycerols]] (TAG or TG) *from* [[Very low density Lipoprotein\|VLDL]], [[High Density Lipoprotein\|IDL]], and [[Low Density Lipoprotein|LDL]] *to* HDL.

| Direction of Transfer | Lipid Transferred | Source Lipoprotein | Destination Lipoprotein |
| :--- | :--- | :--- | :--- |
| **Outward from HDL** | Cholesteryl esters | HDL | VLDL, IDL, LDL |
| **Inward to HDL** | Triacylglycerols | VLDL, IDL, LDL | HDL |

> [!warning] Diagram Alert
> A schematic showing the CETP-mediated bidirectional exchange: an arrow pointing from a spherical HDL particle to a VLDL/LDL particle labeled "Cholesteryl Esters" and a reverse arrow pointing from VLDL/LDL back to HDL labeled "Triacylglycerols"

#### Role in Reverse Cholesterol Transport (RCT)
CETP is a critical component of the [[Reverse cholesterol transport]] pathway, which safely removes excess [[Cholesterol]] from peripheral tissues and delivers it back to the liver for excretion. 
1. **Relieving LCAT Inhibition:** As HDL collects free Cholesterol from peripheral tissues, the enzyme [[Lecithin-cholesterol acyltransferase]] (LCAT) esterifies it into Cholesteryl esters. If these esters build up too much inside the HDL core, they cause product inhibition of LCAT. By continuously transferring Cholesteryl esters out of HDL, CETP relieves this inhibition, allowing LCAT and HDL to continuously scoop up more peripheral Cholesterol.
2. **Hepatic Delivery via LDL/IDL:** The Cholesteryl esters that CETP transfers into VLDL, IDL, and LDL ultimately find their way back to the liver. As VLDL is catabolized down to LDL in the circulation, the LDL particles (now rich in the transferred Cholesteryl esters) bind to the LDL receptor on Hepatocytes and are cleared from the blood.

> **Mnemonic:** **CETP** = **C**holesteryl **E**sters **T**raded for **P**almitates/Pro-Triglycerides. (Remember that it strictly trades CE for TG between the "good" HDL and the "bad" VLDL/LDL). 

#### Clinical Significance and Pharmacology
* **Genetic CETP Deficiency:** A naturally occurring genetic mutation causing CETP deficiency has been identified in certain populations (e.g., in Japan). Individuals with this mutation lack functional CETP, which prevents the transfer of Cholesteryl esters out of HDL. As a result, they develop markedly high levels of HDL cholesterol and display a notably low incidence of Coronary heart disease and [[Atherosclerosis]]. 
* **Pharmacological Target (CETP inhibitors):** Because high HDL is cardioprotective, pharmaceutical companies hypothesized that blocking CETP would raise HDL and prevent heart attacks. 
* **Torcetrapib:** An oral drug developed by Pfizer designed to inhibit CETP. While it successfully produced massive increases in HDL levels by blocking the transfer of Cholesteryl esters, clinical trials revealed that Torcetrapib caused adverse effects, notably an increase in [[Blood pressure]]. Though this specific drug was halted, the search for safer, effective CETP blockers continues as a potential treatment for Cardiovascular disease.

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
