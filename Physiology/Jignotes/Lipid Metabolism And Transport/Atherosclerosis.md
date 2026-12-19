---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 738
---

# Atherosclerosis

### Definition of Atherosclerosis
Atherosclerosis is a progressive and widespread vascular disease characterized by the formation of atherosclerotic plaques (fatty lesions or fibrous plaques) within the walls of arteries. It involves the infiltration of [[cholesterol]], inflammatory cells, and smooth muscle cells, leading to vessel rigidity, narrowing of the arterial lumen, and a predisposition to [[thrombosis]] and [[Acute Limb ischemia|ischemia]].

### Pathogenesis and Plaque Formation
The development of an atherosclerotic plaque is a complex, multi-step inflammatory and lipid-driven process occurring primarily in the intimal layer of the arterial wall. 

1. **Endothelial Injury:** The process begins with damage to the vascular endothelium triggered by factors such as [[Systemic hypertension\|hypertension]], [[diabetes mellitus]], smoking, or high levels of circulating [[Low-Density Lipoproteins\|low-density lipoprotein]] ([[Low Density Lipoprotein|LDL]]).
2. **Cellular Adhesion and Infiltration:** Formed elements from the bloodstreamâ€”specifically [[monocytes]], [[T lymphocytes]], and [[platelets]]â€”attach to adhesion molecules on the damaged [[Mechanisms maintining Fluidity of Blood|endothelial cells]]. 
3. **Macrophage Transformation:** Monocytes migrate through the endothelium into the subendothelial space (intima) and transform into tissue [[macrophages]].
4. **Foam Cell Formation:** Macrophages ingest and oxidize accumulated [[lipoproteins]] (especially small, dense, cholesterol-rich LDL and oxidized cholesterol). Once engorged with lipids, these cells are converted into foam cells.
5. **Inflammatory and Proliferative Response:** Foam cells and platelets release chemotactic factors, mitogens, growth factors, and [[Type I Hypersensitivity Reaction#Inflammatory Mediators|inflammatory mediators]].
6. **Smooth Muscle Migration:** Under the influence of these mediators, vascular smooth muscle cells undergo structural changes (losing their thick and thin contractile filaments and developing extensive rough endoplasmic reticulum and Golgi complexes). They migrate from the tunica media into the subendothelial space, where they proliferate.
7. **Plaque Maturation:** The continuous accumulation of macrophages, [[lipids]], and smooth muscle cells causes the plaque to grow. Eventually, the atherosclerotic lesions may ulcerate and undergo calcification, making the blood vessels rigid and prone to rupture.

> [!warning] Diagram Alert
> flowchart showing the sequence of endothelial injury monocyte infiltration foam cell formation smooth muscle proliferation and atherosclerotic plaque rupture

### Cellular Elements Involved in Atherosclerosis

| Cell Type | Role in Atherogenesis |
| :--- | :--- |
| **Endothelial cells** | Initial site of injury; express adhesion molecules that recruit immune cells. |
| **Monocytes / Macrophages** | Infiltrate the intima, ingest oxidized cholesterol, and become foam cells. |
| **Foam cells** | Lipid-laden macrophages that form the fatty core of the plaque and release inflammatory mediators. |
| **T lymphocytes** | Infiltrate the lesion and drive the chronic [[Termination of Acute Inflammatory Response\|inflammatory response]]. |
| **Platelets** | Adhere to damaged endothelium; release mitogens and contribute to thrombus formation upon plaque rupture. |
| **Smooth muscle cells** | Migrate to the intima, proliferate, and secrete [[Pathogenesis of Atherosclerosis\|extracellular matrix]], contributing to the fibrous cap of the plaque. |

### Risk Factors
The incidence of atherosclerosis and its complications is strongly correlated with several modifiable and non-modifiable risk factors. 
*   **Elevated Plasma Cholesterol:** A strong, positive correlation exists between [[ischemic heart disease]] death rates and plasma cholesterol levels above 180 mg/dL in men. High levels of circulating lipoprotein(a) (Lp(a)) are also highly atherogenic because they interfere with [[fibrinolysis]].
*   **Inflammatory Markers:** Increased circulating levels of [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] ([[C-Reactive Protein|CRP]]) and other inflammatory markers show a positive correlation with subsequent [[Myocardial Infarction)\|myocardial infarction]].
*   **Other Risk Factors:** Hypertension, diabetes mellitus, smoking, and [[oxidative stress]].

> **Mnemonic:** **SHED** the risk of Atherosclerosis!
> **S**moking
> **H**ypertension
> **E**levated cholesterol / Elevated CRP
> **D**iabetes 

### Clinical Consequences & Complications
Advanced atherosclerotic lesions distort the vessels, making them rigid and prone to sudden occlusion. Complications arise primarily from plaque rupture or hemorrhage into the plaque, triggering a massive [[coagulation]] cascade and thrombus formation.
*   **Myocardial Infarction (Heart Attack):** Caused by occlusion of a coronary artery.
*   **[[Angina Pectoris]]:** Chest pain due to severe restriction of coronary blood flow (myocardial [[hypoxia]]).
*   **Cerebral Thrombosis (Stroke):** Caused by occlusion or rupture of cerebral arteries.
*   **Ischemic Gangrene:** Tissue death in the extremities due to compromised peripheral blood flow.

### Treatment and Management Modalities
*   **Lifestyle Modifications:** A diet low in saturated fats and regular physical exercise retards oxidative stress and the atherogenic process.
*   **Pharmacotherapy:** 
    *   **[[HMG-CoA Reductase Inhibitors|Statins]]:** Drugs that lower plasma cholesterol (e.g., by inhibiting [[HMG-CoA reductase]]) slow and can even reverse the progression of atherosclerotic lesions.
    *   **Rho kinase inhibitors:** Experimental evidence suggests that downregulation of Rho kinase (ROK) promotes the regression of atherosclerotic-like lesions by decreasing transendothelial permeability and immune cell migration.
*   **Surgical / Invasive Interventions:** Advanced, vessel-occluding plaques are managed via angioplasty or the placement of an endovascular stent to physically unblock the arteries.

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
