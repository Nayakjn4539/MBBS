---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 634
---
# Alcoholic Liver Disease

### Pathogenesis
The pathogenesis of alcoholic liver disease is directly linked to the metabolism of alcohol in the liver. Chronic and excessive alcohol consumption leads to a sequence of toxic and metabolic derangements:
*   **Alcohol Metabolism:** Ethanol is primarily metabolized in the liver by alcohol dehydrogenase into acetaldehyde, which is further converted into acetate. This process alters the redox state of the [[Bilirubin Metabolism|hepatocytes]], leading to increased lipid synthesis and decreased lipoprotein excretion.
*   **Toxicity:** Acetaldehyde is highly toxic and induces lipid peroxidation and damage to the cellular cytoskeleton.
*   **Inflammation and Fibrosis:** Reactive oxygen species and cytokines released during alcohol metabolism stimulate [[Kupffer cells]] and Ito cells (perisinusoidal stellate cells), initiating inflammation and fibrogenesis.

> [!warning] Diagram Alert
> Flowchart showing the sequence of events from alcohol metabolism to steatosis, hepatitis, and cirrhosis

---

### Morphologic Spectrum of Alcoholic Liver Disease
Alcoholic liver disease manifests in three overlapping and progressive morphological stages:

#### 1. Alcoholic Steatosis (Fatty Liver)
This is the earliest and most common response to chronic alcohol consumption. It is potentially reversible upon cessation of alcohol intake.
*   **Gross Appearance:** The liver is markedly enlarged, heavy, yellow, greasy, and firm with a smooth, glistening capsule.
*   **Microscopy:** 
    *   **Microvesicular steatosis:** Initial accumulation of minute lipid droplets within the cytoplasm.
    *   **Macrovesicular steatosis:** More pronounced and common feature where large fat droplets coalesce, displacing the nucleus to the periphery of the cell.
    *   **Fat cysts:** Formed by the rupture of contiguous fat-containing hepatocytes.
    *   **Lipogranulomas:** Occasional focal collections of [[lymphocytes]], [[macrophages]], and multinucleated giant cells responding to released extracellular fat.

#### 2. Alcoholic Hepatitis
This stage typically develops acutely, often following a bout of heavy drinking superimposed on pre-existing fatty liver. It is a precursor to the development of cirrhosis.
*   **Microscopy:** 
    *   **Hepatocellular Necrosis:** Single or small clusters of hepatocytes, especially in the centrilobular area (zone 3), undergo ballooning degeneration and necrosis.
    *   **Mallory bodies (Alcoholic Hyalin):** Characteristic, but not entirely specific, dense, eosinophilic, intracytoplasmic inclusions located in the perinuclear zone of swollen hepatocytes. They represent tangled aggregates of cytoskeletal intermediate filaments (cytokeratins).
    *   **Inflammatory Infiltrate:** Predominantly composed of [[Leukocyte Classification#Neutrophils|neutrophils]] (polymorphs) surrounding the degenerating hepatocytes, especially those containing Mallory bodies. 
    *   **Fibrosis:** Development of pericellular and perivenular fibrosis, creating a characteristic web-like or **chickenwire-like appearance** (also termed **creeping collagenosis**).

#### 3. Alcoholic Cirrhosis 
The final and irreversible stage, constituting 60-70% of all cases of cirrhosis. It is also known as **Laennec’s cirrhosis**, **portal cirrhosis**, **hobnail cirrhosis**, or **nutritional cirrhosis**.
*   **Gross Appearance:** 
    *   Initially presents as a large, fatty liver with **micronodular cirrhosis** (nodules < 3 mm in diameter). 
    *   Over years, the liver shrinks, becomes non-fatty, and develops **macronodular cirrhosis** (nodules > 3 mm). 
    *   The capsular surface is studded with diffuse nodules resembling the sole of an old-fashioned shoe (**hobnail liver**). The nodules are tawny-yellow due to fat content.
*   **Microscopy:**
    *   **Nodular Pattern:** The normal lobular architecture is destroyed and replaced by regenerative nodules of varying sizes, lacking central veins.
    *   **Fibrous Septa:** Thick bands of collagen divide the hepatic parenchyma into nodules.
    *   **Hepatic Parenchyma:** An inverse relationship exists between the amount of fat in hepatocytes and the amount of fibrous scarring; as fibrosis progresses, the fat content reduces.
    *   **Inflammation and Proliferation:** Fibrous septa contain sparse mononuclear inflammatory cells and show reactive bile duct proliferation.

---

### Differentiating Alcoholic Liver Disease (ALD) from Nonalcoholic Steatohepatitis (NASH)

While both conditions share morphological similarities, they differ in clinical history and specific pathological details.

| Feature | Alcoholic Liver Disease (ALD) | Nonalcoholic Steatohepatitis (NASH) |
| :--- | :--- | :--- |
| **History of Alcohol Intake** | Present (chronic, excessive) | Absent or minimal |
| **Associated Risk Factors** | Alcoholism | Obesity, [[Type 2 Diabetes Mellitus]], hyperlipidemia ([[Metabolic syndrome]]) |
| **Mallory hyaline bodies** | More prominent | Less prominent |
| **Prominent Inflammatory Cells** | Neutrophils | [[Monocytes]] / Mononuclear cells |
| **AST/ALT Ratio** | > 2:1 | < 1:1 |

*Mnemonic to remember conditions associated with Mallory Hyaline Bodies: **New Indian WATCH** *
*   **N** - Nonalcoholic steatohepatitis (NASH)
*   **I** - Indian childhood cirrhosis
*   **W** - [[Wilson's disease]]
*   **A** - Alcoholic liver disease (ALD)
*   **T** - Tumor (Hepatocellular carcinoma)
*   **C** - Cirrhosis (Primary biliary cirrhosis)
*   **H** - Hyperplasia (Focal nodular hyperplasia)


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
