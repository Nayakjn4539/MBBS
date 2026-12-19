---
status: pending
tags: []
subject: Biochemistry
topic: Hyperlipidemia
up: 427
---


# Hyperchylomicronemia (Type I Hyperlipoproteinemia)

**Hyperchylomicronemia**, also known as Familial chylomicronemia syndrome (FCS) or Type I hyperlipoproteinemia, is a rare autosomal recessive genetic disorder of lipid metabolism characterized by an inability to clear dietary fats from the bloodstream, leading to a massive accumulation of [[chylomicrons]].

### Biochemical Defect
The disorder stems from a failure in the clearance of triacylglycerol (TAG) rich lipoproteins, caused by one of two primary mutations:
*   **Deficiency of [[Lipoprotein lipase]] (LPL):** An extracellular enzyme anchored to the capillary endothelium that hydrolyzes core triglycerides in circulating lipoproteins.
*   **Deficiency of [[Apolipoproteins|Apolipoprotein C-II]] (Apo C-II):** An essential protein cofactor and activator for LPL, normally donated to nascent chylomicrons by [[high-density lipoproteins]] (HDL) in the bloodstream.

> [!warning] Diagram Alert
> Flowchart demonstrating the normal metabolism of chylomicrons by lipoprotein lipase at the capillary endothelium versus the blocked pathway in hyperchylomicronemia

### Pathophysiology
Under normal physiological conditions, dietary lipids are absorbed by the intestinal mucosa, packaged into chylomicrons, and released into the lymphatic system before entering the blood. LPL normally degrades the triglycerides within these particles into [[free fatty acids]] and [[glycerol]] for tissue use or storage. In hyperchylomicronemia, this hydrolytic step is severely impaired. Consequently, chylomicrons pool massively in the plasma.

### Clinical Presentation
Symptoms often present in early childhood and are primarily driven by the physical occlusion of capillary beds and macrophage engulfment of excess lipids:
*   **[[Acute pancreatitis]]:** The most severe and frequent complication, presenting as recurrent bouts of agonizing abdominal pain. It occurs due to the breakdown of excess triglycerides in the pancreatic capillaries by pancreatic lipase, causing toxic tissue injury.
*   **Eruptive xanthomas:** Small, painless, yellowish-white papules appearing in clusters on the back, buttocks, and extensor surfaces of the arms and legs.
*   **Hepatosplenomegaly:** Enlargement of the liver and spleen resulting from the uptake of excess chylomicrons by the reticuloendothelial system (macrophages).
*   **Lipemia retinalis:** Opalescent or milky-appearing retinal blood vessels visualized during a fundoscopic examination.
*   *Note:* Unlike many other dyslipidemias, hyperchylomicronemia is **not** associated with an increased risk of [[atherosclerosis]] or premature coronary heart disease (CHD).

### Laboratory Findings and Diagnosis

| Diagnostic Parameter | Typical Finding in Hyperchylomicronemia |
| :--- | :--- |
| **Fasting Triglycerides** | Massively elevated, often > 1000 mg/dL. |
| **Fasting Cholesterol** | Normal or only slightly elevated. |
| **Visual Appearance of Plasma** | Milky, creamy, or lactescent plasma. |
| **Refrigeration Test** (4°C for 24h) | A thick, creamy layer of chylomicrons floats on top of a clear infranatant plasma layer. |
| **Lipoprotein Electrophoresis** | Heavy, distinct band remains at the origin (chylomicrons lack mobility). |

**Post-Heparin LPL Activity Assay:** 
Intravenous heparin is administered to release endothelial-bound lipoprotein lipase into the plasma. In this condition, overall lipolytic activity is profoundly reduced. 
*   *Differentiation:* If Apolipoprotein C-II is the deficient factor, the addition of normal plasma (which contains Apo C-II) will immediately normalize the LPL activity *in vitro*.

### Management and Treatment
*   **Dietary Fat Restriction:** The cornerstone of management is strict adherence to a low-fat diet (often < 20g/day) to prevent the formation of intestinal chylomicrons.
*   **Medium-chain triglycerides (MCTs):** Used as a dietary fat substitute. MCTs containing medium-chain fatty acids (C8-C14) are absorbed directly into the portal circulation bound to [[albumin]] and do not require packaging into chylomicrons or the action of lipoprotein lipase.
*   **Gene Therapy:** Alipogene tiparvovec is a recently developed adeno-associated viral vector gene therapy that encodes a gain-of-function LPL variant. It is delivered via intramuscular injection and allows skeletal myocytes to express functional LPL.

### Mnemonic
To easily remember the core features of Type 1 Hyperlipoproteinemia, think of the word **CHYLE**:
*   **C** - **C**hylomicrons massively elevated
*   **H** - **H**epatosplenomegaly
*   **Y** - **Y**ellow eruptive xanthomas
*   **L** - **L**ipoprotein Lipase (or Apo C-II) deficiency
*   **E** - **E**ye findings (lipemia retinalis)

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
