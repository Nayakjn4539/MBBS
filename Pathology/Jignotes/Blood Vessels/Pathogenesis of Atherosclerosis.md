---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 359
---

# Pathogenesis of Atherosclerosis

#### 1. The Reaction-to-Injury Hypothesis
This is the most widely accepted theory for the pathogenesis of [[atherosclerosis]]. It proposes that atherosclerosis is a chronic inflammatory response and an attempt at healing by the arterial wall in response to chronic endothelial injury.

The sequence of events occurs as follows:
*   **Step 1: Endothelial Injury and Dysfunction**
    *   Chronic injury to the [[Mechanisms maintining Fluidity of Blood|endothelium]] is the initiating event.
    *   Causes of injury include hyperlipidaemia, haemodynamic forces (like [[systemic hypertension]]), toxins (e.g., from cigarette smoke), and viruses.
    *   Injury leads to [[Pathogenesis of Atherosclerosis|endothelial dysfunction]], characterized by increased vascular permeability, enhanced leukocyte adhesion, and altered gene expression.
*   **Step 2: Accumulation of [[Lipoproteins]]**
    *   Lipoproteins, predominantly [[Low-Density Lipoproteins\|low-density lipoprotein]] ([[Low Density Lipoprotein|LDL]]), accumulate in the tunica intima of the vessel wall.
    *   Within the intima, LDL undergoes oxidative modification by free radicals to form oxidized LDL.
*   **Step 3: Inflammation and [[Leukocyte Recruitment]]**
    *   Dysfunctional endothelial cells express adhesion molecules (such as VCAM-1) and secrete [[chemokines]].
    *   Circulating [[monocytes]] and [[T lymphocytes]] adhere to the endothelium and migrate into the intima.
*   **Step 4: [[Macrophage Activation]] and Foam Cell Formation**
    *   Migrated monocytes transform into [[macrophages]].
    *   Macrophages engulf the oxidized LDL via their scavenger receptors.
    *   Because oxidized LDL cannot be completely degraded, it accumulates intracellularly, converting the macrophages into lipid-laden foam cells. 
    *   Death of these cells releases [[lipids]] and necrotic debris into the extracellular space.
*   **Step 5: Platelet Adhesion**
    *   Endothelial injury exposes the underlying subendothelial extracellular matrix, promoting platelet adhesion and activation.
    *   Activated [[platelets]], macrophages, and endothelial cells release various [[Cytokines|cytokines]] and growth factors, including platelet-derived growth factor (PDGF), fibroblast growth factor (FGF), and transforming growth factor-alpha (TGF-Î±).
*   **Step 6: Smooth Muscle Cell Proliferation and Matrix Synthesis**
    *   The released growth factors stimulate the recruitment and migration of smooth muscle cells from the tunica media into the intima.
    *   These proliferating smooth muscle cells synthesize [[Pathogenesis of Atherosclerosis\|extracellular matrix]] (ECM) proteins, including [[Alveolar-Capillary Membrane|collagen]], elastin, and [[Mucopolysaccharides#Proteoglycans|proteoglycans]].
    *   This progressive ECM deposition ultimately results in the formation of a fibrous plaque (the mature atheroma).

> [!warning] Diagram Alert
> Flowchart detailing the stepwise progression from endothelial injury to the formation of a complicated atheromatous plaque via the reaction-to-injury hypothesis

> **Mnemonic for the Reaction-to-Injury Sequence:**
> **E**lephants **L**ike **I**ngesting **M**assive **P**eanut **S**hells
> *   **E**ndothelial injury
> *   **L**ipid accumulation (Oxidized LDL)
> *   **I**nflammation (Monocyte/T-cell migration)
> *   **M**acrophage activation & Foam cell formation
> *   **P**latelet adhesion & Growth factor release
> *   **S**mooth muscle cell proliferation & ECM deposition

#### 2. The Monoclonal Hypothesis
While the reaction-to-injury hypothesis is universally favored, the monoclonal hypothesis offers a complementary perspective on the proliferation of smooth muscle cells.
*   This theory postulates that the primary event in atherogenesis is the monoclonal proliferation of smooth muscle cells, similar to the cellular proliferation seen in benign neoplasms like a uterine leiomyoma.
*   This abnormal proliferation may be initiated by mutations caused by exogenous chemicals (e.g., cigarette smoke), endogenous metabolites (e.g., lipoproteins), or oncogenic viruses (e.g., herpesvirus).

#### 3. Role of Inflammasomes in Atherogenesis
Recent advances have highlighted the specific role of the inflammasome in sustaining chronic inflammation within the atherosclerotic plaque.
*   Macrophages engulf oxidized LDL, which leads to the intracellular formation of cholesterol crystals.
*   These cholesterol crystals cause lysosomal damage, which acts as a danger signal to assemble the NLRP-3 inflammasome.
*   The activated inflammasome proteolytically cleaves and matures proinflammatory cytokines into their active forms, specifically interleukin-1 beta (IL-1Î²) and interleukin-18 (IL-18).
*   This creates a continuous feedback loop of local vascular inflammation.

#### Structure and Evolution of the Atherosclerotic Plaque
The dynamic interplay of the above mechanisms culminates in the formation of an atheromatous plaque (or atheroma). The plaque consists of several distinct zones and components:

| Plaque Component | Pathological Features and Composition |
| :--- | :--- |
| **Fibrous Cap** | The superficial luminal part of the plaque. It is composed of smooth muscle cells, dense connective tissue, and extracellular matrix (collagen, elastin, proteoglycans). It also contains varying degrees of neovascularization. |
| **Cellular Area (Shoulder)** | Located just beneath and to the side of the fibrous cap. It consists of a highly active mixture of macrophages, lipid-laden foam cells, T lymphocytes, and some smooth muscle cells. |
| **Necrotic Core** | The deeper central region. It contains extracellular [[Lipids\|lipid]] (mainly [[cholesterol]] and cholesteryl esters), necrotic debris from dead cells, lipid-laden foam cells, [[Coagulation Cascade)\|fibrin]], and organizing thrombus. |
| **Calcification** | Found in later-stage, advanced plaques. Calcium salts frequently deposit in the vicinity of the necrotic core and lipid pools. |

> [!warning] Diagram Alert
> Cross-section illustration of a blood vessel showing an eccentric atherosclerotic plaque, highlighting the fibrous cap, cellular shoulder, and central necrotic core with cholesterol clefts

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
