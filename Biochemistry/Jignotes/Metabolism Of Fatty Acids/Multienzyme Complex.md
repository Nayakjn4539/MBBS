---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 366
---

# Multienzyme Complex

### Fatty Acid Synthase (FAS) Multienzyme Complex

The **Fatty Acid Synthase (FAS)** system is a highly specialized **multienzyme complex** responsible for the *de novo* synthesis of palmitate (a 16-carbon saturated fatty acid) from [[Acetyl-CoA carboxylase|acetyl-CoA]] and malonyl-CoA. This process occurs entirely within the [[cytosol]] of cells, particularly in the liver, kidney, brain, lung, lactating mammary glands, and adipose tissue. 

In mammals, birds, and yeast, the [[Multienzyme Complex|FAS complex]] exists as a single multifunctional polypeptide, whereas in bacteria (like *E. coli*), the enzymes involved in fatty acid synthesis exist as separate, independent proteins.

#### Structural Organization of the Mammalian FAS Complex
*   **Dimeric Structure:** The mammalian complex is a **homodimer** composed of two identical polypeptide monomers (Monomer I and Monomer II). 
*   **Spatial Arrangement:** The two subunits are arranged in a **"head-to-tail" (antiparallel)** or X-shaped configuration. 
*   **Simultaneous Synthesis:** Because of this antiparallel arrangement, the functional active sites of one monomer interact directly with the prosthetic group of the opposite monomer. This functional cooperation allows the complex to synthesize two separate fatty acid chains simultaneously.

> [!warning] Diagram Alert
> Structure of the dimeric Fatty Acid Synthase multienzyme complex showing the head-to-tail antiparallel arrangement of Monomer I and Monomer II, highlighting the interaction between the Acyl Carrier Protein of one subunit and the active sites of the other

#### Functional Domains of the FAS Complex
Each monomer is a single, long polypeptide chain that is functionally divided into three major domains containing distinct enzyme activities and an Acyl Carrier Protein:

| Domain / Unit | Component Enzymes | Primary Function |
| :--- | :--- | :--- |
| **First Domain (Condensing Unit)** | **Beta-ketoacyl synthase** (Condensing enzyme, CE) | Initial substrate binding site; catalyzes the condensation of acetyl and malonyl groups. |
| | **Acetyl transferase** (AT) | Transfers the acetyl group from acetyl-CoA to the enzyme. |
| | **Malonyl transacylase** (MT) | Transfers the malonyl group from malonyl-CoA to the ACP. |
| **Second Domain (Reduction Unit)** | **Beta-ketoacyl reductase** (KR) | Reduces the beta-keto group to a hydroxyl group (a step requiring [[NADPH]]). |
| | **Dehydratase** (DH) | Removes a water molecule to form a double bond. |
| | **Enoyl reductase** (ER) | Reduces the double bond to form a saturated acyl chain (requires NADPH). |
| | **Acyl Carrier Protein** (ACP) | Acts as a flexible arm carrying the growing fatty acyl chain. |
| **Third Domain (Releasing Unit)** | **Thioesterase** (TE) / Deacylase | Cleaves the completed 16-carbon palmitate from the enzyme complex. |

#### The Acyl Carrier Protein (ACP)
*   The ACP acts as the dynamic "robotic arm" of the multienzyme complex.
*   It contains the vitamin **[[pantothenic acid]]** (Vitamin B5) in the form of a **4'-phosphopantetheine group**.
*   This prosthetic group functions much like Coenzyme A (CoA); it carries the growing fatty acyl groups via high-energy **thioester linkages** and shuttles the intermediate carbon chains from one catalytic active site to the next within the complex.

#### Sequence of Reactions in Fatty Acid Synthesis
The elongation of a fatty acid chain involves a repetitive, four-step cyclic process that occurs across the enzymatic domains of the FAS complex. With each cycle, the chain grows by two carbon units:

1.  **Condensation:** Coupling of the acetyl group and the malonyl group with the release of carbon dioxide (CO2), catalyzed by beta-ketoacyl synthase.
2.  **Reduction:** The beta-keto group is reduced to an alcohol using NADPH as the electron donor, catalyzed by beta-ketoacyl reductase.
3.  **Dehydration:** Removal of a water molecule to generate a trans double bond, catalyzed by dehydratase.
4.  **Reduction:** The double bond is reduced to a saturated single bond using a second molecule of NADPH, catalyzed by enoyl reductase.

*Mnemonic to remember the four-step sequence of fatty acid synthesis:* 
**"CRDR"** -> **C**ells **R**equire **D**aily **R**eduction (**C**ondensation, **R**eduction, **D**ehydration, **R**eduction).

#### Release of the Final Product
*   The **CRDR** cycle repeats sequentially, using a new molecule of malonyl-CoA for each round to donate a two-carbon unit. 
*   Once the chain reaches exactly 16 carbons in length, the thioesterase domain recognizes the chain length and cleaves the thioester bond. 
*   This terminates the synthesis process and releases free **palmitate** (palmitic acid), the primary end product of the FAS complex.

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
