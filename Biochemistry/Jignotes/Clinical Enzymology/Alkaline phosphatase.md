---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 139
---

# Alkaline phosphatase

### Overview of Alkaline Phosphatase (ALP)

Alkaline phosphatase (ALP) is a nonspecific metalloenzyme that catalyzes the hydrolysis of aliphatic, aromatic, or heterocyclic phosphate esters at an alkaline pH. In clinical enzymology, evaluating serum ALP levels is highly significant for diagnosing and monitoring hepatobiliary and bone disorders.

**Key Biochemical Properties:**
*   **Optimal pH:** Functions optimally between a pH of 9 and 10.
*   **Cofactors and Activators:** It is activated by [[magnesium]] and [[manganese]] ions, and zinc is a core constituent metal ion of the enzyme. 
*   **Cellular Localization:** Functions as an ecto-enzyme (present on the outer cell membrane) and is heavily associated with cellular transport mechanisms in various organs.

> **Mnemonic for Major Tissue Sources of ALP: BLIP**
> *   **B**one ([[osteoblasts]])
> *   **L**iver (epithelial cells of biliary canaliculi)
> *   **I**ntestine (intestinal mucosa)
> *   **P**lacenta

### Reference Values
*   **Adults:** 40–125 U/L or 3–13 KA units/dL (King Armstrong units).
*   **Children:** The upper limit of the normal reference range is naturally much higher in growing children and infants due to active bone growth and physiological osteoblastic activity.

### Clinical Significance of Alkaline Phosphatase

Serum ALP elevations are critical diagnostic markers for two primary organ systems: the hepatobiliary system and the skeletal system.

#### 1. Hepatobiliary Diseases
*   **Moderate Elevation (2–3 times upper limit):** Seen in parenchymal liver diseases such as infective hepatitis, alcoholic hepatitis, and [[hepatocellular carcinoma]]. Inflammatory edema in hepatitis can produce a transient obstructive phase leading to this mild elevation.
*   **Marked Elevation (10–12 times upper limit):** Strongly indicative of extrahepatic obstruction (classic [[Post-Hepatic Jaundice|obstructive jaundice]] or cholestasis). Common etiologies include gallstones (cholelithiasis) or carcinoma of the head of pancreas putting pressure on the bile duct. 
    *   *Pathophysiology:* ALP is actively synthesized by the epithelial cells of the biliary canaliculi. Obstruction and subsequent irritation of the biliary tract induce the synthesis and secretion of ALP into the bloodstream.
*   **Intrahepatic Cholestasis:** High levels can also be caused by drugs (e.g., [[chlorpromazine]]) or the cholestatic phase of [[Acute viral Hepatitis|viral hepatitis]].

#### 2. Bone Diseases
Drastically high levels (10–25 times the upper limit) are observed when there is pathologically enhanced osteoblastic activity. 
*   **Common Conditions:** [[Paget's disease of bone]] (osteitis deformans), [[Rickets|rickets]], [[osteomalacia]], [[osteoblastoma]], metastatic carcinoma of bone, and severe [[hyperparathyroidism]].

> [!warning] Diagram Alert
> flowchart showing the differentiation of elevated alkaline phosphatase into hepatic versus bone origins using isoenzyme electrophoresis and heat stability tests

### [[Enzyme|Isoenzymes]] of Alkaline Phosphatase

Different tissues produce distinct isoforms of ALP. Separation of these isoenzymes (via [[Biochemistry/Jignotes/Plasma Proteins/Electrophoresis]], heat stability, or specific chemical inhibitors) helps pinpoint the exact source of elevated serum ALP.

| Isoenzyme | Tissue Origin | Clinical Significance & Characteristics |
| :--- | :--- | :--- |
| **Alpha-1 ALP** | Epithelial cells of biliary canaliculi | Constitutes ~10% of total activity; significantly increased in obstructive jaundice. |
| **Alpha-2 Heat Labile ALP** | Hepatic sinusoidal cells | Elevated in hepatic diseases. |
| **Alpha-2 Heat Stable ALP** | [[Placenta Functions\|Placenta]] | The most heat-stable isoenzyme; strongly inhibited by [[phenylalanine]]. Increased in late normal pregnancy. |
| **Pre-beta ALP** | Osteoblasts (Bone) | Heat labile (destroyed at 56°C for 10 min); constitutes ~50% of normal plasma ALP. Serves as a specific marker for bone diseases and bone formation. |
| **Gamma ALP** | Intestinal cells | Inhibited by phenylalanine; contributes ~10% of plasma ALP. Elevated in [[ulcerative colitis]]. |
| **Leukocyte ALP (LAP)** | [[White Blood Cells\|Leukocytes]] | Significantly decreased in [[chronic myeloid leukemia]] and increased in [[Lymphoma\|lymphomas]]. |
| **Regan Isoenzyme** | Ectopic production by [[Molecualr Basis of Cancer\|cancer cells]] | A carcino-placental isoenzyme (resembles placental Alpha-2 heat stable ALP). Elevated in carcinoma of lung, liver cancer, and intestinal carcinoma. |
| **Nagao Isoenzyme** | Ectopic production by cancer cells | Variant of Regan isoenzyme; detected in metastatic carcinoma of pleural surfaces and adenocarcinoma of [[pancreas]] and bile duct. |

> **Mnemonic for Heat Stability of ALP Isoenzymes:**
> *"**Bone** **B**urns, **Placenta** **P**ersists"*
> The Bone isoenzyme (Pre-beta ALP) is highly heat labile, while the Placental isoenzyme (Alpha-2 Heat stable ALP) resists heat destruction.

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
