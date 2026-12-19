---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 215
---

# Metachromatic Leukodystrophy

### Metachromatic Leukodystrophy (MLD)

**Metachromatic leukodystrophy** is a severe, inherited lysosomal storage disease that belongs to the broader category of sphingolipidoses. It is characterized by the inability of the body to properly degrade specific [[sphingolipids]], leading to their toxic accumulation in tissues, particularly within the [[central nervous system]].

#### Biochemical Defect
The core pathogenesis of MLD revolves around a breakdown in the normal lipid degradation pathway within lysosomes. 

*   **Primary Enzyme Deficiency:** There is a genetic defect leading to a deficiency of the lysosomal enzyme **arylsulfatase A** (also known as cerebroside sulfatase).
*   **Alternative Deficiency:** In some rare variant cases, the enzyme itself may be normal, but there is a deficiency in the essential activator protein **saposin B** (SAP-1), which is required for the enzyme to interact with its lipid substrate. 
*   **Accumulated Substrate:** Because of this enzymatic blockade, **[[sulfatides]]** (specifically sulfogalactosyl ceramide or sulfogalactocerebroside) rapidly accumulate in the tissues. 

> [!warning] Diagram Alert
> Flowchart illustrating the degradation of sulfatides by arylsulfatase A into galactocerebroside, with a prominent block indicating the enzymatic defect in metachromatic leukodystrophy

#### Pathophysiology and Tissue Alterations
*   **Altered Lipid Ratios:** In a healthy brain, the normal ratio of cerebroside to sulfatide is approximately 3:1. In a patient suffering from MLD, the excessive buildup shifts this ratio drastically to 1:4.
*   **Nerve Damage:** The massive accumulation of sulfatides is highly toxic to the nervous system, leading to profound and progressive **demyelination** (destruction of the myelin sheath) in the white matter of the brain and peripheral nerves.

#### Clinical Manifestations
The disease typically presents with progressive neurologic deterioration, but the timeline and specific symptoms vary based on the age of onset:

1.  **Late Infantile Type:**
    *   Usually manifests before 3 years of age.
    *   Presents with gross involvement of the central nervous system.
    *   Symptoms include significant mental retardation, ataxia (loss of coordination), [[Lower Motor Neurons|hypotonia]] (decreased muscle tone), and progressive paralysis.
    *   Patients also experience difficulties in speech and visual impairments like [[optic atrophy]].
2.  **Adult Type:**
    *   Initially presents primarily with psychiatric manifestations and psychologic disturbances.
    *   As the disease advances, it leads to severe, progressive [[Vascular Dementia|dementia]].

#### Histological Diagnosis
A hallmark diagnostic feature of MLD relates to how the accumulated lipids interact with specific tissue stains.
*   **Metachromasia:** When affected nerve tissues are stained with **cresyl violet** dye, the accumulated sulfatides cause the nerves to stain a characteristic yellowish-brown color instead of the expected violet. This unique color-shifting property is called metachromasia, giving the disease its name. 

#### Summary Table: Key Features of MLD

| Feature | Description |
| :--- | :--- |
| **Disease Group** | Sphingolipidoses / Lysosomal storage disease |
| **Enzyme Deficient** | Arylsulfatase A (or saposin B) |
| **Accumulated Lipid** | Sulfatide (sulfogalactosyl ceramide) |
| **Key Pathology** | Severe demyelination in white matter |
| **Diagnostic Stain** | Cresyl violet (shows metachromasia) |

#### 🧠 Mnemonic to Remember MLD
**"A Meta-Safari"** 
*   **Meta** = **Meta**chromatic leukodystrophy
*   **S** = **S**ulfatides (accumulated lipid)
*   **A** = **A**rylsulfatase **A** (deficient enzyme)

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
