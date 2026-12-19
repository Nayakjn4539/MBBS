---
status: pending
tags: []
subject: Biochemistry
topic: Hyperlipidemia
up: 424
---
# Familial chylomicronemia

### Familial Chylomicronemia Syndrome (FCS)

Familial chylomicronemia syndrome (also known as Type I hyperlipoproteinemia or Familial chylomicronemia) is a rare, autosomal recessive genetic disorder of lipid metabolism characterized by an inability to clear [[chylomicrons]] from the bloodstream, leading to massive [[hypertriglyceridemia]].

#### Genetics and Pathophysiology
*   **Inheritance Pattern:** Autosomal recessive.
*   **Primary Defect:** Impaired hydrolysis of [[triacylglycerols]] (TAG) within chylomicrons and [[very low-density lipoproteins]] (VLDL).
*   **Molecular Causes:** 
    *   **[[Lipoprotein lipase]] (LPL) deficiency:** The most common cause. LPL is the endothelial enzyme responsible for degrading TAGs in circulating lipoproteins.
    *   **[[Apolipoproteins|Apolipoprotein C-II]] (Apo C-II) deficiency:** Apo C-II is an essential coenzyme/activator for lipoprotein lipase. 
    *   *Note:* Both defects result in a profound failure to clear chylomicrons from the plasma, causing them to accumulate to massive levels.

> [!warning] Diagram Alert
> Pathophysiology and impaired clearance of chylomicrons in Familial Chylomicronemia Syndrome due to LPL or Apo C-II deficiency

#### Biochemical Findings and Lipid Profile
*   **Chylomicrons:** Massively elevated (fasting chylomicronemia).
*   **Triacylglycerols (TAGs):** Extremely high (fasting levels > 1000 mg/dL).
*   **[[Cholesterol]]:** Normal or elevated to a much lesser degree compared to triglycerides.
*   **High-density lipoprotein (HDL) & [[Low Density Lipoprotein|Low-density lipoprotein]] (LDL):** Typically decreased.
*   **Plasma Appearance:** Lactescent plasma (milky-white plasma) upon drawing blood.

#### Clinical Presentation
The disorder typically presents in early childhood and is characterized by the accumulation of lipids in various tissues:
1.  **[[Acute Pancreatitis]]:** Patients often present with recurrent abdominal pain due to severe attacks of pancreatitis (triggered by massive hypertriglyceridemia).
2.  **Eruptive Xanthomas:** Small, yellowish-white papules that appear in clusters on the back, buttocks, and extensor surfaces of the arms and legs. These lesions can be painless or pruritic and appear when lipid levels spike.
3.  **Lipemia Retinalis:** Opalescent or milky appearance of the retinal blood vessels observed during fundoscopic examination.
4.  **Hepatosplenomegaly:** Enlargement of the liver and spleen due to the uptake of excess circulating lipids by macrophages of the reticuloendothelial system.
5.  **Cardiovascular Risk:** Unlike other hyperlipidemias, FCS is **not** typically associated with an increased risk of premature coronary heart disease (CHD) or atherosclerosis.

#### Diagnostic Evaluation
| Diagnostic Test | Finding / Interpretation |
| :--- | :--- |
| **Refrigeration Test** | Serum kept at 4°C for 24 hours shows a **creamy layer over clear plasma**. (Contrast with Type V, which shows a creamy layer over milky plasma). |
| **Post-Heparin Lipolytic Activity** | Intravenous heparin injection normally releases endothelial-bound LPL into circulation. In FCS, lipolytic activity remains profoundly reduced. |
| **Plasma Mixing Study** | In Apolipoprotein C-II deficiency, the addition of normal plasma (which contains Apo C-II) will normalize LPL activity. It will not normalize activity in primary LPL deficiency. |
| **Genetic Testing** | Molecular sequencing of LPL or Apo C-II genes confirms the diagnosis. |

#### Management and Treatment
*   **Strict Dietary Modification:** The cornerstone of management is severe restriction of dietary fat intake.
*   **Medium-chain triglycerides (MCTs) Supplementation:** Dietary fats can be supplemented with MCTs, as they are absorbed directly into the portal circulation and do not require packaging into chylomicrons.
*   **Gene Therapy:** **Alipogene tiparvovec** is a novel gene therapy utilizing an adeno-associated viral vector encoding a gain-of-function LPL variant. It leads to skeletal myocyte expression of LPL and has been approved for severe cases of LPL deficiency.
*   *Note:* Standard lipid-lowering drugs (like statins) are largely ineffective for primary LPL deficiency. 

#### Mnemonic for Familial Chylomicronemia
To remember the core features of Type 1 Hyperlipoproteinemia, use **"1 LP"**:
*   **1** = **Type 1** hyperlipoproteinemia
*   **L** = **Lipoprotein lipase** deficiency (or Apo C-II) / **Lipemia retinalis**
*   **P** = **Acute Pancreatitis** / **Pruritic papules** (Eruptive xanthomas)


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
