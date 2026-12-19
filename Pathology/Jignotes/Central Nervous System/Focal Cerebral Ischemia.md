---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1037
---

# Focal Cerebral Ischemia

Focal Cerebral Ischemia (also known as Cerebral Infarction or Ischemic Stroke) represents a localized area of tissue necrosis in the brain caused by a significant reduction or complete interruption of blood supply to a specific neural region. Because neural tissue has limited energy reserves and high metabolic demand, hypoxia lasting more than 3 to 4 minutes results in irreversible damage and subsequent liquefactive necrosis.

### Clinical Presentation
*   **[[Stroke and Rheumatic Heart Disease|Stroke]]:** Characterized by a sudden, dramatic development of a focal neurologic deficit. 
*   **Transient Ischaemic Attacks (TIAs):** Brief episodes of focal neurologic deficits that resolve completely, often serving as warning signs for impending strokes.

### Major Etiologies and Subtypes
Focal cerebral ischemia is primarily categorized based on the underlying vascular pathology into three distinct types:

#### 1. Thrombotic Stroke
*   **Pathogenesis:** Caused by the rupture of an atherosclerotic plaque leading to localized thrombosis and vessel occlusion. 
*   **Common Locations:** Typically develops at arterial branch points, most notably the bifurcation of the internal carotid artery and the middle cerebral artery.
*   **Morphology:** Results in a pale (anaemic) infarct at the periphery of the cerebral cortex.

#### 2. Embolic Stroke
*   **Pathogenesis:** Results from dislodged thromboemboli that travel to and occlude cerebral vessels. The most common source is the left side of the heart (e.g., secondary to [[atrial fibrillation]] or [[infective endocarditis]]).
*   **Common Locations:** Most frequently involves the middle cerebral artery.
*   **Morphology:** Typically results in a hemorrhagic (red) infarct at the periphery of the cortex. The hemorrhage occurs because the embolus may lyse or fragment, allowing blood to reperfuse the already damaged and necrotic, leaky blood vessels.

#### 3. Lacunar Stroke
*   **Pathogenesis:** Occurs secondary to hyaline arteriolosclerosis, which is a direct complication of chronic, benign [[Systemic hypertension|hypertension]].
*   **Common Locations:** Most commonly involves the small penetrating vessels, such as the lenticulostriate vessels, resulting in tiny (usually <1 cm) cystic areas of infarction called lacunae.
*   **Clinical Correlation:** 
    *   Involvement of the internal capsule leads to a **pure motor stroke**.
    *   Involvement of the [[thalamus]] leads to a **pure sensory stroke**.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of the three distinct types of ischemic stroke and their corresponding brain regions of involvement

---

### Morphologic Evolution of Cerebral Infarction
The brain undergoes a highly predictable sequence of gross and microscopic changes following an ischemic insult. Understanding this timeline is crucial for pathology examinations.

| Time Post-Infarction | Gross (Macroscopic) Changes | Microscopic Changes |
| :--- | :--- | :--- |
| **0 – 12 hours** | Normal appearance. Towards 12 hours, there may be slight swelling and **blurring of the grey-white matter junction**. | Usually normal. Early on, cellular changes are minimal to absent. |
| **12 – 24 hours** | Soft, swollen, and discolored brain tissue. | Eosinophilic neuronal necrosis (**red neurons**) characterized by intensely eosinophilic cytoplasm and pyknotic nuclei. |
| **1 – 3 days** | Progressive softening and early tissue disintegration. | Prominent infiltration by **[[Leukocyte Classification#Neutrophils\|neutrophils]]**. Early coagulative necrosis of the tissue. |
| **4 – 7 days** | Brain tissue becomes increasingly friable and mushy. | Massive infiltration by **microglial cells** (macrophages). They phagocytose myelin breakdown products, becoming lipid-laden **gitter cells**. |
| **2 – 3 weeks** | Liquefaction of the necrotic center. | Proliferation of **granulation tissue** (neovascularization) and prominent **reactive astrocytosis** at the margins of the infarct. |
| **Months** | Formation of a shrunken, fluid-filled space depressed below the brain surface. | A distinct **cystic infarct** (or apoplectic cyst) forms, lined by a firm, dense **glial scar** comprised of astrocytic processes. |

*Note: Unlike myocardial infarctions where healing results in a fibrous collagenous scar, the brain heals via gliosis, resulting in a cystic cavity surrounded by a glial scar.*

#### 💡 Mnemonic for the Timeline of Microscopic Changes in Stroke:
**R**ed **N**eurons **M**ake **G**ood **C**ysts!
*   **R**ed neurons (12 - 24 hours)
*   **N**eutrophils (1 - 3 days)
*   **M**acrophages / Microglia (4 - 7 days)
*   **G**ranulation tissue / Gliosis (2 - 3 weeks)
*   **C**ystic infarct (Months)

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
