---
status: pending
tags: []
subject: Biochemistry
topic: Minerals
up: 688
---

# Fluoride

### Overview of Fluoride

Fluoride is an essential trace element (micromineral) primarily recognized for its critical role in maintaining the structural integrity of bone tissue and dental enamel. 

| Parameter | Details |
| :--- | :--- |
| **Daily Requirement (RDA)** | 1.5–4 mg/day. Safe water limit is about 1 ppm (parts per million). |
| **Primary Dietary Sources** | Drinking water (main source), sea fish, cheese, tea, and jowar. |
| **Distribution** | Distributed almost entirely to bones and teeth. |
| **Absorption & Excretion** | Readily absorbed in the stomach and small intestine. Approximately 50% of the daily intake is excreted through urine. |

### Biochemical Functions of Fluoride

*   **Prevention of [[Fluorosis|Dental Caries]]:** Fluoride ions enter the hydration shell of hydroxyapatite crystals in dental enamel and become incorporated into the crystal surface, forming an acid-resistant fluoroapatite layer. This layer protects the enamel from decay caused by bacterial fermentation of residual food. Additionally, it inhibits bacterial enzymes, reducing acid production.
*   **Bone Development:** Catalytic amounts of fluoride are required to convert calcium phosphates to apatite salts of bones and teeth, promoting normal bone development and increasing the retention of [[calcium]] and [[phosphate]]. It protects against old-age [[osteoporosis]].
*   **Enzyme Inhibition:** 
    *   **Enolase:** Sodium fluoride strongly inhibits the glycolytic enzyme enolase. 
        *   *Clinical Application:* Sodium fluoride mixed with potassium oxalate is routinely used in blood collection tubes to arrest [[glycolysis]] during laboratory estimation of [[Blood glucose homeostasis|blood glucose]].
    *   **Aconitase:** Inhibited by fluoroacetate, a toxic derivative. 

> [!warning] Diagram Alert
> Flowchart depicting the conversion of hydroxyapatite to acid-resistant fluoroapatite on the tooth enamel surface in the presence of fluoride

### Fluoride Deficiency

An intake of less than 0.5 ppm of fluoride in drinking water is strongly associated with pathological manifestations. 
*   **Dental Caries:** Increased susceptibility to tooth decay and cavities.
*   **Skeletal issues:** Contributes to the development of osteoporosis.

### Toxicity: Fluorosis

Excessive intake of fluoride is highly toxic and leads to a crippling disease known as fluorosis. It is a cumulative toxin that accumulates heavily in bones. Fluorosis is endemic in regions where drinking water contains high levels of fluoride (e.g., parts of India such as Andhra Pradesh, Punjab, and Rajasthan) and in areas where jowar is a staple diet.

#### 1. Dental Fluorosis
*   Occurs with chronic ingestion of fluoride levels > 2 ppm (particularly > 5 ppm).
*   **Clinical Features:** Mottling of dental enamel, stratification, and discoloration. Teeth become weak, brittle, and rough with characteristic yellow or brown patches.

#### 2. Skeletal Fluorosis
*   Occurs with chronic ingestion of fluoride levels > 20 ppm.
*   **Clinical Features:** Causes alternating areas of osteoporosis and osteosclerosis, making bones extremely brittle. Hypercalcification leads to increased density of the bones in the limbs, pelvis, and spine. 
*   **Advanced Stage:** Ligaments of the spine and [[Alveolar-Capillary Membrane|collagen]] of the bones calcify. The patient becomes completely crippled with stiff joints, often manifesting with severe genu valgum (knock-knees) and neurological disturbances.

#### 3. Biochemical Changes in Fluorosis
*   **Mitochondrial damage:** Occurs primarily at the cellular level.
*   **Impaired Protein Synthesis:** Reduced by 10% to 46% across various organs.
*   **Impaired Steroid Synthesis:** Depletion of the enzyme delta-5-3-beta-hydroxysteroid dehydrogenase.
*   **Defective Collagen Synthesis:** Reduced proline uptake results in the formation of abnormal collagen fibers. These defective fibers provide pathological sites for abnormal calcification. Enhanced excretion of hydroxyproline in urine is observed due to abnormal bone matrix breakdown.
*   **Blood Levels:** Blood fluoride concentration can rise drastically to 50 mg/100 mL (normal is ~4 mg/100 mL).

### Prevention and Management of Fluorosis
*   Provision of fluoride-free water.
*   Restriction of jowar intake in endemic areas.
*   Supplementation with [[Vitamin C]].
*   Regulation of fluoride content in commercial toothpastes (standard pastes contain ~700 to 3000 ppm).

> **Mnemonic for Fluoride actions and toxicity: "FLUORIDE"**
> **F** - **F**luoroapatite formation (strengthens teeth)
> **L** - **L**owers dental caries
> **U** - **U**seful for blood glucose testing (inhibits enolase)
> **O** - **O**steosclerosis (in excess)
> **R** - **R**ough, mottled teeth (Dental fluorosis)
> **I** - **I**ncreased calcification of ligaments
> **D** - **D**eformity of joints (genu valgum / crippled)
> **E** - **E**ndemic in regions with high ground-water levels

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
