---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 730
---

# Intermediate-Density Lipoproteins

### Intermediate-Density Lipoproteins (IDL)

Intermediate-density lipoprotein (IDL) is a transient, intermediate lipid-protein complex that forms during the metabolism of very-low-density lipoprotein (VLDL) in the bloodstream. It serves as a critical junction in [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]] and transport, primarily during the fasting phase when the body mobilizes stored fuels.

#### Formation of IDL
*   **Source Particle:** IDL is generated directly from the breakdown of VLDL particles. 
*   **Enzymatic Action:** As VLDL circulates, the enzyme [[lipoprotein lipase]] (LPL) expressed on skeletal myocytes, cardiomyocytes, and adipocytes extracts [[free fatty acids]] (FFAs) from the [[triglycerides]] (TG) carried in the VLDL.
*   **Remnant Generation:** The lipolytic extraction of these fatty acids shrinks the VLDL, forming a smaller, denser remnant particle known as intermediate-density lipoprotein (IDL).

> [!warning] Diagram Alert
> Flowchart showing the conversion of VLDL to IDL via lipoprotein lipase, and the subsequent two pathways of IDL processing in the liver

#### Composition and Modifications in Circulation
*   **Lipid Content:** IDL is relatively depleted of triglycerides compared to VLDL but remains rich in [[cholesterol]]. 
*   **Cholesterol Transfer:** While in circulation, IDL can receive additional cholesterol from [[High Density Lipoprotein|high-density lipoprotein]] (HDL) through the action of the enzyme cholesterol ester transport protein (CETP). Thus, the exact cholesterol content of the IDL remnant can vary.
*   **Apoproteins:** IDL contains crucial surface proteins, notably **ApoE** and **[[Apolipoproteins|ApoB100]]**, which dictate its clearance and further processing.

#### The Dual Fates of IDL
Once formed, IDL circulates to the liver where it is processed via one of two equally distributed pathways (approximately 50% of IDL goes down each path):

| Fate of IDL | Mechanism | Outcome / Final Destination |
| :--- | :--- | :--- |
| **Path 1: Hepatic Clearance** | Binds to ApoE-recognizing receptors on the surface of [[Bilirubin Metabolism\|hepatocytes]]. | Undergoes [[receptor-mediated endocytosis]] and is digested inside endolysosomes. The released lipids are reassembled into new VLDL particles to fuel tissues as fasting progresses. |
| **Path 2: Conversion to LDL** | Undergoes further digestion by hepatic lipase (a hepatocyte-specific LPL-related enzyme). | hepatic lipase extracts most of the remaining triglycerides. The ApoE protein dissociates from the particle, leaving only ApoB100. The resulting TG-poor, cholesterol-rich particle is [[Low-Density Lipoproteins\|low-density lipoprotein]] (LDL). |

*Mnemonic for the Fates of IDL:*
**IDL** is strictly strictly in the **MID**dle. It either goes into **M**acrophages/Endolysosomes (Endocytosed by liver) or **I**nto **D**ense **L**DL.

#### Clinical Significance
*   **LDL Precursor:** Because half of IDL converts into low-density lipoprotein (LDL), IDL is the direct obligate precursor to LDL. The dissociation of ApoE during this conversion ensures that LDL relies exclusively on ApoB100 for its eventual clearance by the LDL receptor. 
*   **Atherogenic Potential:** If the clearance mechanisms for remnant particles are impaired or overwhelmed, the accumulation of IDL and its product LDL leads to highly atherogenic conditions, predisposing individuals to vascular damage and cardiovascular diseases.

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
