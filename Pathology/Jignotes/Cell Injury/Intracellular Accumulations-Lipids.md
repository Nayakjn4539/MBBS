---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 28
---

# Intracellular Accumulations-Lipids

# Intracellular Accumulations: Lipids

Under normal physiological conditions, cells maintain a tight regulation of lipid metabolism. However, in various pathological states, an imbalance in production, utilization, or mobilization of lipids leads to their intracellular accumulation. 

The major classes of lipids that accumulate in cells are:
1. **[[Triglycerides]]** (manifesting as **Steatosis** or **Fatty change**)
2. **[[Cholesterol]]** and **Cholesteryl esters**
3. **[[Phospholipids]]** 

---

### 1. Accumulation of Triglycerides (Steatosis / Fatty Change)

**Steatosis** (fatty change) describes the abnormal intracellular accumulation of **triglycerides** within parenchymal cells. 

*   **Common Sites:** It is most frequently seen in the **liver** (since it is the major organ for lipid metabolism), but it may also occur in the **[[heart]]**, **skeletal muscle**, and **[[kidney]]**.
*   **Nature:** It is a form of *reversible cell injury*, but severe or prolonged steatosis can progress to irreversible injury, cell death, and ultimately **[[fibrosis]]** or **cirrhosis**.

#### Etiology of Fatty Liver
*Mnemonic to remember the causes of Fatty Liver:* **"OATHS"**
*   **O** - **[[Obesity]]**
*   **A** - **Alcohol abuse** (Most common cause in industrialized nations)
*   **T** - **[[Streptococcus pyogenes#Toxins|Toxins]]** (e.g., **Carbon tetrachloride** / **CCl4**, **[[Hepatocellular carcinoma|Aflatoxin]]**)
*   **H** - **[[Hypoxia]]** / **Anoxia** (e.g., severe anemia, cardiac failure)
*   **S** - **[[Starvation]]** / **Sugar** (i.e., **[[Diabetes Mellitus]]**)

#### Pathogenesis of Fatty Liver
Fatty liver results from defects in any of the normal steps of lipid metabolism and transport. The sequential steps where defects lead to triglyceride accumulation include:
1. **Increased entry:** Excessive entry of **[[free fatty acids]]** into the liver (seen in **starvation**, **corticosteroid therapy**).
2. **Increased synthesis:** Enhanced synthesis of fatty acids from acetate (promoted by **alcohol consumption**).
3. **Decreased oxidation:** Reduced breakdown of fatty acids into ketones (caused by **hypoxia** and **toxins**).
4. **Decreased apoprotein synthesis:** Inability to bind lipids to form lipoproteins for export (seen in **protein malnutrition** like **[[Kwashiorkor]]**, or **CCl4 toxicity**).
5. **Defective excretion:** Failure of the liver to excrete **[[lipoproteins]]** into the plasma.

> [!warning] Diagram Alert
> Flowchart showing the steps of hepatic lipid metabolism and points of failure leading to triglyceride accumulation (Steatosis)

#### Morphology of Fatty Liver
**Gross Appearance:**
*   The liver is enlarged, pale, yellow, soft, and greasy to touch.
*   In severe cases, it can weigh significantly more than the normal adult liver (1.5 kg), reaching up to 3–6 kg.

**Microscopic Appearance:**
*   Initially, small fat vacuoles appear in the cytoplasm around the nucleus (**Microvesicular steatosis**).
*   Later, these vacuoles coalesce into a single large clear space that pushes the nucleus to the extreme periphery of the cell (**Macrovesicular steatosis**).
*   The peripheral displacement of the nucleus gives the hepatocyte a characteristic **signet ring appearance** (Do not confuse with *signet ring cell carcinoma*).
*   Adjacent hepatocytes may rupture and merge their fat to form **fatty cysts** or **lipogranulomas** containing **[[lymphocytes]]** and **[[macrophages]]**.

---

### 2. Accumulation of Cholesterol and Cholesteryl Esters

Cellular cholesterol metabolism is strictly regulated. However, in pathological states characterized by increased lipid intake or decreased catabolism, **phagocytic cells** (macrophages) become overloaded with lipids. These lipid-laden macrophages are known as **foam cells**.

Major conditions associated with cholesterol accumulation include:

| Condition | Pathological Features |
| :--- | :--- |
| **[[Atherosclerosis]]** | The most common disease involving cholesterol accumulation. **Smooth muscle cells** and **macrophages** in the intimal layer of the aorta and large arteries fill with lipid vacuoles (cholesterol and cholesteryl esters). Advanced plaques have a necrotic core containing **cholesterol clefts**. |
| **[[Xanthomas]]** | Tumorous masses found in acquired or hereditary **hyperlipidemic states**. They consist of clusters of **foamy macrophages** in the subepithelial connective tissue of the skin and tendons. |
| **Cholesterolosis** | Focal accumulations of cholesterol-laden macrophages in the **lamina propria** of the **gallbladder** ("strawberry gallbladder"). The mechanism is often related to supersaturation of bile. |
| **Niemann-Pick disease type C** | A rare **lysosomal storage disease** caused by a mutation affecting the enzyme responsible for cholesterol trafficking. Results in widespread cholesterol accumulation in multiple organs. |

---

### 3. Accumulation of Phospholipids

Phospholipids are the major structural components of cellular membranes. 
*   In areas of severe cell injury and **[[Tissue Necrosis|necrosis]]**, damaged cell membranes break down.
*   The degraded membrane phospholipids roll up into concentric, whorled, lamellated structures known as **myelin figures**.
*   These are commonly observed under electron microscopy in irreversibly injured cells and eventually either get phagocytosed by macrophages or degraded into fatty acids (which can then undergo **calcification**).

---

### 4. Special Stains for Lipids

During routine tissue processing, lipids are dissolved by organic solvents (like alcohol and xylene), leaving behind clear, empty vacuoles in the cytoplasm (e.g., in standard **Hematoxylin and Eosin** or H&E staining).

To definitively demonstrate intracellular lipids, fresh, unfixed tissue must be cut using a **cryostat** (producing a **frozen section**) and stained with special fat-soluble dyes.

**Common Special Stains for Lipids:**
*   **Sudan Black B**: Imparts a black color to lipids.
*   **Oil Red O**: Stains lipids a bright red-orange color.
*   **Sudan III** and **Sudan IV**: Stain lipids red/orange.
*   **Osmic acid** (Osmium tetroxide): Acts as both a fixative and a stain; turns fat black.

> [!warning] Diagram Alert
> Microscopic view comparing an H&E stained fatty liver showing clear vacuoles vs. an Oil Red O stained frozen section showing bright red lipid droplets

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
