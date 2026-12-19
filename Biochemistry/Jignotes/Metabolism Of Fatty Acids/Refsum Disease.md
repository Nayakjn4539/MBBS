---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 360
---
# Refsum Disease

### **Overview of Refsum Disease**
Refsum disease is a rare, inherited metabolic disorder of [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]] characterized by the defective degradation of branched-chain fatty acids. It specifically involves a failure in the alpha-oxidation pathway within the [[Peroxisomes|peroxisome]], leading to the toxic accumulation of phytanic acid in the blood and tissues. 

---

### **Biochemical Basis and Pathogenesis**
*   **Normal Pathway:** Phytanic acid is a 20-carbon branched-chain fatty acid derived from dietary phytol (an isoprenoid component of chlorophyll). Because it contains a methyl group at its beta-carbon, it cannot undergo standard [[beta-oxidation]]. Instead, it must first undergo alpha-oxidation in the peroxisome to remove the terminal carboxyl carbon as carbon dioxide, forming pristanic acid. Once converted to pristanic acid, the molecule can successfully undergo alternating cycles of beta-oxidation.
*   **Enzyme Defect:** In Refsum disease, there is a genetic deficiency of the enzyme **phytanic acid alpha-hydroxylase** (also known as phytanoyl-CoA oxidase or phytanic acid oxidase).
*   **Consequence:** The alpha-oxidation of phytanic acid is blocked. This leads to massive systemic accumulation of phytanic acid in the [[Blood|blood plasma]], [[Examination of the Newborn#Nervous System|nervous system]], and other organs. 
*   **Pathology:** The accumulated phytanic acid interferes with normal membrane function, protein prenylation, and gene expression, ultimately leading to severe cellular and neurological damage.

> [!warning] Diagram Alert
> flowchart showing the normal alpha-oxidation of phytanic acid to pristanic acid in peroxisomes and the exact metabolic block at phytanic acid alpha-hydroxylase leading to Refsum disease

---

### **Clinical Features**
The clinical manifestations of Refsum disease primarily involve the [[central nervous system]], [[peripheral nervous system]], and sensory organs. Symptoms are progressive and can be aggravated by the consumption of dairy or certain plant products. 

| System Involved | Clinical Manifestation | Description |
| :--- | :--- | :--- |
| **Ocular** | [[Retinitis Pigmentosa and Night Blindness\|Retinitis pigmentosa]] | Degeneration of the [[retina]] leading to night blindness and progressive loss of vision. |
| **Nervous System** | Peripheral polyneuropathy | Sensory and motor deficits, often presenting with weakness and numbness in extremities. |
| **Cerebellar** | [[Cerebellar ataxia]] | Unsteady gait, poor muscle coordination, and balance issues. |
| **Auditory** | Nerve deafness | Progressive [[sensorineural hearing loss]]. |
| **Dermatological** | [[Ichthyosis]] | Dry, rough, and highly scaly skin. |
| **Cardiovascular** | [[Cardiac arrhythmias]] | Abnormal heart rhythms which can be severe or life-threatening. |

---

### **Diagnosis**
*   **Blood Tests:** Markedly elevated serum phytanic acid levels.
*   **Clinical Presentation:** Triad of polyneuropathy, retinitis pigmentosa, and cerebellar ataxia.
*   **Enzyme Assay/Genetic Testing:** Reduced activity of phytanic acid alpha-hydroxylase in cultured [[Scleroderma|fibroblasts]] or specific genetic mutations. 

---

### **Management and Treatment**
Since humans cannot synthesize phytanic acid and obtain it strictly from dietary sources, the main treatment involves strict dietary modification.

1.  **Dietary Restriction:** Strict avoidance of foods containing phytanic acid and its precursor, phytol. 
    *   Avoid **dairy products** (e.g., milk, butter, cheese).
    *   Avoid **ruminant fat** and meat (beef, lamb).
    *   Avoid **green leafy vegetables** (due to high chlorophyll content).
2.  **Plasmapheresis:** Used in severe or acute exacerbations to rapidly lower circulating phytanic acid levels in the bloodstream.
3.  **Symptomatic Therapy:** Regular cardiac monitoring for [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] and supportive care for neurological symptoms.

---

### **Mnemonic for Refsum Disease**
Remember **REFSUM**:
*   **R** - Retinitis pigmentosa
*   **E** - Enzyme defect (Phytanic acid alpha-hydroxylase)
*   **F** - Fatty acid accumulation (Phytanic acid)
*   **S** - Scaly skin (Ichthyosis) and Sensory neuropathy
*   **U** - Unsteady gait (Cerebellar ataxia)
*   **M** - Milk, meat, and munching greens restricted (Dietary management)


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
